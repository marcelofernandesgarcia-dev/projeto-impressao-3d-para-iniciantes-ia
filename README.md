# impressao-3d-ia

Projeto pessoal para aprender modelagem 3D por código com OpenSCAD, automatizar o ciclo (fonte `.scad` → STL e PNG → verificação de medidas) e calcular o custo de peças. Impressora de referência: Bambu Lab A1 mini (ainda não adquirida).

> **REGRA DO PROJETO: USO E CUNHO PESSOAL.**
> Este aplicativo, seus produtos e subprodutos (modelos, ferramentas de automação, banco de dados, ebook e landing page) são feitos por mim, como atividade pessoal, com o intuito de ajudar minha filha, que está próxima da maioridade. Não são atividade do órgão nem do cargo público.
>
> Na prática:
> - Nenhum dado, sistema, documento, marca, tempo de serviço, conta ou e-mail institucional entra no projeto. Só contas e ferramentas pessoais.
> - Nada no projeto se apresenta como oficial: sem brasão, nome de órgão ou identidade visual de governo.
> - Dados da minha filha só com necessidade clara e o mínimo possível; desenhos originais nunca vão para o repositório (`originais/`).
> - Venda de qualquer produto (por exemplo, o ebook): **decisão à parte**, com conferência das regras aplicáveis antes. Informação normativa não localizada na base de conhecimento atualizada.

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

## Ciclo de modelagem (Fase 3)
```powershell
python scripts\ciclo.py placa_teste --conjunto padrao          # gera STL/PNG e verifica medidas e volume
python scripts\ciclo.py grade_furos --comparar-motores         # Manifold x CGAL
python scripts\ciclo.py placa_teste --conjunto escareado_8mm   # reprova de propósito (parede menor que o mínimo)
```
Limites e caminhos em `config/projeto.json`; conjuntos de parâmetros em `params/<modelo>.json`; medidas esperadas em `params/<modelo>.esperado.json`. Códigos de saída: 0 ok, 1 reprovado, 2 configuração ou uso inválido, 3 falha do OpenSCAD. Cada execução é registrada em `stl/manifesto.json`. Fatiamento por linha de comando: `docs/fatiamento-cli.md`.

## Referências e estudo de modelos (26/09/2026)
```powershell
python scripts\silhueta_svg.py --imagem ref.png --saida assets\svg --prefixo nome --placa 44 50 35 22 42 --linhas   # camadas SVG em mm a partir de uma imagem de referência
python scripts\referencias_web.py --tema 1 --itens itens.json     # baixa, valida e registra imagens de referência por tema (só consulta; fora do Git)
python scripts\referencias_web.py --indice                         # regera as notas e o índice do acervo
python scripts\estudar_3mf.py arquivo.3mf --json estudo.json       # lê um 3MF do Bambu Studio por completo (licença, peças, placas, filamentos, código por camada, configurações)
```
Imagens e 3MF de terceiros ficam **fora do Git** (uso pessoal, só estudo). Só se estuda por arquivo o que tem licença que permita (por exemplo, `License = CC0` no próprio 3MF).

## Testes
Somente biblioteca padrão do Python 3.12, sem dependências:

```powershell
python -m unittest discover -s tests -v
```

## Regras do projeto
Ver `CLAUDE.md`.
