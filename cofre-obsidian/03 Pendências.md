---
tipo: pendencias
status: ativo
data: 2026-09-25
resumo: Lista viva das pendências do projeto 3D (o que falta, quem responde e o que bloqueia); acrescentar e resolver com scripts/cofre.py pendencia.
fonte: conversas do projeto 3D em 24 e 25/09/2026 e notas do cofre
---
# Pendências

Formato: `- [ ] texto (quem responde; bloqueia; desde data)`. Resolver com `python scripts/cofre.py pendencia --resolver "trecho"`.

## Do usuário
- [x] Posição da câmera, da porta USB e dos botões do Galaxy A57 (medida ou foto) (quem responde: usuário; bloqueia: requisito R5 do suporte; desde 2026-09-24; resolvida em 2026-09-25)
- [x] Largura real do celular com a capa, diâmetro do guidão medido com paquímetro e espessura da cinta (quem responde: usuário; bloqueia: subir o suporte de M2 para M3; desde 2026-09-24; resolvida em 2026-09-25)
- [x] Temperatura máxima esperada de uso do suporte e tempo aceitável para instalar e retirar com luva (quem responde: usuário; bloqueia: requisitos R9 e R10; desde 2026-09-24; resolvida em 2026-09-25)
- [x] Material das peças de calor e sol: PETG com teste de exposição ou outra forma de imprimir ASA (quem responde: usuário; bloqueia: viabilidade do suporte; desde 2026-09-24; resolvida em 2026-09-25)
- [x] Validar o suporte de celular v2 olhando a peça apresentada nos programas (quem responde: usuário; bloqueia: qualquer avanço de maturidade do suporte; desde 2026-09-24; resolvida em 2026-09-25)
- [x] Letreiro FAMÍLIA v2: largura máxima na mesa e se o vermelho é comum ou translúcido (quem responde: usuário; bloqueia: parâmetros de tamanho e o efeito de coração translúcido; desde 2026-09-25; resolvida em 2026-09-25)
- [x] Bambu Studio: responder ao diálogo "Restaurar" do projeto v2 não salvo, aberto no notebook (quem responde: usuário; bloqueia: novo projeto no Bambu; desde 2026-09-25; resolvida em 2026-09-25)
- [x] Definir cópia de segurança do cofre local (por exemplo, no OneDrive) (quem responde: usuário; desde 2026-09-25; resolvida em 2026-09-25)

## Do assistente
- [x] Plano do cofre: V2 a V7 (script, regras de sessão, enxugar o CLAUDE.md do projeto, anti-alucinação, referências completas, métricas) (quem responde: assistente; desde 2026-09-25; resolvida em 2026-09-25)
- [x] Extrair a proporção entre palavra, coração e nomes do rascunho FAMÍLIA arquivado (quem responde: assistente; bloqueia: FAMÍLIA v2; desde 2026-09-25; resolvida em 2026-09-25)

- [x] Plano do cofre: V3 a V7 (regras de sessão, enxugar o CLAUDE.md do projeto, anti-alucinação, referências completas, métricas) (quem responde: assistente; desde 2026-09-25; resolvida em 2026-09-25)

