# Fixações e retenção

Valores de fontes de terceiros: **hipóteses até teste nosso**.

## Retenção do componente (o que impede de sair)
Para cada peça que segura um objeto, liste as **6 translações** (±X, ±Y, ±Z) e os **basculamentos** por cada borda. Cada uma deve estar bloqueada por uma característica (parede, garra, batente, trava, cinta) **ou** declarada como caminho de inserção, com o que a trava depois (cinta, trava, ajuste). A verificação `retencao` faz essa conta (`scripts/espacial.py`).

## Garras e ganchos (encaixe elástico)
- Relação comprimento/espessura do braço: 8:1 a 10:1 em PLA; 5:1 a 8:1 em PETG, como ponto de partida.
- Deformação admissível: 10 a 15% do alongamento na ruptura do material (fontes citam PLA cerca de 8% e PETG cerca de 24%).
- Braço afinado de 100% na base a 50% na ponta.
- **Flexão paralela às camadas.** Braço em pé quebra entre camadas (resistência em XY é 4 a 5 vezes a de Z, segundo fontes).
- Paredes de 3 a 4 linhas (1,2 mm com bico de 0,4 mm).
- Garra que avança sobre o objeto e fica sob balanço: face de baixo a 45° (regra do projeto: balanço até 45°) para imprimir sem suporte.

## Insertos térmicos e parafusos
Inserto térmico supera rosca impressa em resistência e reuso (fontes). Boss sólido com perímetros contínuos; furo com 1,0 a 1,5 mm de folga de fundo; diâmetro do furo depende da marca do inserto (conferir na ficha do fabricante). Para carga, prefira parafuso passante com porca.

## Cintas
A cinta é componente auxiliar: **modele o percurso** (maquete `maquete_cinta`) e verifique que não cruza o objeto nem a peça fora das ranhuras. Ranhura: comprimento = largura da cinta + folga; largura = espessura da cinta + folga. Cinta que passa entre a peça e o objeto deixa o objeto apoiado sobre ela: prefira canal raso na peça, no nível da superfície.

## Vibração
Fontes de modelos de suporte de guidão registram que prender sozinho não basta e citam garras com porca, cordas elásticas e cola epóxi; um modelo declara não ter solução para afrouxamento. **Prever travamento** (contra-porca, trava, cola, cinta) e registrar o teste esperado.

## Registro
Toda fixação escolhida entra no G4 (Pugh) e no G5 (FMEA) com o modo de falha esperado e o teste que o cobre.
