---
name: uso-e-viabilidade-3d
description: Planeja, verifica e classifica peças 3D pelo USO real (função, espaço, pessoa, ambiente, risco) antes e depois de modelar. Use ao iniciar qualquer peça funcional (suporte, encaixe, caixa, reposição, mecanismo, peça de veículo ou de calor), ao definir requisitos verificáveis, ao decidir material e fixação, ao analisar retenção, folga e acesso do componente real, ao classificar criticidade (C0 a C3) e maturidade (M0 a M5), e sempre que uma peça for chamada de "pronta", "aprovada" ou "produto". Vem antes de openscad-parametrico e depois de ideia-para-peca-3d.
---

# Uso e viabilidade

Origem: estudo de 24/09/2026 (`docs/estudo-uso-viabilidade-2026-09-24.md`), criado depois que o suporte de celular para moto passou no ciclo de fabricação e **não servia**: nada prendia o celular. O ciclo prova que a peça é imprimível; esta skill prova que ela **funciona no uso**.

> **Regra do projeto: uso e cunho pessoal.** Nomes e dados da família só em arquivos `.local.json`. Peça de criticidade C3 (segurança, saúde, alimento, crianças, veículo em movimento) exige o que está em `referencias/categorias-e-criticidade.md`.

## Quando usar cada skill
- **ideia-para-peca-3d**: entender a referência do usuário (imagem, rascunho, vídeo) e as alternativas visuais.
- **uso-e-viabilidade-3d** (esta): o que a peça tem de fazer, para quem, onde, por quanto tempo, e como provar.
- **openscad-parametrico**: escrever, depurar e verificar o `.scad`.

## Fluxo (portões G0 a G8; não pular; o rigor depende da criticidade)
Detalhes de cada portão em `referencias/gates.md`.

| Portão | O que produz | Documento |
|---|---|---|
| G0 Contexto de uso | quem, onde, como instala e retira, forças, ambiente, acessos | `modelos-de-documento/ficha-de-uso.md` |
| G1 Criticidade | C0 a C3, define o rigor | `referencias/categorias-e-criticidade.md` |
| G2 Requisitos | `params/<modelo>.requisitos.json` (IDs, "deve", critério, método, fonte) | `modelos-de-documento/requisitos.md` |
| G3 Viabilidade | processo, material, tamanho, tempo, conflitos material x máquina | `modelos-de-documento/viabilidade.md` |
| G4 Conceito | 2 a 3 alternativas comparadas contra os requisitos | `modelos-de-documento/pugh.md` |
| G5 Risco (C2 e C3) | modos de falha, severidade, ocorrência, detecção, ação | `modelos-de-documento/fmea-leve.md` |
| G6 Cena e verificação espacial | maquetes dos componentes reais e verificações automáticas | skill `openscad-parametrico`, `scripts/espacial.py` |
| G6b Apresentação para validação | apresenta a peça nos programas (OpenSCAD e Bambu Studio) sem perguntar, para o usuário acompanhar | `.claude/skills/acompanhamento-visual` |
| G7 Provas baratas | gabarito 1:1 em papel, fatia de teste do encaixe, cupom de folga | `referencias/ajustes-e-tolerancias.md` |
| G8 Protótipo e uso | impressão, teste de uso, registro | ficha de teste no cofre |

## Regras de honestidade
0. **Depois da análise, apresente a peça nos programas sem perguntar** (portão G6b, regra de 25/09/2026, que substitui a de 24/09): abra ou atualize no OpenSCAD, importe no Bambu Studio e resuma o resultado (passou, reprovou, pendente, maturidade). A validação da peça é do usuário.
1. **Nunca chame de "produto", "aprovado" ou "pronto" o que está abaixo do nível de maturidade exigido** (ver `referencias/maturidade.md`). O ciclo barra isso (`params/<modelo>.meta.json`).
2. **Função primeiro:** peça funcional sem requisito de função verificável é rascunho (M2), mesmo com o ciclo verde.
3. **Confirme unidade e plausibilidade** de toda medida recebida. Se parecer errada (zero a mais, milímetro por centímetro), pergunte antes de usar. Nunca use o valor duvidoso "para ver".
4. **Todo critério tem fonte** e natureza: `medido`, `informado`, `decisao_do_usuario`, `hipotese` ou `norma`. Números de blog ou de vídeo entram como `hipotese` até nosso teste.
5. **Nunca invente norma, lei, prazo ou valor legal.** Contato com alimento, pele, crianças, uso de celular em moto e ensaio de veículo: `Informação normativa não localizada na base de conhecimento atualizada.` Peça C3 desses grupos não é produzida só com este método.
6. **Sem simulação física:** as verificações são geométricas. Vibração, fadiga, fluência, calor e escorregamento só se provam com impressão e uso; diga isso.
7. **Dimensões humanas** (mão, luva, alcance): medir no próprio usuário e registrar com data; nunca tabela genérica.
8. **Plano antes da ação**: apresente diagnóstico, arquivos, sequência e riscos e espere a aprovação antes de criar ou alterar arquivos. Leitura e inspeção são livres.
9. **Marque o que teve apoio de IA** e o que ainda não foi impresso.

- **Medida padrão de norma ou de fabricante** (rosca, bocal, parafuso): só com fonte citada e consultada na sessão, registrada no catálogo de componentes como "informado" (ou "medido", se você mediu). Sem fonte: "não localizado"; nunca de memória.
- **Publicar um modelo** (MakerWorld, Printables ou qualquer outro lugar): só a partir de M5, com foto do produto **real** impresso e aviso de apoio de IA; renderização não vale como foto. Ver `referencias/maturidade.md`.

## Arquivos desta skill
- `referencias/gates.md`, `categorias-e-criticidade.md`, `maturidade.md`, `materiais-e-ambiente.md`, `fixacoes.md`, `ajustes-e-tolerancias.md`, `ergonomia.md`
- `modelos-de-documento/ficha-de-uso.md`, `requisitos.md`, `viabilidade.md`, `pugh.md`, `fmea-leve.md`, `relatorio-de-falha.md` (quando uma peça impressa falhar)
- Código do projeto que esta skill usa: `scripts/requisitos.py` (validação), `scripts/componentes.py` (catálogo e plausibilidade), `scripts/espacial.py` (verificação espacial), `params/<modelo>.meta.json` e `params/<modelo>.requisitos.json`.
