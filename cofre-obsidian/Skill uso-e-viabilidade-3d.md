---
tags: [impressao-3d, skill, uso, viabilidade]
data: 2026-09-24
tipo: skill
status: ativo
resumo: Skill que planeja e verifica peças pelo uso real: contexto, requisitos, criticidade, maturidade e verificação espacial.
---
# Skill uso-e-viabilidade-3d

Criada em 24/09/2026 em `.claude/skills/uso-e-viabilidade-3d/`, a partir do [[Estudo de uso e viabilidade - 24-09-2026]]. Segue a [[Regra do projeto - Uso pessoal]]. Fica entre a [[Skill ideia-para-peca-3d]] (entender a ideia) e a [[Skill openscad-parametrico]] (escrever e verificar o `.scad`).

**Para que serve:** definir o que a peça tem de fazer, para quem, onde e por quanto tempo, e como provar; classificar criticidade (C0 a C3) e maturidade (M0 a M5); decidir material e fixação; verificar retenção, folga, interferência e acesso do componente real.

**Fluxo:** G0 contexto de uso, G1 criticidade, G2 requisitos, G3 viabilidade, G4 conceito (Pugh), G5 risco (FMEA leve), G6 cena e verificação espacial, G6b apresentação para validação (pergunta ao usuário antes de abrir nos programas, ver [[Regra - Validar antes de apresentar nos programas]]), G7 provas baratas, G8 protótipo e uso.

**Regras:** nunca chamar de produto o que está abaixo do nível exigido; função primeiro; confirmar plausibilidade de toda medida; todo critério tem fonte e natureza; norma não localizada é declarada; sem simulação física; peça C3 exige revisão externa e base normativa.

**Código:** `scripts/requisitos.py`, `scripts/componentes.py`, `scripts/espacial.py`; dados em `componentes/`, `params/<modelo>.meta.json` e `params/<modelo>.requisitos.json`.

Ver [[Registro - F0 a F3 - Uso e viabilidade]] e [[Impressão 3D com IA - MOC]].
