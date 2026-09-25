# Depuração de .scad

## Ferramentas
`#` destaca o objeto (em vermelho), `%` deixa transparente e o tira da saída, `!` mostra só aquele objeto, `*` desliga o objeto. F5 pré-visualiza, F6 renderiza (CGAL/Manifold), F7 exporta STL.

## Sintoma, causa, solução
| Sintoma | Causa provável | Solução |
|---|---|---|
| A transformação não faz efeito | ponto e vírgula depois de `translate`, `rotate` ou `scale` | remover o `;` (o `lint_scad.py` avisa, regra L1) |
| Erro de sintaxe no objeto seguinte | faltou `;` depois de um objeto | conferir a linha anterior |
| Valor do parâmetro "não muda" | variável definida de novo mais abaixo (vale a última) | procurar o aviso `was overwritten` (regra L2) |
| Furo não atravessa todas as partes | furou antes de agrupar | `union` das partes e só depois `difference` |
| Artefato fino na face cortada | corte termina exatamente na superfície | começar 1 mm abaixo e passar 1 a 2 mm acima |
| Parâmetro da linha de comando ignorado | uso de `-p/-P` com valor não literal | usar `-D nome=valor` por parâmetro |
| Maquete apareceu na peça | maquete chamada sem `%` nem `if` (regra L5) | chamar com `%` na parte "conferencia" |
| Forma redonda saiu poligonal | `$fn` baixo (6 = hexágono, de propósito) | ajustar `$fn`; padrão do projeto 64 |

Todo problema novo entra aqui e em `ebook/erros.json`.