## Técnicas e de licença
- [ ] Licença da fonte Segoe Script antes de qualquer venda (variantes cursivas) (quem responde: usuário; desde 2026-09-24)
- [ ] Folga de encaixe, tombamento mínimo e camada de cor mínima seguem provisórios até haver peça impressa (bloqueia: validar valores; desde 2026-09-24)
- [x] Conector do Obsidian sem conexão (ECONNREFUSED); os arquivos são gravados direto no cofre (desde 2026-09-25; resolvida em 2026-09-25)
- [ ] Conector do Obsidian e backup automático do cofre, só resolvíveis em sessão local (o plugin 'Local REST API with MCP' escuta em 127.0.0.1:27123 no PC do usuário; sessão remota/cloud não alcança essa porta — confirmado rodando scripts/verificar_obsidian.py numa sessão remota em 2026-09-25): (1) atualizar a chave do servidor 'obsidian' em `~/.claude.json` com a chave de `OBSIDIAN_API_KEY_PESSOAL` (guia 'Guia - Backup e conector do Obsidian', passo 4) e reabrir a conversa; (2) rodar `python scripts/verificar_obsidian.py` para confirmar; (3) instalar o Google Drive para computador e confirmar a unidade, para o backup ir sozinho à nuvem (o cofre é gravado direto no disco enquanto isso, sem depender do conector) (quem responde: usuario; bloqueia: ferramentas do Obsidian na conversa e backup automático sem intervenção; desde 2026-09-25)
- [ ] Medir o disco de LED (diâmetro, espessura, cabo) e a luminária de 7 cores (cabeça, haste) e substituir as hipóteses em componentes/luz_*.json (quem responde: usuario; bloqueia: R1 e R2 do letreiro FAMÍLIA v2 valem só para as medidas em hipótese; maturidade acima de M2; desde 2026-09-25)
- [x] Validar o letreiro FAMÍLIA v2 (disco e haste) nos programas: perguntar antes de abrir (quem responde: usuario; bloqueia: apresentação nos programas (regra de validação); desde 2026-09-25; resolvida em 2026-09-25)
- [x] Placas do Bambu Studio por cor (3 por produto): o 3MF gerado por scripts/placas_3mf.py abre só com a geometria e sem a divisão em placas; montar as placas na interface (uma placa por cor) ou descobrir o que falta para o Bambu aceitar o 3MF como projeto (quem responde: assistente; bloqueia: organização das peças por cor nas placas do Bambu Studio; desde 2026-09-25; resolvida em 2026-09-25)
- [ ] Escolher na interface do Bambu Studio o perfil de filamento translúcido dos projetos A3 e B3 (o arquivo só traz a cor #E02020 e o tipo PLA) (quem responde: usuario; bloqueia: perfil de temperatura correto do filamento translúcido; desde 2026-09-25)
- [x] Plano de melhoria das técnicas de criação e design (o letreiro v2 ficou abaixo do esperado): comparar o resultado com o rascunho e as imagens de referência, listar o que faltou (forma do coração, proporção, acabamento, montagem) e transformar em regras das skills (quem responde: assistente; bloqueia: próximas criações de peças com qualidade de design aceita; desde 2026-09-26; resolvida em 2026-09-26)
- [ ] A3 e B3 sem fatiar (A1 e A2 fatiados: 1h22 e 1h01); B1 e B2 também sem fatiar; perfil de filamento translúcido a escolher (quem responde: usuario; bloqueia: estimativa de tempo e peso da impressão completa; desde 2026-09-26)
- [x] Decidir a próxima versão do letreiro FAMÍLIA aplicando os critérios de design: preencher o checklist de fidelidade olhando a prancha stl/pranchas/familia_v2_x_referencia.png e escolher entre as alternativas propostas (quem responde: usuario; bloqueia: letreiro FAMÍLIA v3 e maturidade M3 do v2; desde 2026-09-26; resolvida em 2026-09-26)
- [x] Guia Mestre, Fase 2: escultor e épsilon, folgas por tipo de encaixe na config e na lib/padroes.scad, furo_gota, vistas.py, comparar_malhas.py e regra da face voltada para a mesa; confirmar antes de iniciar (quem responde: usuario; bloqueia: incorporação técnica do Guia Mestre; desde 2026-09-26; resolvida em 2026-09-26)
- [x] Guia Mestre, Fases 3 (briefing de peça), 4 (fatiamento avançado em A1, A2, A3) e 5 (repertório e backlog), em sequência após a Fase 2 (quem responde: usuario; bloqueia: restante da incorporação do Guia Mestre; desde 2026-09-26; resolvida em 2026-09-26)
- [ ] Responder: posso consultar Pinterest, Printables e MakerWorld pelo navegador do aplicativo (com aviso prévio, sem baixar arquivos)? E informar as URLs dos sites de origem do Guia Mestre (opcional) (quem responde: usuario; bloqueia: Fase 5 e registro completo da fonte; desde 2026-09-26)
- [x] Guia Mestre, Fases 4 (fatiamento avançado em A1, A2 e A3 no Bambu Studio) e 5 (repertório de estilos e backlog), em sequência; confirmar antes de iniciar cada uma (quem responde: usuario; bloqueia: restante da incorporação do Guia Mestre; desde 2026-09-26; resolvida em 2026-09-26)
- [ ] AGENDADA PARA MAIS TARDE (sem data; retomar quando o usuário pedir): Guia Mestre, Fase 4 (fatiamento avançado em A1, A2 e A3 no Bambu Studio) e Fase 5 (repertório de estilos e backlog); antes da Fase 4, deixar o monitor da direita livre de Teams e Chrome (quem responde: usuario; bloqueia: restante da incorporação do Guia Mestre; desde 2026-09-26)
- [x] Notebook Fronteiras, Fase 2 (relatório de falha física, lições do funil PET e PETG, pesquisa de medida com fonte, convenção STL e 3MF, regra de publicação, distinção parede modelada e perímetros); confirmar antes de iniciar (quem responde: usuario; bloqueia: incorporação técnica do notebook; desde 2026-09-26; resolvida em 2026-09-26)
- [x] Notebook Fronteiras, Fases 3 (percepção no checklist de fidelidade e prancha --invertida) e 4 (trilha de aprendizagem), em sequência; fatiamento junto à Fase 4 do Guia Mestre (agendada) (quem responde: usuario; bloqueia: restante da incorporação do notebook; desde 2026-09-26; resolvida em 2026-09-26)
- [x] Responder: a A1 mini tem AMS lite (versão Combo) ou é só a máquina de uma cor? Muda a classe dos itens de cor e de 3MF multicolorido (quem responde: usuario; bloqueia: classificação dos itens de cor do notebook; desde 2026-09-26; resolvida em 2026-09-26)
- [x] Ebook: 198 das 335 lições estão sem capítulo; ampliar os padrões de ebook/capitulos.json (letreiros FAMÍLIA, alternativas, uso e viabilidade, estudos) e revisar as lições (nenhuma tem revisão humana) (quem responde: assistente; bloqueia: ebook completo e revisado; desde 2026-09-26; resolvida em 2026-09-26)
- [x] Ebook: revisão humana das 321 lições (nenhuma revisada) e preenchimento de trechos de código e figuras (quem responde: usuario; bloqueia: publicação do ebook; desde 2026-09-26; resolvida em 2026-09-26)
- [x] Ebook: revisão HUMANA das 280 lições (a revisão assistida por IA de 26/09/2026 não marca nenhuma como revisada); decidir se o ebook publicado mantém a regra de uso pessoal; preencher trechos de código e figuras (quem responde: usuario; bloqueia: publicação do ebook; desde 2026-09-26; resolvida em 2026-09-26)
- [ ] Ebook: revisão HUMANA das 286 lições (a revisão assistida por IA de 26/09/2026 não marca nenhuma como revisada); decidir se o ebook publicado mantém a regra de uso pessoal; preencher trechos de código e figuras (quem responde: usuario; bloqueia: publicação do ebook; desde 2026-09-26)

## Encerradas por decisão de 2026-09-26 (produtos em arquivo)
Decisão do usuário: nenhum produto iniciado prossegue (ver [[02 Decisões]]). As pendências abaixo, listadas acima como abertas, ficam **sem efeito** e não bloqueiam nada. Nada foi apagado.
- Medir o disco de LED e a luminária de 7 cores (letreiro FAMÍLIA v2).
- Escolher o perfil de filamento translúcido de A3 e B3.
- Fatiar A3, B1, B2 e B3 e estimar tempo e peso.
- Folga de encaixe, tombamento mínimo e camada de cor mínima seguem provisórios; sem peça impressa, não há como validá-los.
- Licença da fonte Segoe Script: só relevante se houver venda; sem produto, não há venda.
- [x] Base de referencias e estudos de referencia para chaveiros e pecas em duas cores: definir fontes, tema e ficha de estudo; consultar Pinterest, Printables e MakerWorld pelo navegador do aplicativo so com autorizacao (sem baixar arquivos) (quem responde: usuario; bloqueia: aprimoramento das tecnicas de cor, relevo e arte de linha; desde 2026-09-26; resolvida em 2026-09-26)
- [ ] Conferir modelo a modelo a classificacao de cor (uma cor x multicolor) das 220 imagens do acervo web, hoje feita so pelo termo de busca; validar o mapa de tecnicas antes de levar qualquer regra as skills (quem responde: usuario; bloqueia: regras de cor nas skills; desde 2026-09-26)
- [ ] Printables ficou fora do acervo: o site exibe verificacao anti-robo (Cloudflare) que nao sera contornada; decidir se o usuario quer enviar capturas ou links de la (quem responde: usuario; desde 2026-09-26)
- [ ] Validar o plano de evolucao E1 a E8 e as licoes candidatas para o ebook do estudo de tecnicas; autorizar a criacao das 21 fichas (E1) e da ferramenta de cores discretas (E2) (quem responde: usuario; bloqueia: E1 a E8 do plano; regras nas skills; desde 2026-09-26)
- [x] Confirmar a lista dos 5 modelos CC0 (e a impressora de referencia para fatiar: A1 mini) para abrir no Bambu Studio e estudar os 3MF por completo (quem responde: usuario; bloqueia: estudo dos 5 modelos e fichas E1; desde 2026-09-26; resolvida em 2026-09-26)
- [x] E1b (parte 1, 26/09/2026): modelo CC0 com pausa de camada achado, estudado e fatiado ([[Ficha 3MF 07 - Anjo com pausa de camada]]); o Steelers usa cor pintada nas faces ([[Ficha 3MF 06 - Chaveiro Steelers (cor pintada nas faces)]]).
- [ ] E1b (parte 2): refazer a classificacao de cor do acervo web (132 imagens do MakerWorld) com o filtro `multiColor` do site; hoje a cor vem do termo de busca (hipotese).
