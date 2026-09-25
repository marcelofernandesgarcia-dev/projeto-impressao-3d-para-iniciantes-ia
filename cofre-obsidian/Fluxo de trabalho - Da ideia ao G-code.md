---
tags: [impressao-3d, fluxo]
criado: 2026-09-24
atualizado: 2026-09-24
tipo: guia
status: ativo
data: 2026-09-24
resumo: Fluxo do projeto da ideia ao G-code (modelar, verificar, exportar e fatiar); detalhes no registro da Fase 3.
---
# Fluxo de trabalho - Da ideia ao G-code
Voltar ao [[Impressão 3D com IA - MOC]].

```mermaid
flowchart LR
  A[Ideia / requisitos] --> B[Modelo .scad parametrizado]
  B --> C[openscad.com: STL + PNG]
  C --> D[Bounding box e checagens]
  D --> E[Bambu Studio: fatiar]
  E --> F[Tempo e gramas]
  F --> G[Calculadora de preço]
```

## Comandos verificados
```powershell
& "C:\Program Files\OpenSCAD\openscad.com" -o stl\peca.stl modelos\peca.scad
& "C:\Program Files\OpenSCAD\openscad.com" --imgsize 1280,960 -o stl\peca.png modelos\peca.scad
& "C:\Program Files\OpenSCAD\openscad.com" -D largura=30 -o stl\peca.stl modelos\peca.scad
```

## Ciclo automatizado (Fase 3)
```powershell
python scripts\ciclo.py placa_teste --conjunto padrao
python scripts\ciclo.py grade_furos --comparar-motores
python -m unittest discover -s tests -v
```
Detalhes e achados: [[Registro - Fase 3 - Automação do ciclo]].

## Fatiamento
Por linha de comando funciona a partir de um `.3mf` de projeto salvo pelo Bambu Studio (`--slice 0 --outputdir ... --export-3mf ...`); o `.3mf` fatiado traz tempo e peso em `Metadata/slice_info.config`.

## A verificar
- Fatiar direto de um STL com perfis da impressora: documentado na wiki oficial, não testado.
- Impressão real: só após a compra da impressora.