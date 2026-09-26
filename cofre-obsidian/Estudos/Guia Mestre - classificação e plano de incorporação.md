---
tipo: plano
status: ativo
data: 2026-09-26
resumo: Classificação item a item do Guia Mestre do usuário contra o sistema (classes A a F), decisões aprovadas em 26/09/2026 e plano em cinco fases; as Fases 1 (registro), 2 (técnicas de código) e 3 (briefing de peça) estão concluídas, as demais aguardam confirmação ao fim de cada fase.
fonte: análise de 26/09/2026 do texto integral e dos arquivos do projeto; decisões do usuário na conversa de 26/09/2026
---
# Guia Mestre: classificação e plano de incorporação

Texto de origem: [[Fonte - Guia Mestre de impressão 3D (pesquisa do usuário, texto integral)]] (escrito pelo usuário, informação confiável, natureza "informado"). Relacionadas: [[Técnicas de design - aprendidas no letreiro FAMÍLIA]], [[Melhoria de design - lições do letreiro FAMÍLIA v2]], [[Licenciamento e venda de modelos 3D]], [[Regra - Proibido alucinar]], [[02 Decisões]] e [[03 Pendências]]. A página de apresentação da análise foi publicada como Artifact privado na conversa de 26/09/2026.

## Classes
**A** já temos · **B** incorporar e testar · **C** estudo e registro · **D** exige decisão · **E** não se aplica agora · **F** diverge do que temos.

## Classificação (resumo)
| Item do texto | Classe | Onde entra ou por que fica de fora |
|---|---|---|
| Parede mínima 1,2 mm; regra dos 45°; malha estanque | A | já são regras do ciclo (`config/projeto.json`, `lib/padroes.scad`, `scripts/ciclo.py`) |
| Furo em gota | A | usado no suporte v2 (descontinuado); vira `lib/furo_gota` na Fase 2 |
| Tabela de folgas por tipo de encaixe | F | **adotada como referência do projeto** (decisão 3); entra na config e na `lib/padroes.scad` na Fase 2; calibração confirma na impressora |
| Épsilon `eps = 0.01` | F | **adotado como convenção** (decisão 3), com teste de confirmação (0,01 mm contra 1 mm) na Fase 2 |
| Chanfro de 45° em arestas voltadas para a mesa | B | pergunta de orientação nos critérios de design (Fase 2) |
| Cinco elementos do pedido de peça | B | briefing de peça (Fase 3) |
| Abordagem do escultor | B | convenção da skill `openscad-parametrico` (Fase 2) |
| Render em 4 vistas; comparação de malhas por IoU | B | `scripts/vistas.py` e `scripts/comparar_malhas.py` (Fase 2) |
| Recursos do fatiador (por objeto, camada variável, ironing, costura, modificadores) | B | testes no Bambu Studio e nota `fatiamento-avancado` (Fase 4) |
| Repertório visual (Pinterest, Printables, MakerWorld) | B | nota de repertório com ficha de licença (Fase 5); consulta só com autorização |
| Skills e servidores MCP de terceiros | D | **não instalar** (decisão 4): governança de dependências; aproveitar as ideias |
| Geradores de malha por IA e litofania a partir de foto | D | **proibido com fotos e desenhos da família** (decisão 5) |
| Catálogo de peças | C | **backlog sem modelar** (decisão 6), Fase 5 |
| Treliças, otimização topológica | C | estudo |
| Resina, AMS, câmera com IA, Obico, modo LAN | E | fora do hardware atual; rever quando houver impressora |

## Decisões aprovadas em 26/09/2026
1. Classificação validada. 2. Fases 1 a 5 em sequência, com confirmação do usuário ao fim de cada uma. 3. Adotar a tabela de folgas e o épsilon. 4. Não instalar ferramentas de terceiros agora. 5. Proibir fotos e desenhos da família em geradores de IA. 6. Catálogo como backlog, sem modelar. As duas últimas perguntas da página (navegar em Pinterest, Printables e MakerWorld; informar as URLs dos sites de origem) **ainda estão sem resposta**.

