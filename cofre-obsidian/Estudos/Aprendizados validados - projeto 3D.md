---
tipo: regra
status: ativo
data: 2026-09-26
resumo: Lições aprendidas na sessão de 24 a 26/09/2026 e validadas pelo usuário em 26/09/2026; cada uma com gatilho, regra, escopo, evidência e estado; as do escopo do projeto foram incorporadas ao CLAUDE.md e as transversais à memória do assistente.
fonte: proposta do assistente ao encerrar a sessão de 26/09/2026 e validação do usuário na mesma data
---
# Aprendizados validados: projeto 3D

Validadas pelo usuário em 26/09/2026 ("Validar as lições propostas"). Só lição validada vira regra. Ligação: [[Regra - Proibido alucinar]], [[Guia - Backup e conector do Obsidian]], [[Trilha de aprendizagem - do parâmetro à peça fatiada]] e [[Métricas de sessão]]. Nenhuma lição guarda dado pessoal de quem a originou.

| # | Gatilho | Regra | Escopo | Evidência | Estado |
|---|---|---|---|---|---|
| 1 | Um comando de cadastro do conector do Obsidian foi entregue com um marcador colável (`COLE_AQUI_A_CHAVE`); o usuário o executou e o servidor ficou com uma chave falsa (erro 401) | Comando que usa credencial deve **ler a variável de ambiente** na hora de executar e nunca trazer marcador que se cole; o assistente não vê nem repete o valor | transversal (memória do assistente) | sessão de 25/09/2026; [[Guia - Backup e conector do Obsidian]] | incorporada na memória |
| 2 | Um commit saiu com dois testes falhando porque o código de saída de `unittest` foi mascarado por um filtro (`| tail`) | O commit só acontece se o **código de saída da suíte for 0**, sem passar por filtro; a saída volumosa de falha não é despejada | projeto | sessão de 25/09/2026 | incorporada no CLAUDE.md |
| 3 | Cliques por coordenada erraram de monitor (janela do Claude, Teams, Chrome) e o Bambu Studio ignorou o mouse | Automação de janelas: **só teclado**, confirmando o resultado por título de janela ou captura; nunca clicar por coordenada sem confirmar em qual monitor a janela está; parar se outra janela cobrir o programa | projeto | sessões de 25 e 26/09/2026; skill `acompanhamento-visual` | incorporada no CLAUDE.md |
| 4 | Uma tentativa de despejar o texto de uma página protegida (notebook do usuário) num receptor local por script do navegador foi bloqueada | Ler página protegida **só por trechos, pelas ferramentas de leitura**; nunca enviar conteúdo de página por script a servidor externo ou local; fechar as abas criadas | transversal (memória do assistente) | sessão de 26/09/2026 | incorporada na memória |

## Reincidências
Nenhuma até agora. Se um gatilho voltar, some 1 e avise o usuário: a lição não está funcionando.
