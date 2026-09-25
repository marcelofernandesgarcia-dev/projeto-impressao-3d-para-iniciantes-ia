# Estudo de OpenSCAD e plano da skill `openscad-parametrico` (24/09/2026, versão 2)

> Regra do projeto: uso e cunho pessoal. Fontes de terceiros: só resumos próprios e links. O que vem dos vídeos **não foi validado por teste**. Texto produzido com apoio de IA, aguardando revisão humana.
> Versão completa e formatada: artefato privado https://claude.ai/artifact/8LWG3MaFPXYQBz4YNPRKD9

## Fontes lidas (transcrição)
- **Make With Tech, playlist "OpenSCAD Tutorials" (10 vídeos, todos lidos):** introdução ao CAD, suporte de prateleira, Thingiverse fora do ar, organizadores, personalizador, caixas, Blender, Customizer alternativo, projetar sem mouse, carrinhos.
- **MostlyBuilds (5):** modificar STL existente, Tutorial 1, Tutorial 2, melhor demonstração, braço de câmera (montagem, pouco OpenSCAD).
- **Introduções:** Giovana Tangerino, Edukatika (Parametric #5), mathcodeprint (início rápido).
- **Dallin Durfee, curso rápido (1 h 34):** lido até o minuto 56; faltam 2D e extrusão.
- **Atividade Maker, peças parametrizadas com IA (ChatGPT e OpenSCAD).**
- Sem relação: 5jYPz60cGlI (anúncio de gerador de 3D por IA). Sem transcrição: "PythonSCAD Step demonstration".

## O que aprendi
- **Depuração:** `#` destaca, `%` transparente, `!` só isto, `*` desliga; subtração com o cilindro maior que a peça.
- **Formas:** `$fn` baixo é forma (6 = hexágono); furo oval por `scale`; centralizar; preferir `d` a `r`.
- **Parâmetros:** nomes reconhecíveis; grupos e `[Hidden]` no Customizer; posições por fração do comprimento; unidade comentada.
- **Ordem de construção:** somar o sólido inteiro e só depois subtrair (a alça não fura a parede); transformações de baixo para cima; módulos com parâmetros e valores padrão; laços e `hull`.
- **Última definição vale** (variável redefinida no fim do arquivo): um vídeo usa, outro diz que dá erro. Testar.
- **Fluxo:** `import` de STL para corrigir peça; template mais parâmetros gera variações; teste de encaixe em fatia fina antes da peça grande; dobradiça com folga curta fundiu e quebrou; modo vaso; eixo com prego de 1,75 mm; cuidado com peças pequenas soltas.
- **IA escrevendo OpenSCAD:** pedir em etapas; erros vistos (furo cego por faltar "passante", conjunto com medidas do outro, "cada canto" mal entendido) foram achados olhando a peça; guardar o código, não só o STL. Falta transformar o pedido em números esperados **antes** de gerar.
- **Escolha e licença:** OpenSCAD para peça funcional e compartilhável, não para arte; reaproveitar modelo só com licença que permita e com crédito.
- Valores de terceiros (furo de 5,5 mm para um inserto, folga de cerca de 0,25 mm) são hipóteses.

## PythonSCAD (por documentação)
Fork do OpenSCAD com Python nativo, mesma interface e motor; aceita STL e 3MF; versão estável 1.1.2 segundo o site; tem teste no navegador. **Não confirmado:** licença exata, execução sem interface pela linha de comando e o conteúdo do vídeo "Step". Decisão: manter no radar; antes de usar, testar execução sem interface e gerar o mesmo STL de um modelo nosso (exige baixar o programa, com autorização).

## Plano da skill `openscad-parametrico` (11 funcionalidades)
Esqueleto de modelo; `lint_scad.py`; rotina de depuração; catálogo de idiomas testados; modificar STL existente; Customizer e variantes; preview leve com render pesado (`$preview`, a testar); licença de terceiros; **especificação verificável** (pedido vira `.esperado.json` antes de gerar); **ordem de construção** (somar e depois subtrair); registro e aprendizado.
Etapas: testar as hipóteses na nossa versão (inclui redefinir variável e ordem das transformações); escrever `SKILL.md` e referências; esqueleto e `novo_modelo.py`; `lint_scad.py`; gerador de especificação verificável; caso-piloto (suporte funcional para a moto); registro.
Proteções: uso pessoal; idioma só entra com teste; valores de terceiros como hipótese; nomes da família só em arquivo local; nunca inventar norma ou medida.

## Pendências
Nada validado por mim; Durfee dos minutos 56 a 94; PythonSCAD sem teste; licença da fonte Segoe Script; conferência das regras antes de vender (**informação normativa não localizada na base de conhecimento atualizada**). Não repetir sem fonte a sugestão de vídeo de PETG com revestimento "próprio para alimento".
