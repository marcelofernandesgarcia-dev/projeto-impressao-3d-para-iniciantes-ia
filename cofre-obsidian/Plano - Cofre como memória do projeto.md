---
tipo: plano
status: aprovado em 25/09/2026; V0 a V7 concluídos; pendências de decisão do usuário (backup do cofre, conector do Obsidian)
data: 2026-09-25
resumo: Plano para usar o cofre Obsidian como memória principal do projeto 3D (menos tokens, busca rápida, contexto curto por conversa, sem alucinação), incluindo o arquivamento de referências.
fonte: pedidos do usuário de 25/09/2026; medições do registro local da sessão (mesma data)
---
# Plano: o cofre como memória do projeto 3D

Origem: o usuário apontou que o rascunho do letreiro FAMÍLIA não estava arquivado e pediu que o Obsidian seja usado ao máximo para **diminuir gasto de tokens, dar agilidade às buscas e preservar espaço de contexto em cada conversa**, sabendo que conversas longas levam a IA a alucinar. **Regra: proibido alucinar.** Segue a [[Regra do projeto - Uso pessoal]]. Substitui e amplia o plano de referências (R0 a R5) do mesmo dia. Texto produzido com apoio de IA, aguardando revisão humana.

## 1. Linha de base medida (25/09/2026, sessão do projeto 3D)
| Medida | Valor |
|---|---|
| Respostas do assistente na sessão | 2 986 |
| Tokens lidos do cache (contexto reprocessado a cada resposta) | 1 278 621 132 |
| Tokens gerados | 4 368 306 |
| Maior contexto numa chamada | 965 511 |
| Compactações automáticas | 4 |
| Duração / tamanho do registro | cerca de 23 h / 62,9 MB |
| Carga fixa de arranque (CLAUDE.md do usuário 13 147 B, do projeto 15 798 B, índice da memória 8 062 B) | 37 007 B |
| Cofre do projeto 3D | 37 notas, 173 KB, 0 com campo `resumo`, sem nota "Estado atual" |

**Leitura:** o custo e o risco vêm do contexto que só cresce: a mesma história é relida a cada resposta, e as compactações substituem fatos por resumos. O remédio é mover a memória para o cofre e manter cada conversa curta.

## 2. Princípios
1. **O cofre é a fonte de verdade; a conversa é descartável.** Nada importante existe só no chat.
2. **Ler pouco, buscar antes de ler.** Consultar índice e busca (trechos), abrir a nota inteira só se preciso.
3. **Fato com procedência.** Número, decisão e requisito têm fonte (arquivo, medição, decisão datada) e natureza (medido, informado, estimado, hipótese).
4. **Ausência é resposta válida.** Sem fonte: "Informação não localizada no cofre nem nos arquivos do projeto." Nunca preencher com memória do modelo.
5. **Salvar ao terminar cada unidade de trabalho**, não só no fim da sessão.

## 3. Arquitetura do cofre (proposta)
```
Impressão 3D/
  00 Estado atual.md        (curta, ~60 linhas: fase, últimas decisões, pendências, próximo passo, links)
  01 Índice.md              (tabela: nota | resumo de 1 linha | tipo | status | data)
  02 Decisões.md            (registro datado: decisão, motivo, quem decidiu)
  03 Pendências.md          (o que falta, quem responde, bloqueia o quê)
  Referências/<data>_<nome>/  (arquivo original + nota de metadados + sha256)  [só no cofre local]
  Modelos/ Registros/ Estudos/ Regras/ Skills/   (notas atômicas, uma ideia por nota)
```
Toda nota nova começa com **frontmatter obrigatório**: `tipo`, `status`, `data`, `resumo` (uma linha), `fonte`. Notas com números críticos ganham `fatos:` (ver 5.3).

## 4. Fases
| Fase | Entrega | Critério de aceitação |
|---|---|---|
| **V0 (hoje)** Recuperar referências | Arquivar no cofre local as 5 imagens recuperadas (rascunhos FAMÍLIA e PAPAI, 3 imagens do Gemini) com nota de metadados e sha256 | hashes conferem; nenhuma imagem com nomes vai ao Git |
| **V1** Estado atual, Índice, Decisões, Pendências | Criar as 4 notas a partir do que já existe; `resumo` nas 37 notas | Estado atual cabe em ~60 linhas e permite retomar sem ler o histórico |
| **V2** `scripts/cofre.py` | `buscar <termo>` (devolve trechos com caminho:linha), `estado`, `checkpoint`, `decisao`, `verificar` (links quebrados, frontmatter faltando, nota sem resumo) | testes: busca acha e não acha, link quebrado detectado, nota sem resumo reprovada |
| **V3** Regras de sessão | Em `CLAUDE.md`: início lê só Estado atual e Pendências; consulta por busca; checkpoint a cada unidade de trabalho; fecha fase com nota de passagem e recomenda conversa nova | regra escrita, testada por revisão |
| **V4** Enxugar a carga fixa | Mover detalhe de modelos e histórico do `CLAUDE.md` para o cofre, deixando regras e ponteiros | `CLAUDE.md` do projeto menor; nada perdido (o Git guarda o antigo) |
| **V5** Anti-alucinação | Protocolo da seção 5, `fatos:` verificados por script, auditoria por amostragem | script reprova divergência entre nota e fonte |
| **V6** Referências (R1 a R5 do plano anterior) | Descrever elemento a elemento e proporções do rascunho; `scripts/referencias.py`; captura imediata de imagem nova; `meta.json` com `origem_da_ideia` e `referencias`; tabela no banco do ebook | ciclo reprova modelo de rascunho do autor sem referência arquivada |
| **V7** Métricas | Repetir a medição da seção 1 por sessão | comparação com a linha de base |

