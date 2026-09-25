---
tags: [impressao-3d, ferramentas]
criado: 2026-09-24
atualizado: 2026-09-24
tipo: guia
status: ativo
data: 2026-09-24
resumo: Nenhum MCP de OpenSCAD nesta fase. O Claude Code chama o executável pelo terminal: menos dependências e nenhum código de terceiros.
---
# Ferramentas integradas ao Claude - Impressão 3D
Voltar ao [[Impressão 3D com IA - MOC]].

## Decisão
Nenhum MCP de OpenSCAD nesta fase. O Claude Code chama o executável pelo terminal: menos dependências e nenhum código de terceiros.

## Instalado em 24/09/2026 (winget)
| Ferramenta | Versão | Observação |
|---|---|---|
| OpenSCAD (padrão) | 2025.09.23 (snapshot) | Em `C:\Program Files\OpenSCAD (Nightly)\`. Baixado de files.openscad.org/snapshots com SHA-256 conferido (o pacote winget Nightly aponta para arquivo removido, erro 404). Motor Manifold: `--backend=manifold`; o padrão é CGAL. Usar `openscad.com` no terminal. |
| OpenSCAD (reserva) | 2021.01 | Estável antiga, via winget, em `C:\Program Files\OpenSCAD\`. |
| Inkscape | 1.4.4 | Instalado via winget em 24/09/2026. Vetorização de desenhos (uso só no Bloco 3) |
| Bambu Studio | já instalado pelo usuário | Fatia STL/3MF sem impressora conectada |

## Verificado
- Exportação por linha de comando testada: `openscad.com -o saida.stl entrada.scad` e `--imgsize 400,300 -o saida.png` funcionaram; bounding box do STL de teste confere (20 x 10 x 5 mm).
- Fonte Liberation Sans Bold presente no Windows.
- Flags do OpenSCAD documentadas: `-o`, `-D var=val`, `--imgsize`, `--camera`, `--projection`, `--colorscheme`, `--render`, `--export-format` (Wikibooks, manual do usuário).
- Bambu Studio CLI documentado (wiki oficial): `--slice`, `--load-settings`, `--load-filaments`, `--outputdir`, `--export-3mf`, `--arrange`. **Não testado.**

## Lacunas
- Manifold testado: peça simples com texto e furo gerou STL válido em ambos os motores (Manifold 610 ms, CGAL 197 ms nessa peça pequena). O ganho só deve aparecer em peças complexas; medir na Fase 3.
- Formato dos metadados do `.3mf` do Bambu Studio: não verificado.