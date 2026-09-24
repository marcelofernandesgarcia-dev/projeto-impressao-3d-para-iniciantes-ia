<#
.SYNOPSIS
  Gera STL e PNG de um modelo OpenSCAD e verifica as medidas (bounding box e volume da impressora).
.EXAMPLE
  .\scripts\gerar.ps1 -Modelo placa_teste -Motor manifold
#>
param(
    [Parameter(Mandatory = $true)][string]$Modelo,
    [ValidateSet("manifold", "cgal")][string]$Motor = "manifold",
    [string[]]$Partes = @("tudo", "placa", "texto"),
    [double]$VolumeMax = 180,
    [double]$Tolerancia = 0.01
)

$ErrorActionPreference = "Continue"
$raiz = Split-Path -Parent $PSScriptRoot
$exe = "C:\Program Files\OpenSCAD (Nightly)\openscad.com"
$scad = Join-Path $raiz "modelos\$Modelo.scad"
$saida = Join-Path $raiz "stl"

if (-not (Test-Path -LiteralPath $exe)) { Write-Error "OpenSCAD não encontrado em $exe"; exit 2 }
if (-not (Test-Path -LiteralPath $scad)) { Write-Error "Modelo não encontrado: $scad"; exit 2 }
New-Item -ItemType Directory -Path $saida -Force | Out-Null

function Medir-Stl([string]$arquivo) {
    # STL em ASCII: lê os vértices e devolve mínimos, máximos e número de triângulos.
    $x = New-Object System.Collections.Generic.List[double]
    $y = New-Object System.Collections.Generic.List[double]
    $z = New-Object System.Collections.Generic.List[double]
    foreach ($linha in [IO.File]::ReadLines($arquivo)) {
        if ($linha -match '^\s*vertex\s+(\S+)\s+(\S+)\s+(\S+)') {
            $x.Add([double]::Parse($Matches[1], [Globalization.CultureInfo]::InvariantCulture))
            $y.Add([double]::Parse($Matches[2], [Globalization.CultureInfo]::InvariantCulture))
            $z.Add([double]::Parse($Matches[3], [Globalization.CultureInfo]::InvariantCulture))
        }
    }
    if ($x.Count -eq 0) { return $null }
    [pscustomobject]@{
        MinX = ($x | Measure-Object -Minimum).Minimum; MaxX = ($x | Measure-Object -Maximum).Maximum
        MinY = ($y | Measure-Object -Minimum).Minimum; MaxY = ($y | Measure-Object -Maximum).Maximum
        MinZ = ($z | Measure-Object -Minimum).Minimum; MaxZ = ($z | Measure-Object -Maximum).Maximum
        Triangulos = [int]($x.Count / 3)
    }
}

# Aponta o Fontconfig para a configuração que acompanha o OpenSCAD (evita o aviso de configuração ausente).
$fontsConf = Join-Path (Split-Path -Parent $exe) "fonts\fonts.conf"
if (Test-Path -LiteralPath $fontsConf) { $env:FONTCONFIG_FILE = $fontsConf }

$falhas = New-Object System.Collections.Generic.List[string]
$resultados = @()

foreach ($parte in $Partes) {
    $nome = if ($parte -eq "tudo") { $Modelo } else { "${Modelo}_$parte" }
    $stl = Join-Path $saida "$nome.stl"
    # PowerShell 5.1 remove aspas internas ao chamar programa nativo; o escape com barra invertida as preserva.
    $definicao = 'parte=\"' + $parte + '\"'
    $log = & $exe --backend=$Motor --export-format asciistl -D $definicao -o $stl $scad 2>&1 | Out-String
    # Só erros do próprio OpenSCAD ("ERROR:" em maiúsculas); a mensagem "Fontconfig error" é informativa.
    if ($LASTEXITCODE -ne 0 -or $log -cmatch '(^|\n)\s*ERROR:') {
        $falhas.Add("[$parte] OpenSCAD falhou (código $LASTEXITCODE): " + (($log -split "`n" | Where-Object { $_ -match 'ERROR|Assertion' } | Select-Object -First 2) -join " | "))
        continue
    }
    if ($log -match "Can't get font|WARNING") { $falhas.Add("[$parte] aviso do OpenSCAD: " + (($log -split "`n" | Where-Object { $_ -match 'WARNING|font' } | Select-Object -First 1))) }

    $m = Medir-Stl $stl
    if (-not $m) { $falhas.Add("[$parte] STL vazio ou ilegível: $stl"); continue }
    $dx = [math]::Round($m.MaxX - $m.MinX, 3); $dy = [math]::Round($m.MaxY - $m.MinY, 3); $dz = [math]::Round($m.MaxZ - $m.MinZ, 3)
    if ($dx -gt $VolumeMax -or $dy -gt $VolumeMax -or $dz -gt $VolumeMax) { $falhas.Add("[$parte] excede o volume de $VolumeMax mm: $dx x $dy x $dz") }
    $resultados += [pscustomobject]@{ Parte = $parte; Motor = $Motor; X = $dx; Y = $dy; Z = $dz; ZMin = [math]::Round($m.MinZ, 3); ZMax = [math]::Round($m.MaxZ, 3); Triangulos = $m.Triangulos }
}

# Pré-visualização PNG da peça completa
$png = Join-Path $saida "$Modelo.png"
& $exe --backend=$Motor --imgsize=1280,960 --autocenter --viewall --camera=0,0,0,55,0,25,500 -o $png $scad 2>&1 | Out-Null
if (-not (Test-Path -LiteralPath $png)) { $falhas.Add("PNG não gerado: $png") }

$resultados | Format-Table -AutoSize
if ($falhas.Count -gt 0) { $falhas | ForEach-Object { Write-Host "FALHA: $_" -ForegroundColor Red }; exit 1 }
Write-Host "OK: $($resultados.Count) parte(s) verificadas; PNG em $png" -ForegroundColor Green
exit 0