## 5. Protocolo anti-alucinação
1. **Hierarquia de fontes:** arquivo verificável do projeto (params, catálogo, testes, código) > nota do cofre com `fonte` > fonte externa consultada na sessão > **memória do modelo (proibida para fato do projeto)**.
2. **Antes de citar** arquivo, função, parâmetro, número ou norma: verificar que existe (busca no repositório ou no cofre). Já vale por "nada de código fantasma" e "zero alucinação normativa".
3. **`fatos:` no frontmatter:** cada fato crítico aponta a fonte, por exemplo `celular.largura = 82.8 <- componentes/galaxy_a57_capa_robusta.json`. O `cofre.py verificar` confere o valor e reprova divergência.
4. **Toda afirmação numérica** na resposta cita a fonte ou é marcada como estimativa ou hipótese.
5. **Depois de compactação**, reler Estado atual e Pendências e conferir no arquivo qualquer número antes de usá-lo; o resumo automático não é fonte.
6. **Auditoria por amostragem** no fim de cada fase: pegar N afirmações do último relatório e conferir com a fonte; registrar o resultado.

## 6. Política de conversa
- Uma conversa por **fase ou unidade de trabalho**. Ao concluir, gravar a nota de passagem (Estado atual atualizado) e **recomendar iniciar conversa nova**.
- Saída de comando longa nunca entra inteira no chat: resumir com script, `tail` ou contagem.
- Imagens e anexos do chat são arquivados no cofre na hora (o chat não os guarda como arquivo).

## 7. Metas propostas (a medir; sem promessa)
Carga fixa de arranque abaixo da atual (37 007 B); pico de contexto por conversa muito abaixo de 965 511 tokens; menos compactações por conversa; toda nota com `resumo`; toda referência do usuário arquivada; zero divergência entre nota e fonte na verificação automática.

## 8. Riscos e limites
- O cofre local não tem cópia se o disco falhar (decisão de backup pendente).
- O conector do Obsidian está sem conexão (ECONNREFUSED); os arquivos são gravados direto no cofre, o que funciona sem ele.
- Nenhum arquivo do registro da sessão de **outros projetos** será lido ou extraído.
- Nenhum percentual de economia é prometido: só medições antes e depois.
- Imagens de IA (Gemini) têm direitos incertos: ficam só no cofre local, sem redistribuição.

## 8b. Execução
- **V0 concluído em 25/09/2026:** 5 imagens (rascunhos PAPAI e FAMÍLIA, 3 referências do Gemini) arquivadas em `Referências/` com hash conferido depois da cópia, 3 notas de metadados e o [[00 Índice de referências]]. Espelho do repositório exclui imagens (`scripts/sincronizar_cofre.py`, com testes); `.gitignore` cobre as extensões. Regras contraditórias ("não guardar") corrigidas no `CLAUDE.md`, na skill `ideia-para-peca-3d` e em `docs/letreiro-familia.md`.
- **V1 a V7 concluídos em 25/09/2026** (usuário: "prossiga com as próximas etapas sem perguntar"):
  - V1: `00 Estado atual`, `01 Índice` (gerado), `02 Decisões`, `03 Pendências`; campo `resumo` e metadados em todas as notas (0 erros de verificação).
  - V2: `scripts/cofre.py` (estado, buscar, indice, verificar, metadados, checkpoint, decisao, pendencia), com testes.
  - V3: protocolo de sessão no `CLAUDE.md`. V4: `CLAUDE.md` do projeto de 17.302 B para 9.256 B, 11 seções técnicas movidas sem perda para o [[Guia técnico do projeto (movido do CLAUDE.md)]] (conferido linha a linha) e teto de 12.000 B guardado por teste.
  - V5: [[Regra - Proibido alucinar]]; `fatos:` verificados por script em 5 notas (22 fatos).
  - V6: `scripts/referencias.py` (listar, capturar, registrar, verificar), `origem_da_ideia` e `referencias` no `meta.json` (o ciclo reprova ideia de rascunho do autor sem referência arquivada), tabela `referencia` no banco do ebook, etapa 0 na skill `ideia-para-peca-3d`.
  - V7: `scripts/medir_sessao.py`; medições em [[Métricas de sessão]].
- **Medido (25/09/2026):** carga fixa de arranque de 37.007 B para 30.465 B (CLAUDE.md do projeto de 15.798 B na linha de base, 17.302 B antes do V4, 9.256 B depois). O maior contexto da sessão (965.511 tokens) e as 4 compactações **não mudam numa sessão já longa**: o ganho de contexto vem de abrir conversa nova por fase, retomando pelo Estado atual.
- **Aprovação do usuário (25/09/2026):** plano aprovado; início pelo V0. As demais decisões (enxugar CLAUDE.md, política de conversas, backup do cofre, conector do Obsidian) seguem a confirmar antes de V4, V3 e V7.

## 9. Decisões pendentes do usuário
Aprovar o plano e a ordem; aprovar enxugar o `CLAUDE.md` do projeto (reversível pelo Git); aprovar a política de conversas por fase; incluir as imagens do Gemini no cofre local; definir cópia de segurança do cofre; decidir se tenta reconectar o conector do Obsidian.

Ver [[Impressão 3D com IA - MOC]] e [[Regra - Validar antes de apresentar nos programas]].
