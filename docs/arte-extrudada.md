# Arte em camadas de cor (Fase 4c, 24/09/2026)

Módulo `lib/arte_extrudada.scad`, modelo de exemplo `modelos/arte_exemplo.scad`.
Uso: `python scripts/ciclo.py arte_exemplo`

![Estrela (cor 1) e círculo (cor 2)](arte-exemplo.png)

## Como funciona
- Uma cor = um arquivo SVG. Todos os SVG da arte têm o **mesmo enquadramento** (largura e altura em mm, `viewBox` igual), para as camadas se alinharem.
- Cada camada é extrudada na sua altura e as camadas se empilham de baixo para cima, sem sobrepor volume.
- O modelo gera uma parte por cor (`cor_1`, `cor_2`), cada uma apoiada na mesa (z = 0), e a parte `montado` empilhada, só para conferência.
- Exemplo: `assets/svg/exemplo_estrela.svg` (3 mm) + `exemplo_circulo.svg` (2 mm). Desenhos geométricos próprios, sem autoria de terceiros.

## 3MF colorido: o que foi verificado
- O OpenSCAD 2025.09 **exporta** 3MF com cores (`basematerials`, uma cor por triângulo).
- O Bambu Studio 02.08.04.57 **não usa** essas cores. Ao importar, avisa "O 3mf não é do Bambu Lab, carregue apenas dados de geometria" e cria um objeto de um filamento só (volume 2.856,63 mm³ conferido).
- Caminho adotado: um STL por cor, importado no Bambu, com o filamento de cada peça trocado (botão direito > Trocar o filamento) e uma placa por cor (desligar "Permitir vários materiais na mesma placa" e organizar). O projeto do Bambu salvo em `stl/arte_exemplo.3mf` (não versionado) guarda essa atribuição.

## Regras (parametrizadas em `config/projeto.json`, funções puras em `scripts/regras.py`)
- `camada_cor_min_mm` = 0,8 (4 camadas de 0,2 mm). **Valor provisório**, sem impressão real.
- `camada_de_cor_aceitavel`: reprova camada mais fina que o mínimo. O modelo também barra por `assert` (`camada_cor_minima` em `lib/padroes.scad`).
- `sem_interferencia`: o volume do `montado` precisa ser a soma dos volumes das partes (tolerância relativa 1e-4). No `.esperado.json`: `"soma_de_partes": ["cor_1", "cor_2"]`.
- Novos campos do `.esperado.json`: `"camada_de_cor": true`, `"soma_de_partes": [...]`.

## Resultados medidos
| Parte | Medidas (mm) | Volume (mm³) |
|---|---|---|
| cor_1 (estrela) | 36 x 34 x 3 | 1.307,5 (área 435,83 mm² x 3) |
| cor_2 (círculo) | 12 x 12 x 2 | 225,8 |
| montado | 36 x 34 x 5 | soma das duas |

Bambu Studio, perfil 0.20mm Standard @BBL A1M, PLA Basic, uma placa por cor:
| Placa | Peça | Filamento | Peso | Tempo de impressão | Tempo total |
|---|---|---|---|---|---|
| 1 | estrela | 1 | 1,26 g (0,41 m) | 3 min 08 s | 9 min 18 s |
| 2 | círculo | 2 | 0,33 g (0,11 m) | 1 min 23 s | 7 min 29 s |

O "tempo total" inclui cerca de 6 min de preparo fixo da impressora.

## Limites
- Nenhuma peça foi impressa. Colagem das camadas e espessura mínima a validar na prática.
- Camadas empilhadas: a cor de cima só encosta na de baixo (cola). Encaixe com bolso, como no letreiro v2, é evolução possível.
- Arte de terceiros (por exemplo, desenhos da filha) só entra no Bloco 3, com o protocolo de autoria.
