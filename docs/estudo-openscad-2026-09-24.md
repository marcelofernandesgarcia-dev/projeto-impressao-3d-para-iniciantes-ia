# Estudo de OpenSCAD e plano da skill `openscad-parametrico` (24/09/2026)

> Regra do projeto: uso e cunho pessoal. Fontes de terceiros: só resumos próprios e links. O que vem dos vídeos **não foi validado por teste**. Texto produzido com apoio de IA, aguardando revisão humana.
> Versão completa e formatada: artefato privado https://claude.ai/artifact/8LWG3MaFPXYQBz4YNPRKD9

## Fontes lidas (transcrição)
- Make With Tech, playlist "OpenSCAD Tutorials" (10 vídeos): lidos Blender para renderizar STL, Customizer alternativo, projetar sem mouse, suporte de prateleira. **Não lidos:** introdução ao CAD, Thingiverse fora do ar, organizadores, personalizador, caixas, carrinhos.
- Giovana Tangerino, introdução básica (D27Mp0YOgok); Edukatika, Modelagem 3D Parametric #5 (wTv-DxVEWoM).
- MostlyBuilds: modificar STL existente (qbA3TzUrJE0), Tutorial 1 (a69JHRydcdU), Tutorial 2 formas 3D (L3O5D0knD6M), melhor demonstração (KrFttd5D1cw), braço de câmera (tsuruZAcjIU, montagem, pouco OpenSCAD).
- Sem relação: 5jYPz60cGlI (anúncio de gerador de 3D por IA). Sem transcrição: PythonSCAD (fScMy2v9Nz8), conteúdo não verificado.

## O que aprendi
- **Depuração:** `#` destaca, `%` transparente, `!` só isto, `*` desliga; subtração com o cilindro maior que a peça; desenhar o objeto fora do `difference` para achá-lo.
- **Formas:** `$fn` baixo é forma (6 = hexágono, 3 = triângulo, 4 com topo pequeno = pirâmide); furo oval por `scale`; canto e chanfro; primitivas centralizadas facilitam a conta; preferir `d` a `r`.
- **Parâmetros:** variáveis com nome que o usuário reconhece; grupos `/* [Nome] */` e `/* [Hidden] */` no Customizer; posições por fração do comprimento; trigonometria para escoras.
- **Fluxo:** `import` de STL existente, preencher o furo e refazer; preview aproximado e render para exportar; Manifold acelera; template mais parâmetros gera muitas variações.
- **Escolha e licença:** OpenSCAD para peça funcional e compartilhável, não para arte; ao reaproveitar modelo, checar licença e creditar; Blender pode renderizar imagem para divulgação (atenção à escala metro contra milímetro).
- Valores de terceiros (furo de 5,5 mm para um inserto específico, folga de cerca de 0,25 mm) são hipóteses; conferir a folha de dados e medir peça impressa.

## O que falta ao projeto
Grupos do Customizer nos modelos; rotina de depuração; gerador de modelo novo (modelo, params, esperado, teste); verificador estático do `.scad`; receita de correção de STL; catálogo de idiomas. O `params/*.json` já usa o formato de conjuntos do Customizer do OpenSCAD.

## Plano da skill `openscad-parametrico`
Funcionalidades: esqueleto de modelo; `lint_scad.py`; rotina de depuração; catálogo de idiomas testados; modificar STL existente; Customizer e variantes; preview leve com render pesado (`$preview`, a testar); licença de terceiros; registro e aprendizado.
Estrutura: `SKILL.md`, `referencias/` (idiomas, depuração, customizer, licenças, escolha de ferramenta), `modelos/esqueleto.*`, `scripts/novo_modelo.py` e `lint_scad.py`.
Etapas: testar as hipóteses na nossa versão; escrever a skill e as referências; esqueleto e `novo_modelo.py` com testes; `lint_scad.py` com testes rodado nos modelos existentes; caso-piloto (suporte funcional para a moto); registro.
Proteções: uso pessoal; idioma só entra com teste que o prova; nomes da família só em arquivo local; nunca inventar norma ou medida.

## Pendências
Nada validado por mim; seis vídeos da playlist e dois sugeridos ("Curso rápido de OpenSCAD" e "Tutorial OpenSCAD, início rápido") não lidos; PythonSCAD sem estudo; licença da fonte Segoe Script; conferência das regras antes de vender (**informação normativa não localizada na base de conhecimento atualizada**).
