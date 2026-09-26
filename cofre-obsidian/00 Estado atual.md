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

- 2026-09-26 13:51: Chaveiro robozinho em duas etapas (preto/branco): 3 partes, ciclo aprovado, fatiado no Bambu (placa 1 preto 2,57 g; placa 2 branco 1,73 g); OpenSCAD com F5; janela travada do Lenovo Vantage cobre o viewport
- 2026-09-26 13:27: Chaveiro do robozinho (teste): referencia arquivada, camadas SVG, modelo em relevo 50 mm, ciclo aprovado em M2, aberto no OpenSCAD e Bambu Studio; falta validacao do usuario, variante e prancha
- 2026-09-26 02:47: Licoes validadas pelo usuario: 2 transversais na memoria do assistente, 2 do projeto no CLAUDE.md; nota Aprendizados validados criada
- 2026-09-26 02:42: Encerramento da sessao de 24 a 26/09/2026: notebook Fronteiras (fases 1 a 4), ebook (reimportado, 15 capitulos, revisao assistida de 286 licoes), apresentacao do projeto; 638 testes; metricas registradas; backup feito; proximo passo: conversa nova
- 2026-09-26 02:33: Revisao assistida das licoes do ebook: folga 0,3 corrigida em 7 fontes, mascara de caminho pessoal no importador, notas operacionais e duplicatas fora do ebook, banco recriado (280 licoes, 15 capitulos); revisao humana continua com o usuario
- 2026-09-26 02:26: Curadoria dos capitulos do ebook: 15 capitulos (5 novos), 321 licoes todas com capitulo, nenhum capitulo vazio; texto integral do guia do usuario excluido do banco; banco recriado do zero; teste de curadoria
- 2026-09-26 02:21: Banco do ebook reimportado (ebook/importar.py): 10 capitulos, 335 licoes (198 sem capitulo), 21 medicoes, 17 erros e correcoes, 4 referencias; testes do ebook passam; curadoria de capitulos pendente
- 2026-09-26 02:08: Confirmado pelo usuario: A1 mini so de uma cor, sem AMS lite; itens de cor e 3MF multicolorido do notebook na classe E; pendencia resolvida
- 2026-09-26 02:05: Notebook Fronteiras Fases 2 a 4 concluidas: relatorio de falha fisica, licoes (funil PETG, 3MF externo, parede x perimetros), regra de publicacao M5, convencao STL/3MF, prancha --invertida e checklist de percepcao, trilha de aprendizagem; fatiamento segue com Fase 4 do Guia Mestre
- 2026-09-26 01:58: Notebook Fronteiras Fase 1 concluida: nota da fonte (29 fontes, resumo por tema, limites da leitura) e classificacao/plano no cofre, decisoes e pendencias registradas, memoria atualizada

## Próximo passo
1. **Abrir conversa nova** (a sessão de 24 a 26/09/2026 teve 43 h, 6 compactações e contexto de 965 mil tokens; ver [[Métricas de sessão]]) e retomar por esta nota e por [[03 Pendências]]; medir a nova conversa com `python scripts/medir_sessao.py --sessao ID --registrar`.
2. **Com o usuário:** revisão humana das 286 lições do ebook ([[Revisão das lições do ebook - 26-09-2026]]); medir o disco de LED e a luminária ([[Letreiro FAMÍLIA v2 (disco e haste)]]); escolher o perfil de filamento translúcido em A3 e B3; instalar o Google Drive para o backup automático e reabrir o conector do Obsidian ([[Guia - Backup e conector do Obsidian]]).
3. **Agendadas sem data:** Guia Mestre, Fase 4 (fatiamento avançado em A1, A2 e A3, com o monitor da direita livre de Teams e Chrome) e Fase 5 (repertório e backlog) ([[Guia Mestre - classificação e plano de incorporação]]); notebook Fronteiras concluído ([[Notebook Fronteiras - classificação e plano de incorporação]]).
4. ~~Suporte de celular v2~~ descontinuado em 2026-09-25; não tratar mais sobre esse suporte.

## Onde está cada coisa
- Código e testes: `scripts/`, `lib/`, `modelos/`, `params/`, `componentes/`, `tests/`. Skills: `.claude/skills/`.
- Busca no cofre: `python scripts/cofre.py buscar termo`. Índice das notas: [[01 Índice]].
- Referências arquivadas: `Referências/` (cofre local). Espelho versionado: `cofre-obsidian/` (sem imagens; `scripts/sincronizar_cofre.py`).

## Como ler o cofre (para a IA)
Ler esta nota e [[03 Pendências]]; depois **buscar** por termo em vez de abrir notas inteiras; conferir números no arquivo de origem; registrar com `checkpoint` ao terminar cada unidade de trabalho.

## Decisão de 2026-09-26: produtos em arquivo
Nenhum produto iniciado prossegue (suporte de celular v2, letreiro FAMÍLIA v2 e alternativas). O material fica como arquivo e fonte de lições, sem apagar nada ([[02 Decisões]]). No "Próximo passo" acima, ficam sem efeito os itens que dependem de produto: medir LED e luminária, escolher filamento translúcido e fatiar A3, B1, B2 e B3 (ver [[03 Pendências]]). O rumo seguinte é definido pelo usuário.
