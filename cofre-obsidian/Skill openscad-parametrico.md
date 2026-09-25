---
tags: [impressao-3d, skill, openscad]
data: 2026-09-24
tipo: skill
status: ativo
resumo: Skill para escrever, depurar e verificar modelos OpenSCAD paramétricos; OpenSCAD como motor padrão e PythonSCAD como opção.
---
# Skill openscad-parametrico

Criada em 24/09/2026 em `.claude/skills/openscad-parametrico/`, após aprovação do plano em [[Estudo de OpenSCAD e plano da skill - 24-09-2026]]. Segue a [[Regra do projeto - Uso pessoal]]. Complementa a [[Skill ideia-para-peca-3d]] (esta cuida da ideia; aquela, do código).

**Decisões do usuário (24/09/2026):** criar a skill com 12 funcionalidades; caso-piloto = suporte de celular para moto com maquete do componente; **OpenSCAD segue como motor padrão** (PythonSCAD só opção); arquivos do teste do PythonSCAD apagados.

**Conteúdo:** `SKILL.md` (fluxo em 7 etapas); `esqueleto/` (modelo, params, esperado); `scripts/novo_modelo.py` e `scripts/lint_scad.py` (regras L1 a L6); referências `idiomas-testados.md`, `depuracao.md`, `hipoteses-a-validar.md`.

**Testado aqui (OpenSCAD 2025.09):** última definição de variável vale (com aviso); transformação mais interna age primeiro; `$preview` é falso na exportação; objeto com `%` não vai ao STL.

**Piloto:** `modelos/suporte_celular_moto.scad` (berço + apoio no guidão). Decisões do usuário (24/09/2026): celular **Galaxy A57 com capa robusta** (167,5 x 82,8 x 12,9 mm), guidão de **22 mm** (ajustado em teste pelo usuário; antes 45 mm), cinta de **25 mm**, suporte **ao lado da manopla**. Todas as medidas são informadas, não conferidas no aparelho; a tabela das capas é estimativa.
Peças: berço (89,6 x 130 x 9 mm, ranhuras das pontas para a cinta do celular e duas centrais para a cinta do guidão) e apoio (60 x 38,45 x 14 mm, canal em arco de 23 mm impresso para cima, sem suporte). Ciclo aprova berço, apoio e a mesa com os dois (2 componentes). Variantes `sem_capa`, `capa_fina`, `capa_media` em `params/`.
**Limitações:** a cinta do guidão fecha entre o celular e a placa (o celular apoia sobre ela); paredes de 6 mm não cobrem a espessura da capa robusta (retenção depende da cinta do celular); diâmetro do guidão a conferir com paquímetro; sem impressão real; vibração, calor, sol e segurança em moto não verificados.

**Teste ao vivo (24/09/2026, com o usuário acompanhando):** o piloto foi aberto no OpenSCAD (aba nova, mesma janela), previsto com F5 (berço e conferência com celular e guidão de 22 mm transparentes) e importado no Bambu Studio (janela existente, projeto novo, dois objetos, arranjo automático). Estimativa do fatiador, PLA padrão, bico 0,4: 14,51 m e 43,99 g de filamento, 1 h 1 min de impressão (1 h 8 min no total). São estimativas do programa, não medição. Uso do idioma testado: `parte = "conferencia";` acrescentado no fim do editor faz a última definição valer (o aviso `was overwritten` é o mesmo da regra L2 do lint); desfeito depois, arquivo intacto. Projeto do Bambu não salvo. Suporte de impressão não conferido no perfil.

**Estado:** 339 testes passam (14 novos). Pendências: conferir o celular no aparelho e definir a fixação e a capa usada; validar hipóteses por impressão; refazer o FAMÍLIA com as duas skills.

Ver [[Impressão 3D com IA - MOC]].

**Atualização (F0 a F3):** o piloto agora tem `meta.json` (M2, C3), requisitos R1 a R9, catálogo de componentes e verificação espacial. O ciclo **reprova o suporte atual em R1** (o celular sai por +Z e por levantar o lado -Y), o que é o comportamento correto até o redesenho. Ver [[Registro - F0 a F3 - Uso e viabilidade]] e [[Skill uso-e-viabilidade-3d]].
