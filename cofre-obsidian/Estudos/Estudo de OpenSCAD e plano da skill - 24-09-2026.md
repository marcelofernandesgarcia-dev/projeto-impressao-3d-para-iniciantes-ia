---
tipo: estudo
status: ativo
data: 2026-09-24
resumo: Estudo de vídeos sobre OpenSCAD, teste do PythonSCAD e plano da skill openscad-parametrico (versão 3).
---
# Estudo de OpenSCAD e plano da skill `openscad-parametrico` (24/09/2026, versão 3)

> Regra do projeto: uso e cunho pessoal. Fontes de terceiros: só resumos próprios e links. O que vem dos vídeos **não foi validado por teste** (exceto o teste do PythonSCAD, feito aqui). Texto produzido com apoio de IA, aguardando revisão humana.
> Versão completa e formatada: artefato privado https://claude.ai/artifact/8LWG3MaFPXYQBz4YNPRKD9

## Fontes lidas (transcrição)
- **Make With Tech, playlist "OpenSCAD Tutorials" (10 vídeos, todos):** introdução ao CAD, suporte de prateleira, Thingiverse fora do ar, organizadores, personalizador, caixas, Blender, Customizer alternativo, projetar sem mouse, carrinhos.
- **MostlyBuilds (5):** modificar STL existente, Tutorial 1, Tutorial 2, melhor demonstração, braço de câmera (montagem).
- **Introduções:** Giovana Tangerino, Edukatika (Parametric #5), mathcodeprint (início rápido).
- **Dallin Durfee, curso rápido (1 h 34): lido por inteiro.**
- **Atividade Maker, peças parametrizadas com IA (ChatGPT e OpenSCAD).**
- Sem relação: 5jYPz60cGlI (anúncio de gerador de 3D por IA). Sem transcrição: "PythonSCAD Step demonstration".

## O que aprendi
- **Depuração:** `#` destaca, `%` transparente, `!` só isto, `*` desliga; F5 pré-visualiza, F6 renderiza, F7 exporta STL.
- **Formas:** `$fn` baixo é forma (6 = hexágono); furo oval por `scale`; centralizar; preferir `d` a `r`; 2D (`square`, `circle`, `polygon`, `text`) só vira peça com `linear_extrude`, e `scale` no extrude faz cone ou pirâmide; `text` com `halign` e `valign` (baseline contra bottom).
- **Parâmetros:** nomes reconhecíveis; grupos e `[Hidden]` no Customizer; posições por fração do comprimento; unidade comentada.
- **Ordem de construção:** somar o sólido inteiro e só depois subtrair; agrupar com `union` antes de furar várias partes; transformações de baixo para cima; módulos com valores padrão; laços e `hull`.
- **Corte na face:** começar o cilindro 1 mm abaixo e deixá-lo 2 mm mais alto, para não deixar artefato.
- **Maquete do componente real** dentro do modelo (placa, celular, parafuso) para conferir alinhamento; comentar antes de renderizar.
- **Furos impressos saem menores** (relato de uma pessoa): furo de passagem um pouco maior; furo um pouco menor que o parafuso faz a rosca em plástico. **Hipótese.**
- **Última definição vale** (variável redefinida no fim do arquivo): um vídeo usa, outro diz que dá erro. Testar.
- **Fluxo:** `import` de STL para corrigir peça; teste de encaixe em fatia fina antes da peça grande; dobradiça com folga curta fundiu e quebrou; modo vaso; eixo com prego de 1,75 mm; cuidado com peças pequenas soltas.
- **IA escrevendo OpenSCAD:** pedir em etapas; erros vistos (furo cego por faltar "passante", conjunto com medidas do outro, "cada canto" mal entendido) foram achados olhando a peça; guardar o código, não só o STL. Falta transformar o pedido em números esperados **antes** de gerar.
- **Escolha e licença:** OpenSCAD para peça funcional e compartilhável, não para arte; reaproveitar modelo só com licença que permita e com crédito.

## PythonSCAD: testado nesta máquina
Zip portátil oficial `PythonSCAD-1.1.2-windows-x86-64.zip` (94 MB, release de 16/07/2026, GitHub `pythonscad/pythonscad`), hash SHA-256 conferido, executado em pasta temporária da sessão, sem instalar.
| Teste | Resultado |
|---|---|
| `.scad` sem interface (Manifold) | funciona (`pythonscad.com`) |
| `.py` sem interface | funciona com `--trust-python` (executa código arbitrário: só script próprio) |
| Cubo com furo | idêntico ao OpenSCAD 2025.09: 272 triângulos, volume 15.215,86 mm³ |
| `arte_exemplo` (SVG) | idêntico: 292 triângulos, volume 1.533,32 mm³ |
| `letreiro_papai_v2` (texto) | mesma caixa (114,878 x 48,307 x 20); volume 87.943,3 contra 87.981,2 (0,04%); 14.818 contra 14.994 triângulos |
Licença: GPL versão 2 com a exceção do CGAL (arquivo COPYING do repositório). Não vi STEP na documentação nem nos testes; o vídeo "Step" segue sem conteúdo verificado.
**Conclusão:** viável como motor alternativo, sem ganho comprovado hoje (94 MB a mais, texto ligeiramente diferente, `--trust-python`). Recomendação: manter o OpenSCAD como padrão e registrar o PythonSCAD como opção.

## Plano da skill `openscad-parametrico` (12 funcionalidades)
Esqueleto de modelo; `lint_scad.py`; rotina de depuração; catálogo de idiomas testados; modificar STL existente; Customizer e variantes; preview leve com render pesado (`$preview`, a testar); licença de terceiros; **especificação verificável** (pedido vira `.esperado.json` antes de gerar); **ordem de construção**; **maquete do componente real**; registro e aprendizado.
Etapas: testar as hipóteses na nossa versão (inclui redefinir variável, ordem das transformações e furos menores); `SKILL.md` e referências; esqueleto e `novo_modelo.py`; `lint_scad.py`; gerador de especificação verificável; caso-piloto (suporte funcional para a moto, com maquete do acessório); registro.
Proteções: uso pessoal; idioma só entra com teste; valores de terceiros como hipótese; nomes da família só em arquivo local; nunca inventar norma ou medida.

## Pendências
Nada dos vídeos validado por mim; PythonSCAD sem teste de STEP; licença da fonte Segoe Script; conferência das regras antes de vender (**informação normativa não localizada na base de conhecimento atualizada**). Não repetir sem fonte a sugestão de vídeo de PETG com revestimento "próprio para alimento".
