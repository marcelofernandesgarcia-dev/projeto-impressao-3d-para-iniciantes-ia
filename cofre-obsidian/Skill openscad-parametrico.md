---
tags: [impressao-3d, skill, openscad]
data: 2026-09-24
---
# Skill openscad-parametrico

Criada em 24/09/2026 em `.claude/skills/openscad-parametrico/`, após aprovação do plano em [[Estudo de OpenSCAD e plano da skill - 24-09-2026]]. Segue a [[Regra do projeto - Uso pessoal]]. Complementa a [[Skill ideia-para-peca-3d]] (esta cuida da ideia; aquela, do código).

**Decisões do usuário (24/09/2026):** criar a skill com 12 funcionalidades; caso-piloto = suporte de celular para moto com maquete do componente; **OpenSCAD segue como motor padrão** (PythonSCAD só opção); arquivos do teste do PythonSCAD apagados.

**Conteúdo:** `SKILL.md` (fluxo em 7 etapas); `esqueleto/` (modelo, params, esperado); `scripts/novo_modelo.py` e `scripts/lint_scad.py` (regras L1 a L6); referências `idiomas-testados.md`, `depuracao.md`, `hipoteses-a-validar.md`.

**Testado aqui (OpenSCAD 2025.09):** última definição de variável vale (com aviso); transformação mais interna age primeiro; `$preview` é falso na exportação; objeto com `%` não vai ao STL.

**Piloto:** `modelos/suporte_celular_moto.scad`. Medidas do **Samsung Galaxy A57 sem capa (161,5 x 76,8 x 6,9 mm), informadas pelo usuário em 24/09/2026**; origem não conferida com paquímetro. Variantes com capa fina, média e robusta (estimativas informadas) em `params/suporte_celular_moto.json`, com esperados em `params/esperado_capas/`. Ciclo aprova 83,6 (sem capa), 85,8, 87,6 e 89,6 mm de largura x 110 x 9 mm. Fixação na moto **não projetada**; furos M5 e ranhuras de cinta são pontos de partida provisórios; sem impressão real; vibração, calor e segurança não verificados. A câmera pode acrescentar 1,5 a 2,5 mm de espessura (informado).

**Estado:** 338 testes passam (13 novos). Pendências: conferir o celular no aparelho e definir a fixação e a capa usada; validar hipóteses por impressão; refazer o FAMÍLIA com as duas skills.

Ver [[Impressão 3D com IA - MOC]].
