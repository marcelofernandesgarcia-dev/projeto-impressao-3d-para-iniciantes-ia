---
tags: [impressao-3d, registro, automacao]
criado: 2026-09-24
status: concluida
tipo: registro
data: 2026-09-24
resumo: scripts/ciclo.py: gera STL e PNG, mede pelo resumo JSON do OpenSCAD, confere volume de 180 mm e medidas esperadas, grava stl/manifesto.json. Códigos de saída: 0 ok, 1 reprovado, 2 uso/configuração, 3...
---
# Registro - Fase 3: automação do ciclo
Voltar ao [[Impressão 3D com IA - MOC]] · [[Plano de Ação - Impressão 3D]] · anterior: [[Registro - Fases 0 e 1]] · modelo: [[Placa de teste]]

## Entregue (repositório `C:\Users\marce\Projetos\impressao-3d`, commit `649a36a`)
- `scripts/ciclo.py`: gera STL e PNG, mede pelo resumo JSON do OpenSCAD, confere volume de 180 mm e medidas esperadas, grava `stl/manifesto.json`. Códigos de saída: 0 ok, 1 reprovado, 2 uso/configuração, 3 falha do OpenSCAD.
- `scripts/regras.py`: regras puras (volume, parede mínima, medidas, equivalência de motores, validação da configuração).
- `scripts/fatiamento.py`: lê tempo e filamento de um `.3mf` fatiado (base da calculadora, Fase 5).
- `config/projeto.json` (limites), `params/*.json` (conjuntos de parâmetros e medidas esperadas), `modelos/grade_furos.scad` (peça de carga).
- 44 testes, só biblioteca padrão do Python 3.12: todos passam. `py_compile` sem erro. Linter e verificação de tipos: **não há ferramenta instalada**, não verificado.

## Descobertas (medidas)
| Achado | Detalhe |
|---|---|
| Manifold x CGAL | Grade de 400 furos: Manifold 371 ms, CGAL 195 s; mesma caixa envolvente (120 x 120 x 5). Grade pesada (96 segmentos): Manifold 787 ms. Manifold é o padrão. |
| Determinismo | Mesmo `.scad` gera STL com o mesmo hash SHA-256 (teste). |
| Conjunto de parâmetros inexistente | O OpenSCAD ignora em silêncio e gera o modelo padrão (saída 0). Corrigido: o ciclo valida antes. Achado por teste. |
| Limite de tempo | `openscad.com` é envoltório de `openscad.exe`; matar só o pai deixa o filho rodando. Corrigido com `taskkill /T`; teste garante que não sobra processo. Achado ao ver uma execução passar de 7 min. |
| `.3mf` de projeto (Ctrl+S) | **Não contém** tempo nem peso. |
| `.3mf` fatiado | `Metadata/slice_info.config`: `prediction` = 1938 s, `weight` = 18,73 g, 6,18 m de PLA. Bate com o cabeçalho do G-code e com a tela. |
| Fatiamento por CLI | Funciona sem janela e sem nova instância. Comando e detalhes em `docs/fatiamento-cli.md` do repositório. |
| Custo do programa | `filament_cost = 15,99` é preço por kg padrão (18,73 g x 15,99 / 1000 = 0,30). A calculadora usa o preço do usuário. |

## Não testado
- Fatiar direto de um STL (`--load-settings`, `--load-filaments`).
- Outros perfis e materiais.
- Impressão real (sem impressora).

## Próximo
Fase 4: biblioteca própria de módulos paramétricos. Depois Fase 5: calculadora de preço (entrada: tempo e gramas do `.3mf` fatiado).