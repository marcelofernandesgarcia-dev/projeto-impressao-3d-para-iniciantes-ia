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

## Lições de 26/09/2026 (sessão do chaveiro, do acervo e dos 3MF) — validadas pelo usuário
Validadas pelo usuário em 26/09/2026 ("aprovo e valido todas as informações e etapas apresentadas"): valem como regra. Nenhuma guarda dado pessoal.

| # | Gatilho | Regra proposta | Escopo | Evidência | Estado |
|---|---|---|---|---|---|
| P1 | O robozinho ficou "longe do objetivo" por ter sido modelado antes de estudar referências | Antes de modelar a partir de uma imagem, estudar referências e usar imagem gráfica; reduzir a poucas cores antes de extrudar | projeto | [[Chaveiro robozinho - escudo preto e branco]]; [[Estudo de técnicas nas referências - análise, comparativo e plano de evolução - 26-09-2026]] | validada |
| P2 | Duas extrações automáticas de contorno de uma ilustração deixaram manchas e estilhaçaram o branco em 21 peças | Em ilustração fotográfica, marcar à mão os poucos traços legíveis; não confiar em extração automática | projeto | escudo v2, `scripts/silhueta_svg.py` | validada |
| P3 | Salvar um projeto aberto sobrescreveria o 3MF original do autor com as minhas mudanças | Copiar o original de terceiro **antes** de qualquer salvamento e salvar com "Salvar como" numa pasta própria | transversal | 5 modelos CC0; `_modelos_3mf\originais` | validada |
| P4 | Uma captura da camada 13 do fatiador foi lida como o resultado final | Com um só filamento a pré-visualização pinta tudo igual e destaca a camada atual; conferir a arte pelo render colorido e dizer qual camada está na tela | projeto | escudo; captura do usuário | validada |
| P5 | O OpenSCAD abriu o arquivo e não mostrou nada; depois uma notificação do Chrome tomou o foco e bloqueou as teclas | Depois de abrir no OpenSCAD, dar F5 e conferir por captura; fechar notificações que roubam o foco antes de enviar teclas | projeto | sessão de 26/09/2026; skill `acompanhamento-visual` (já acrescentei o F5) | validada |
| P6 | Um site (MakerWorld) oferece filtro oficial de licença e de cor, e eu classificava a cor pelo termo de busca | Usar o filtro do próprio site quando existir, em vez de inferir por busca; registrar como hipótese o que veio de inferência | transversal | acervo web; `licenses=CC0`, `multiColor=false` ou `true` | validada |
| P7 | Os testes da ferramenta de 3MF revelaram um arquivo zip que ficava aberto no Windows | Ler arquivo com `with` e testar com pasta temporária: no Windows um arquivo aberto trava a limpeza | projeto | `scripts/estudar_3mf.py`; 6 testes | validada |
| P8 | Refino da lição 3: usei cliques por coordenada no Bambu Studio, com o monitor confirmado por captura, porque o navegador embutido só responde a clique | Teclado sempre que possível; clique por coordenada só depois de captura do monitor correto e em aplicativo aprovado; parar se o foco estiver no shell | projeto | sessão de 26/09/2026 | validada (refina a lição 3) |

**Reincidências:** nenhuma lição validada se repetiu nesta sessão; o gatilho da lição 3 (clique em monitor errado) não ocorreu.
