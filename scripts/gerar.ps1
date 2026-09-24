<#
.SYNOPSIS
  Atalho para o ciclo de modelagem (a lógica está em scripts/ciclo.py, com testes em tests/).
.EXAMPLE
  .\scripts\gerar.ps1 placa_teste --conjunto padrao
  .\scripts\gerar.ps1 grade_furos --comparar-motores
#>
$raiz = Split-Path -Parent $PSScriptRoot
& python (Join-Path $raiz "scripts\ciclo.py") @args
exit $LASTEXITCODE
