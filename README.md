# impressao-3d-ia

Projeto pessoal para aprender modelagem 3D por código com OpenSCAD, automatizar o ciclo (fonte `.scad` → STL e PNG → verificação de medidas) e calcular o custo de peças. Impressora de referência: Bambu Lab A1 mini (ainda não adquirida).

## Estrutura
| Pasta | Conteúdo |
|---|---|
| `modelos/` | Fontes `.scad` parametrizadas |
| `stl/` | Saídas geradas (STL, PNG); não versionadas |
| `scripts/` | Automação do ciclo |
| `tests/` | Testes de geometria e de regras de negócio |
| `docs/` | Notas de instalação e decisões |

## Como executar
Pré-requisito: OpenSCAD snapshot 2025.09.23 (instalador em `files.openscad.org/snapshots/`). O pacote `OpenSCAD.OpenSCAD.Nightly` do winget aponta para um arquivo removido do servidor e não instala.

```powershell
& "C:\Program Files\OpenSCAD (Nightly)\openscad.com" --backend=manifold -o stl\peca.stl modelos\peca.scad
```

## Variáveis de ambiente
- `OBSIDIAN_API_KEY_PESSOAL` (nome apenas): usada pelo MCP do Obsidian. O valor nunca entra no repositório.

## Testes
Ainda não há testes. Serão adicionados na Fase 3 (automação do ciclo).

## Regras do projeto
Ver `CLAUDE.md`.
