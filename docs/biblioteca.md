# Biblioteca de módulos (`lib/`)

Módulos OpenSCAD parametrizados, genéricos e testados. Nenhum usa desenho de terceiros. Valores comuns em `lib/padroes.scad`, que **devem coincidir** com `config/projeto.json` (há teste). Todos os valores de parede (1,2 mm), folga (0,25 mm, tipo close; antes 0,3 mm) e balanço (45°) são **provisórios ou informados** (a folga vem da tabela do usuário de 26/09/2026), sem validação por impressão real.

Uso: `use <../lib/argola.scad>` e `include <../lib/padroes.scad>` no modelo.

| Módulo | Arquivo | Assinatura (padrões) | Imprime |
|---|---|---|---|
| `texto_relevo` | `texto.scad` | `(texto="TESTE", tamanho=18, altura=1, fonte, halign, valign)` | base em z = 0; posicionar sobre a peça |
| `argola_chaveiro` | `argola.scad` | `(diam_externo=12, diam_furo=5, espessura=3)` | deitada, sem suporte |
| `moldura` | `moldura.scad` | `(abertura=[60,40], apoio=2, borda=4, espessura=5, rebaixo=2.5, raio_canto=3, chanfro=0.6)` | face frontal na mesa (z = 0); rebaixo abre para cima; chanfro na borda inferior |
| `base_standee` | `standee.scad` | `(espessura_chapa=3, largura_chapa=60, largura_base=70, profundidade_base=20, altura_base=10, ranhura=6, folga, chanfro=1)` | como modelada, ranhura para cima |
| `pino` | `encaixe.scad` | `(diam=5, altura=2.5, chanfro=0.6)` | eixo na vertical, ponta chanfrada |
| `soquete` | `encaixe.scad` | `(diam=5, profundidade=2.8, folga, chanfro=0.6, extra=0.01)` | volume a subtrair; entrada chanfrada |

Cada módulo valida seus parâmetros com `assert` (a renderização falha com mensagem clara): parede mínima, folgas não negativas, encaixe do chanfro, dimensões positivas, etc.

### Fase 4b (24/09/2026)
| Módulo | Arquivo | Assinatura (padrões) | Observação |
|---|---|---|---|
| `texto_unido` | `texto_unido.scad` | `(texto="ORE", tamanho=10, altura=2, fonte, espacamento=0.8)` | Letras fundidas em uma peça (técnica de letreiro multipartes). `espacamento < 1` aproxima as letras. Medido com Liberation Sans Bold, tamanho 10: funde com <= 0,85 ("ORE", "TESTE") e <= 0,8 ("amor"); com 0,9 ou mais continuam soltas. Confira sempre com `componentes: 1` no `.esperado.json`. |

**Regra de folga:** folga no modelo (geometria) **ou** compensação do fatiador, nunca as duas (a folga dobra). Detalhes e procedimento de calibração em `docs/calibracao-folga.md`.

**Analisador de STL externo** (`scripts/analisar_stl.py`), para arquivos de IA ou de terceiros:
```powershell
python scripts\analisar_stl.py modelo.stl
python scripts\analisar_stl.py modelo.stl --medida z=122 --saida modelo_122.stl
```
Confere malha fechada, peças separadas, medidas, volume, balanço e unidade suspeita; com `--medida` reescala uniformemente (medida real de um paquímetro) e assenta na mesa. Aceita STL binário e ASCII; 3MF ainda não. Códigos: 0 sem erros (pode haver avisos), 1 erros, 2 uso inválido.

## Modelos que usam a biblioteca
- `modelos/placa_teste.scad`: texto em relevo e furos escareados. Refatorada para usar `lib/`; STL idêntico byte a byte ao anterior.
- `modelos/exemplo_biblioteca.scad`: `parte` = `chaveiro`, `suporte` ou `moldura`.
- `modelos/letreiro_papai.scad`: primeiro letreiro ("PAPAI é fo#a!"), com fundo por fechamento; ver `docs/letreiro-papai.md`.
- `modelos/letreiro_papai_v2.scad`: letreiro em duas cores (palavra + frase que se encaixa), em pé, com verificação de estabilidade; ver `docs/letreiro-papai-v2.md`.
- `modelos/arte_exemplo.scad` + `lib/arte_extrudada.scad`: arte em camadas de cor a partir de SVG (uma parte por cor); ver `docs/arte-extrudada.md`.
- `modelos/calibracao_folga.scad`: placas de soquetes e de pinos para calibrar a folga (ver `docs/calibracao-folga.md`).
- `modelos/letreiro_exemplo.scad`: palavra com letras fundidas (`texto_unido`); reprova se as letras não se fundirem.
- `modelos/placa_dividida.scad`: placa de 300 mm em duas metades (A com pinos, B com soquetes) por meia-junta; `parte` = `A`, `B` ou `montado`. **B é virada 180° para imprimir** (`imprimir = true`), assim a aba fica na mesa e os soquetes abrem para cima.

## Verificações automáticas (`python -m unittest discover -s tests`)
- Medidas (caixa envolvente) e volume de cada módulo, comparados a fórmulas analíticas, com o fator de aproximação poligonal de `$fn = 64` (0,99839).
- Um caso de borda e vários de erro por módulo, incluindo valores um centésimo acima e abaixo do limite.
- `balanco_mm2` (faces suspensas além de 45° que não encostam na mesa) em toda peça imprimível; 0 mm² para todos os modelos da biblioteca. O Bambu Studio vem com suporte desligado, então o fatiamento sozinho não prova que a peça dispensa suporte; esta verificação prova.
- Metade B sem virar reprova, como esperado.

## Resultados no Bambu Studio (A1 mini, 0.20 mm Standard, PLA Basic, suporte desligado)
Metades A e B da placa dividida, fatiadas juntas em 24/09/2026: 18,52 m, 56,12 g, 1 h 6 min de impressão, 1 h 13 min no total, 40 camadas (8 mm). O programa mostrou um **aviso sério de conflito de caminhos entre as duas peças** (camada 26), relacionado ao posicionamento após "Organizar"; espaçar mais as peças antes de imprimir de verdade.

## Não validado
- Folgas, paredes e o encaixe em si: exigem peça impressa.
- Estabilidade real da base de suporte (`base_standee`).
- Fatiamento individual do chaveiro, suporte e moldura.
