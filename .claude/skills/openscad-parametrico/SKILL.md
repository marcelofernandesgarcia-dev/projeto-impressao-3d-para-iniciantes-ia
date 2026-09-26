---
name: openscad-parametrico
description: Escreve, corrige e verifica modelos OpenSCAD paramétricos neste projeto (peças funcionais, suportes, caixas, encaixes, modificação de STL existente). Use ao criar um modelo .scad novo, depurar um .scad que não renderiza ou sai errado, transformar um pedido em medidas verificáveis antes de modelar, ou incluir a maquete de um componente real (celular, placa, parafuso) para conferir folga e alinhamento. Para transformar uma ideia ou imagem de referência em peça, use antes a skill ideia-para-peca-3d.
---

# OpenSCAD paramétrico

Motor padrão do projeto: **OpenSCAD 2025.09 (Manifold)**. O PythonSCAD é só opção (testado em 24/09/2026: geometria idêntica em 2 de 3 modelos, sem ganho comprovado). Ver `docs/estudo-openscad-2026-09-24.md`.

> **Regra do projeto: uso e cunho pessoal.** Nomes e dados da família só em `params/<modelo>.local.json` (fora do Git).

## Fluxo (não pular etapas)

1. **Especificação verificável antes de modelar.** Transforme o pedido em números: `python .claude/skills/openscad-parametrico/scripts/novo_modelo.py <nome> --caixa X Y Z --criticidade C1` cria o modelo a partir do esqueleto, `params/<nome>.json`, `params/<nome>.esperado.json` e `params/<nome>.meta.json` (maturidade M1). Preencha as medidas esperadas **antes** de escrever a geometria. Toda medida que não veio do usuário nem de medição real é marcada como **provisória** no comentário.
2. **Esqueleto** (`esqueleto/modelo.scad`): parâmetros no topo com unidade, derivados, `assert` para o que não pode acontecer, módulos, saída por `parte`. Usa `lib/padroes.scad`.
3. **Ordem de construção, a "abordagem do escultor"** (`referencias/idiomas-testados.md`; Guia Mestre do usuário): construa a massa sólida completa e faça **todas as subtrações e furos por último**, dentro de um único `difference()`; some o sólido inteiro, subtraia depois; agrupe com `union` antes de furar várias partes; corte que começa 1 mm abaixo da face e sobra 2 mm acima; a transformação mais interna age primeiro.
4. **Maquete do componente real.** Módulo `maquete_<componente>()` com as medidas do objeto real. Duas formas, ambas **fora** da peça impressa: (a) chamada com `%` na parte `"conferencia"`, só para olhar; (b) como **parte própria** (`parte = "maquete_<componente>"`), sem `%`, listada em `params/<modelo>.esperado.json` com `"imprimivel": false`, para a verificação espacial medir folga, retenção e interferência (skill `uso-e-viabilidade-3d`, `scripts/espacial.py`). Medidas do componente vêm de `componentes/*.json` e são ligadas por `componentes/vinculos.json`.
5. **Lint:** `python .claude/skills/openscad-parametrico/scripts/lint_scad.py modelos/<nome>.scad` (ponto e vírgula depois de transformação, variável sobrescrita, `$fn` sem valor, `parte` sem `assert`, maquete na saída, literal de medida sem comentário de unidade).
6. **Ciclo do projeto:** `python scripts/ciclo.py <nome>` (peça única, sem suporte, sem interferência, em pé, cabe em 180 mm) e, se houver `params/<nome>.requisitos.json`, os requisitos de uso. Todo modelo tem `params/<nome>.meta.json` (maturidade e criticidade). Sem isso não está pronto.
7. **Registrar:** nota no cofre, cópia em `cofre-obsidian/`, commit e push; problema novo em `referencias/depuracao.md` e `ebook/erros.json`.

## Depuração (F5 pré-visualiza, F6 renderiza, F7 exporta)
`#` destaca, `%` transparente, `!` só isto, `*` desliga. Detalhes e erros comuns em `referencias/depuracao.md`. Em linha de comando, `$preview` é **falso** (testado): não use para esconder algo que deve sumir na exportação sem testar.

## Modificar STL existente
`import("arquivo.stl")` e subtrair/somar sólidos. Verifique licença do original antes de compartilhar ou vender (crédito e permissão de modificação). Guarde o original em `originais/` (fora do Git).

## Customizer e variantes
Conjuntos em `params/<nome>.json` (parameterSets). Passe cada parâmetro com `-D` (nunca `-p/-P`: ignora variável não literal em silêncio). Grupos com `/* [Nome] */`; `/* [Hidden] */` para derivados.

- **STL e 3MF:** exporte a geometria em STL (`ciclo.py` já faz). O 3MF com cores, filamento e placas deve ser **salvo pelo Bambu Studio**: um 3MF montado por script abriu só com a geometria e sem as placas (26/09/2026). `scripts/placas_3mf.py --stl-por-placa` gera um STL por placa para importar.

## Ferramentas prontas do projeto (Guia Mestre, Fase 2)
- **Folga por tipo de encaixe:** `folga_do_tipo("press" | "close" | "slide" | "loose")` em `lib/padroes.scad` (0,15 / 0,25 / 0,30 / 0,40 mm, diametral, informada pelo usuário; tabela em `config/projeto.json`). `folga_furo` e `folga_encaixe` valem o tipo `close`. Tipo desconhecido interrompe a geração.
- **Furo horizontal sem suporte:** `furo_gota(d, h, extra)` em `lib/furos.scad` (círculo com ponta a 45°); some a folga ao diâmetro.
- **Épsilon:** `extra` (padrão 1 mm) prolonga cada corte para fora das faces; 0,01 mm também foi testado (mesmo furo limpo nos dois motores). Nunca deixe corte exatamente na face.
- **Quatro vistas:** `python scripts/vistas.py modelos/<arquivo>.scad [-D 'parte="montado"'] [--html]` gera isométrica, frente, direita e topo com câmera fixa, para comparar com a referência e para mostrar ao usuário.
- **Comparar malhas:** `python scripts/comparar_malhas.py A.stl B.stl [--alinhar] [--minimo 0.95]` calcula o IoU (interseção sobre união) com o motor da verificação espacial.

## Regras de honestidade
- **Testado aqui** ≠ **visto em vídeo**. Só entra em `idiomas-testados.md` o que foi executado nesta versão do OpenSCAD.
- Valores **informados pelo usuário** (pesquisa dele, sites que julgou confiáveis) são a referência do projeto, marcados "informado"; valores de vídeos e de terceiros sem essa validação são **hipótese**. Nos dois casos, o que depende da impressora (folgas, furo que sai menor) só vira "confirmado" com peça impressa e medida.
- Nunca invente medida de componente: peça a medida ao usuário ou marque `provisória`.
- Marque o que teve apoio de IA e o que ainda não foi impresso.
- Norma não localizada: `Informação normativa não localizada na base de conhecimento atualizada.`

## Arquivos
- `esqueleto/modelo.scad`, `esqueleto/params.json`, `esqueleto/esperado.json`, `esqueleto/meta.json`: base dos modelos novos.
- `referencias/idiomas-testados.md`, `referencias/depuracao.md`, `referencias/hipoteses-a-validar.md`.
- `scripts/novo_modelo.py`, `scripts/lint_scad.py` (só biblioteca padrão).
