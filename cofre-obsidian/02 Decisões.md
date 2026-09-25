---
tipo: decisoes
status: ativo
data: 2026-09-25
resumo: Registro datado das decisões do projeto 3D, com o motivo, quem decidiu e a fonte; acrescentar com scripts/cofre.py decisao.
fonte: mensagens do usuário na sessão do projeto 3D em 24 e 25/09/2026 e notas do cofre
---
# Decisões do projeto

Acrescente com `python scripts/cofre.py decisao "texto" --motivo "..." --quem usuario --fonte "nota"`. Nada aqui é decisão do assistente sem constar quem decidiu.

| Data | Decisão | Motivo | Quem | Fonte |
|---|---|---|---|---|
| 2026-09-24 | Projeto 3D é de uso e cunho pessoal, separado das atividades profissionais | ajudar a filha; evitar mistura com o trabalho | usuario | [[Regra do projeto - Uso pessoal]] |
| 2026-09-24 | OpenSCAD segue como motor padrão; PythonSCAD só como opção | teste mostrou geometria igual sem ganho comprovado | usuario | [[Estudo de OpenSCAD e plano da skill - 24-09-2026]] |
| 2026-09-24 | Criar a skill openscad-parametrico com 12 funcionalidades e piloto de suporte de celular para moto | estudo dos vídeos de OpenSCAD | usuario | [[Skill openscad-parametrico]] |
| 2026-09-24 | Celular do piloto: Galaxy A57 com capa robusta; cinta de 25 mm; guidão de 22 mm como valor de teste | dados informados pelo usuário (guidão ajustado de 45 para 22 mm em teste) | usuario | [[Suporte de celular para moto v2]] |
| 2026-09-24 | Aprovar F0 a F3 do estudo de uso e viabilidade (maturidade, skill, catálogo de componentes, verificação espacial) | o suporte passou no ciclo de fabricação e não prendia o celular | usuario | [[Registro - F0 a F3 - Uso e viabilidade]] |
| 2026-09-24 | Depois de analisar um produto, perguntar se deve apresentá-lo nos programas; só abrir com sim explícito | a validação da peça é do usuário | usuario | [[Regra - Validar antes de apresentar nos programas]] |
| 2026-09-25 | Arquivar rascunhos, desenhos e imagens do usuário no cofre local, com metadados; imagens fora do Git | o rascunho do FAMÍLIA não estava arquivado | usuario | [[00 Índice de referências]] |
| 2026-09-25 | Usar o cofre como memória principal: menos tokens, busca rápida, conversas curtas, proibido alucinar; aprovar o plano e seguir as etapas sem perguntar | conversas longas gastam tokens e favorecem erro | usuario | [[Plano - Cofre como memória do projeto]] |
| 2026-09-25 | Letreiro FAMÍLIA v2: o que diferiu foi posição e proporção; fica na mesa; entram base redonda e coração translúcido; filamentos vermelho e preto | resposta às dúvidas do assistente | usuario | [[Letreiro FAMÍLIA]] |
| 2026-09-25 | Backup do cofre no Drive da conta Google pessoal do usuário (primeira cópia enviada em 25/09/2026); itens de dados do suporte, respostas do FAMÍLIA v2 e validação do v2 seguem como estão | resposta do usuário às pendências de 25/09/2026 | usuario | Guia - Backup e conector do Obsidian |
| 2026-09-25 | Vermelho do coração do letreiro FAMÍLIA v2: translúcido | resposta direta do usuário; efeito de luz atravessando o coração | usuario | - |
| 2026-09-25 | Largura máxima do letreiro FAMÍLIA v2 na mesa: 180 mm | usuário pediu a medida mais proporcional para teste, sem valor próprio; usei o limite físico já verificado da Bambu Lab A1 mini (config/projeto.json#impressora.volume_mm.0 = 180), igual ao que o layout padrão atual do .scad já usa (coracao_x 64 + coracao_largura 116 = 180) | assistente | - |
| 2026-09-25 | Licença da fonte Segoe Script (nomes cursivos do letreiro FAMÍLIA): a FAQ oficial da Microsoft (learn.microsoft.com/en-us/typography/fonts/font-faq) diz que a Microsoft não restringe vender o que se imprime ou fabrica usando as fontes do Windows, e trata gerar arquivo gráfico como equivalente a imprimir; a restrição do EULA é sobre redistribuir/incorporar o ARQUIVO da fonte (documento, site, app), não sobre vender objeto físico cuja forma vem das letras. Aplicando ao projeto: gerar STL com o contorno das letras e vender a peça impressa não redistribui o arquivo da fonte, então parece permitido; NÃO consultei um advogado nem a Microsoft diretamente, e isso é interpretação, não texto literal do EULA sobre objetos 3D | pesquisa web em fontes oficiais (Microsoft Learn) e da comunidade (Microsoft Q&A), sem acesso a advogado; decisão de venda em si continua separada, conforme regra do projeto | assistente | https://learn.microsoft.com/en-us/typography/fonts/font-faq |
| 2026-09-25 | Suporte de celular para moto v2: descontinuado. Era teste, sem mais relevância para o projeto; não tratar mais sobre ele | instrução direta do usuário em 25/09/2026 | usuario | - |
