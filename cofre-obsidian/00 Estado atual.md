---
tipo: estado
status: ativo
data: 2026-09-25
resumo: Estado atual do projeto 3D em uma página: onde estamos, últimas atividades, próximo passo e mapa de onde está cada coisa. Leia esta nota primeiro ao retomar.
fonte: repositório impressao-3d (params, config, testes) e notas do cofre; atualizada por scripts/cofre.py checkpoint
fatos:
  - maturidade do suporte v2 = M2 <- params/suporte_celular_moto_v2.meta.json#maturidade
  - criticidade do suporte v2 = C3 <- params/suporte_celular_moto_v2.meta.json#criticidade
  - maturidade do letreiro FAMÍLIA = M2 <- params/letreiro_familia.meta.json#maturidade
---
# Estado atual: Impressão 3D com IA

Projeto **pessoal** (uso e cunho pessoal, ver [[Regra do projeto - Uso pessoal]]): aprender e automatizar modelagem 3D por código para uma futura Bambu Lab A1 mini. Índice geral: [[Impressão 3D com IA - MOC]]. Decisões: [[02 Decisões]]. Pendências: [[03 Pendências]].

## Regras vigentes (uma linha cada)
- Nada de dado institucional; dados da família só o mínimo, nomes reais só em arquivo local (`params/*.local.json`).
- **Proibido alucinar:** fato do projeto vem de arquivo verificável ou nota com fonte; sem fonte, diga que não localizou. Ver [[Plano - Cofre como memória do projeto]].
- Depois de analisar um produto, **perguntar** se deve apresentá-lo nos programas ([[Regra - Validar antes de apresentar nos programas]]).
- Referências do usuário (rascunhos, desenhos, imagens) são arquivadas na hora em `Referências/` ([[00 Índice de referências]]); imagens só no cofre local.
- Peça funcional só é "produto" com maturidade M4 (C0 e C1) ou M5 (C2 e C3).

## Onde estamos
- Repositório local `C:\Users\marce\Projetos\impressao-3d`; GitHub privado `marcelofernandesgarcia-dev/projeto-impressao-3d-para-iniciantes-ia`.
- Ciclo `python scripts/ciclo.py <modelo>` verifica fabricação, maturidade, requisitos de uso e retenção espacial.
- Todos os modelos estão em **M2** (rascunho geométrico); nada foi impresso. Suporte de celular para moto v2 (C3): **descontinuado** em 2026-09-25 por decisão do usuário, nenhum trabalho adicional ([[Suporte de celular para moto v2]]). Letreiro FAMÍLIA (C0): [[Letreiro FAMÍLIA]].
- Skills do projeto: [[Skill ideia-para-peca-3d]], [[Skill openscad-parametrico]], [[Skill uso-e-viabilidade-3d]] e `acompanhamento-visual` (ritual de telas).

## Últimas atividades

- 2026-09-25 17:28: Plano de placas por cor (params/letreiro_familia_v2.placas.json) e scripts/placas_3mf.py criados; Bambu Studio abriu o 3MF so com geometria (placas nao respeitadas); janela do Teams passou a cobrir o Bambu na AOC da direita, automacao da interface pausada
- 2026-09-25 17:15: Impressao por cor registrada: 3 impressoes por produto (base preta; escrita e tampa pretas juntas; coracao vermelho translucido); teste de encaixe na mesa
- 2026-09-25 17:12: Letreiro FAMILIA v2 (disco e haste) aberto no OpenSCAD (2 janelas no notebook) e montado do disco importado no Bambu Studio (janela unica na AOC da direita); regra passa a ser usar sempre os programas sem perguntar
- 2026-09-25 17:05: Letreiro FAMILIA v2 criado em dois produtos (luz de disco e luz de haste): base redonda, escrita, coracao translucido e tampa; ciclo aprovado com medidas das luzes em hipotese; 11 testes novos; nao apresentado nos programas (aguarda pergunta e medidas do usuario)
- 2026-09-25 12:59: Atualizado Estado atual: seções Onde estamos e Próximo passo ainda citavam o suporte de celular v2 como ativo/aguardando validação; corrigido para refletir a descontinuação já registrada em Decisões e Pendências
- 2026-09-25 12:56: Consolidada pendência do conector do Obsidian e backup automático na main, confirmando (verificar_obsidian.py rodado em sessão remota) que só é resolvível em sessão local; PR #1 fechado sem merge por conter outras mudanças fora de escopo (letreiro FAMÍLIA, licença de fonte)
- 2026-09-25 12:40: Descontinuado o suporte de celular para moto v2 por decisão do usuário; pendências relacionadas ao produto marcadas como resolvidas (registro na cópia versionada cofre-obsidian/, a reconciliar com o cofre local)
- 2026-09-25 15:18: Programas abertos (OpenSCAD no notebook, Bambu Studio na AOC da direita); proporcoes do rascunho FAMILIA extraidas e registradas na nota de referencia; comparacao com a v1 (coracao 116x106 mm contra balao largo e raso do rascunho)
- 2026-09-25 08:52: Encerramento: conector do Obsidian reconfigurado pelo usuario (falta reabrir o Claude e rodar scripts/verificar_obsidian.py); backup no Drive feito; proximo passo: extrair a proporcao do rascunho FAMILIA e refazer o letreiro (v2), em conversa nova
- 2026-09-25 08:43: Backup do cofre criado e enviado ao Drive (976385 B conferidos); causa do conector do Obsidian achada (chave da configuracao recusada com 401); scripts/backup_cofre.py e scripts/verificar_obsidian.py com testes; guia no cofre

## Próximo passo
1. Plano do cofre concluído (V0 a V7, ver [[Plano - Cofre como memória do projeto]]). **Abrir conversa nova** e retomar por esta nota e por [[03 Pendências]]; medir a nova conversa com `python scripts/medir_sessao.py --sessao ID --registrar`.
2. Letreiro FAMÍLIA v2 criado em dois produtos ([[Letreiro FAMÍLIA v2 (disco e haste)]]); falta o usuário decidir se abre nos programas e medir as luzes (ver [[03 Pendências]]).
3. ~~Suporte de celular v2: aguarda a validação do usuário e os dados do componente.~~ Descontinuado em 2026-09-25; não tratar mais sobre esse suporte.

## Onde está cada coisa
- Código e testes: `scripts/`, `lib/`, `modelos/`, `params/`, `componentes/`, `tests/`. Skills: `.claude/skills/`.
- Busca no cofre: `python scripts/cofre.py buscar termo`. Índice das notas: [[01 Índice]].
- Referências arquivadas: `Referências/` (cofre local). Espelho versionado: `cofre-obsidian/` (sem imagens; `scripts/sincronizar_cofre.py`).

## Como ler o cofre (para a IA)
Ler esta nota e [[03 Pendências]]; depois **buscar** por termo em vez de abrir notas inteiras; conferir números no arquivo de origem; registrar com `checkpoint` ao terminar cada unidade de trabalho.