## Fases
| Fase | Conteúdo | Situação |
|---|---|---|
| 1 | Registro: fonte integral, esta classificação, tabela de folgas em `ajustes-e-tolerancias.md`, memória do assistente | **concluída em 26/09/2026** |
| 2 | Técnicas de código: escultor e épsilon, folgas por tipo de encaixe na config, `furo_gota`, `vistas.py`, `comparar_malhas.py`, regra da face voltada para a mesa | **concluída em 26/09/2026** (detalhes abaixo) |
| 3 | Briefing de peça | **concluída em 26/09/2026** (detalhes abaixo) |
| 4 | Fatiamento avançado nos projetos A1, A2 e A3 | **agendada para mais tarde** (sem data, a pedido do usuário em 26/09/2026) |
| 5 | Repertório de estilos e backlog | **agendada para mais tarde** (sem data) |

## Como serão usadas as informações
Ver a tabela "Como cada incorporação será usada" na página de apresentação; em resumo: regras e valores entram como **informado** e sobem para **confirmado** com peça impressa e medida; ferramentas novas só com plano e verificação de licença, manutenção e segurança; dado pessoal da família nunca vai a serviço externo.

## Fase 2 concluída (26/09/2026)
- **Folgas por tipo de encaixe:** `config/projeto.json` (`regras.folgas_encaixe_mm`: press 0,15, close 0,25, slide 0,30, loose 0,40 mm, diametrais) e `lib/padroes.scad` (`folga_do_tipo("close")`, tipo desconhecido interrompe). `folga_furo_mm` e `folga_encaixe_mm` passaram de 0,3 para 0,25 (tipo close). Validação da tabela em `scripts/regras.py` (4 tipos, positivos, crescentes). Os testes que tinham 0,3 fixo passaram a ler a config.
- **Diametral:** o texto diz "radial / diametral"; adotei diametral porque o próprio exemplo do texto soma 0,25 ao diâmetro do furo. A confirmar com a placa de calibração.
- **`lib/furos.scad`:** `furo_gota(d, h, extra)` com testes de medidas, área teórica, orientação e erros.
- **Épsilon:** teste nos motores Manifold e CGAL com sobreposição de 0, 0,01 e 1 mm: mesmo furo limpo nos três casos. Convenção mantida (`extra`, padrão 1 mm); registrada em `idiomas-testados.md`. A "abordagem do escultor" já estava descrita na skill e foi nomeada.
- **`scripts/vistas.py`:** quatro vistas (iso, frente, direita, topo) com câmera fixa e página HTML opcional. Ao rodar na alternativa A do coração, a vista frontal ortográfica mostrou de imediato como os elementos se sobrepõem.
- **`scripts/comparar_malhas.py`:** IoU pelo motor da verificação espacial, com `--alinhar` e `--minimo`.
- **Critérios de design:** nona pergunta, "face voltada para a mesa" (chanfro de 45°, não raio). Achado: a frente bombeada das alternativas do coração ficaria virada para a mesa se impressa com a frente para baixo.

## Fase 3 concluída (26/09/2026)
- **Briefing de peça:** `.claude/skills/ideia-para-peca-3d/modelos-de-documento/briefing.md`, uma página com os cinco elementos do Guia Mestre (papel, contexto, dimensões, saída, restrições) e as restrições do projeto já preenchidas (impressora, bico, cama de 180 mm, parede de 1,2 mm, 45°, folgas por tipo de encaixe, `furo_gota`, extra de 1 mm, chanfro nas faces da mesa, uma cor por impressão).
- **Uso:** preenchido no início de cada peça nova, antes da etapa "entender". O usuário diz o que sabe; o assistente completa o padrão e lista as suposições (modo rápido) e no máximo quatro dúvidas. A etapa 1 da skill agora manda começar pelo briefing.
- **Proteção contra desatualização:** `tests/test_briefing.py` confere que os números do briefing são iguais aos da config e da lib, que os arquivos citados existem e que não há nome de familiar.
