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
- Todos os modelos estão em **M2** (rascunho geométrico); nada foi impresso. Suporte de celular para moto v2 (C3): **descontinuado** em 2026-09-25 (era teste, sem mais relevância; ver [[02 Decisões]]). Letreiro FAMÍLIA (C0): [[Letreiro FAMÍLIA]].
- Skills do projeto: [[Skill ideia-para-peca-3d]], [[Skill openscad-parametrico]], [[Skill uso-e-viabilidade-3d]] e `acompanhamento-visual` (ritual de telas).

## Últimas atividades

- 2026-09-25 12:28: Suporte de celular para moto v2 descontinuado por decisão do usuário (era teste); resolvidas as 5 pendências relacionadas em 03 Pendências e atualizado 00 Estado atual e a observação em params/suporte_celular_moto_v2.meta.json; não tratar mais sobre esse suporte
- 2026-09-25 12:26: Pesquisada a licença da Segoe Script (fonte oficial Microsoft Learn): imprimir/fabricar e vender com a fonte parece permitido, restrição é sobre redistribuir o arquivo da fonte; registrado como decisão do assistente com fonte, pendência marcada resolvida (decisão final de venda continua à parte, por regra do projeto)
- 2026-09-25 12:24: Letreiro FAMÍLIA v2: mesmo ajuste do B_bloco aplicado ao B_cursiva (coracao_largura 116 para 88mm), por simetria e mesma aritmética (180 - coracao_x 92); ainda sem render/verificação
- 2026-09-25 12:23: Letreiro FAMÍLIA v2: gravado rascunho em params/letreiro_familia.json (conjunto B_bloco, coracao_largura=88mm = 180 - coracao_x 92, aritmética, não verificado por render); ainda falta: rodar ciclo.py localmente com OpenSCAD para confirmar bounding box real e colisão com os nomes, e o mesmo ajuste falta em B_cursiva (mesmo coracao_x=92, ainda com coracao_largura=116 herdado)
- 2026-09-25 12:20: Letreiro FAMÍLIA v2: resolvida a pendência de largura máxima e cor do coração (translúcido, decisão do usuário; largura máxima 180 mm, decisão do assistente com base no limite físico da A1 mini, a pedido do usuário para um teste)
- 2026-09-25 12:14: Diagnosticado verificar_obsidian.py em sessão remota (Obsidian não aberto, esperado); registradas 2 pendências em 03 Pendências explicando que o acesso ao Obsidian só é resolvível em sessão local; aberta PR #1 (branch claude/obsidian-verification-script-7lgizd) com as pendências; monitoramento da PR ativo (webhook + check-in em 1h), a ser encerrado quando a PR mergear
- 2026-09-25 08:52: Encerramento: conector do Obsidian reconfigurado pelo usuario (falta reabrir o Claude e rodar scripts/verificar_obsidian.py); backup no Drive feito; proximo passo: extrair a proporcao do rascunho FAMILIA e refazer o letreiro (v2), em conversa nova
- 2026-09-25 08:43: Backup do cofre criado e enviado ao Drive (976385 B conferidos); causa do conector do Obsidian achada (chave da configuracao recusada com 401); scripts/backup_cofre.py e scripts/verificar_obsidian.py com testes; guia no cofre
- 2026-09-25 07:13: V7 e fechamento do plano: scripts/medir_sessao.py, Metricas de sessao com linha de base (carga fixa 37007 B para 30465 B); plano V0 a V7 concluido
- 2026-09-25 07:11: V6: scripts/referencias.py (listar, capturar, registrar, verificar), meta.json com origem_da_ideia e referencias exigidos pelo ciclo, tabela referencia no ebook e etapa 0 na skill ideia-para-peca-3d

## Próximo passo
1. Plano do cofre concluído (V0 a V7, ver [[Plano - Cofre como memória do projeto]]). **Abrir conversa nova** e retomar por esta nota e por [[03 Pendências]]; medir a nova conversa com `python scripts/medir_sessao.py --sessao ID --registrar`.
2. Refazer o letreiro FAMÍLIA (v2) com a proporção extraída do rascunho arquivado; depende das respostas listadas em [[03 Pendências]].

## Onde está cada coisa
- Código e testes: `scripts/`, `lib/`, `modelos/`, `params/`, `componentes/`, `tests/`. Skills: `.claude/skills/`.
- Busca no cofre: `python scripts/cofre.py buscar termo`. Índice das notas: [[01 Índice]].
- Referências arquivadas: `Referências/` (cofre local). Espelho versionado: `cofre-obsidian/` (sem imagens; `scripts/sincronizar_cofre.py`).

## Como ler o cofre (para a IA)
Ler esta nota e [[03 Pendências]]; depois **buscar** por termo em vez de abrir notas inteiras; conferir números no arquivo de origem; registrar com `checkpoint` ao terminar cada unidade de trabalho.
