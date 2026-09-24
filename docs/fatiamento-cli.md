# Fatiamento pela linha de comando (Bambu Studio 02.08.04.57)

Verificado em 24/09/2026 no Windows 11, com o perfil Bambu Lab A1 mini (`0.20mm Standard @BBL A1M`, PLA Basic).

## O que funciona
Fatiar um `.3mf` de **projeto** salvo pelo próprio Bambu Studio (Ctrl+S), que já traz impressora, processo e filamento embutidos:

```powershell
$p = Start-Process -FilePath "C:\Program Files\Bambu Studio\bambu-studio.exe" `
  -ArgumentList '--slice 0 --outputdir "C:\saida" --export-3mf resultado.3mf "C:\caminho\projeto.3mf"' `
  -PassThru -WindowStyle Hidden
$p.WaitForExit(120000)
```

- Saída 0 em cerca de segundos, **sem abrir janela nem nova instância**.
- Gera `resultado.3mf` (fatiado), `plate_1.gcode` e `result.json`.
- O `.exe` do Bambu Studio não escreve no terminal; os resultados ficam nos arquivos.

## Onde estão tempo e filamento
| Arquivo | Campo |
|---|---|
| `Metadata/slice_info.config` dentro do `.3mf` **fatiado** | `prediction` (segundos, total), `weight` (g), `filament used_m` e `used_g` |
| `plate_1.gcode` (cabeçalho) | `total estimated time`, `total filament weight [g]`, `filament_cost` (preço por kg padrão do programa) |
| `result.json` | `main_predication`, `total_used_g`, caixa envolvente e triângulos do objeto |

Atenção: o `.3mf` de projeto salvo com Ctrl+S **não** contém esses dados. Só o fatiado contém.

Leitor testado em `scripts/fatiamento.py` (`ler_3mf_fatiado`). Resultado da placa de teste: 1938 s (32 min 18 s), 18,73 g, 6,18 m de PLA.

## Não testado
- Fatiar direto de um STL, com `--load-settings` e `--load-filaments` apontando para os perfis da impressora (a wiki oficial documenta as opções; o teste não foi feito).
- Outros perfis de processo e materiais.
