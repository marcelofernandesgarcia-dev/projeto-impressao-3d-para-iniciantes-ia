# Idiomas testados (executados no OpenSCAD 2025.09, Manifold, em 24/09/2026)

Só entra aqui o que foi rodado nesta máquina. O que veio de vídeo e não foi testado está em `hipoteses-a-validar.md`.

| Idioma | Resultado observado |
|---|---|
| Variável redefinida no fim do arquivo (`a = 5; ...; a = 9;`) | **Vale a última** (caixa X = 9) e o OpenSCAD emite `WARNING: "a" was assigned ... but was overwritten`. Não é erro. |
| `translate([10,0,0]) rotate([0,0,90]) cube([4,1,1])` | A transformação mais interna age primeiro: gira e depois desloca (X de 9 a 10, Y de 0 a 4). |
| `$preview` na exportação por linha de comando | **Falso** (o cubo saiu com 2, ramo do `else`). Não confie em `$preview` para esconder algo na exportação sem testar. |
| Objeto com `%` na exportação | Ignorado no STL (a peça exportada não contém a maquete); aparece transparente na imagem. |
| `-D parte="..."` por parâmetro | Funciona; `-p/-P` ignora variável não literal em silêncio (visto neste projeto). |
| Corte cilíndrico de -1 mm a +1 mm além da face | Sem artefato de face coincidente (usado no piloto `suporte_celular_moto`). |
| Maquetes com `%` na parte "conferencia" | O STL traz só o que não tem `%` (berço e apoio montados); a imagem mostra celular e guidão transparentes. |
| Interseção vazia no OpenSCAD (`intersection` de sólidos disjuntos) | Código de saída **1**, sem arquivo, com a frase `Current top level object is empty.` |
| `import()` de arquivo inexistente | Código 1, sem arquivo, com `WARNING: Can't open import file`: **não é** interseção vazia; a verificação espacial trata como falha |
| `include` de arquivo inexistente | Código **0**, gera geometria e só avisa (`WARNING: Can't open include file`) |
| Erro de sintaxe | Código 1, sem arquivo, com `ERROR: Parser error` |
| Subtração com sobreposição `eps` de 0, 0,01 e 1 mm (cubo furado de lado a lado) | Nos motores Manifold e CGAL o volume saiu igual ao teórico nos três casos (`tests/test_furos_e_epsilon.py`, 26/09/2026): a exportação fecha a malha mesmo sem sobreposição. A convenção do épsilon continua (Guia Mestre): protege a pré-visualização e não depende do comportamento do motor. |
| `furo_gota` (círculo + ponta a 45°) | Área da seção = r²(1 + 3π/4). Com o eixo ao longo de y e a ponta para +z, a largura é d, o comprimento é h + 2·extra e a altura vai de -r até r·√2 acima do eixo (medido em `tests/test_furos_e_epsilon.py`). |

