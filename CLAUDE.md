# Projeto impressao-3d-ia

Projeto pessoal de modelagem 3D por código, automação do ciclo de criação e, em etapa final, produtos derivados de desenhos autorais. Não é sistema de governo: o padrão gov.br, a Conta gov.br e o e-PING **não se aplicam**. Continuam valendo LGPD, segurança, acessibilidade (WCAG 2.1 AA em qualquer interface web) e testes.

> **REGRA DO PROJETO: USO E CUNHO PESSOAL.**
> Este aplicativo, seus produtos e subprodutos (modelos, ferramentas de automação, banco de dados, ebook e landing page) são feitos por mim, como atividade pessoal, com o intuito de ajudar minha filha, que está próxima da maioridade. Não são atividade do órgão nem do cargo público.
>
> Na prática:
> - Nenhum dado, sistema, documento, marca, tempo de serviço, conta ou e-mail institucional entra no projeto. Só contas e ferramentas pessoais.
> - Nada no projeto se apresenta como oficial: sem brasão, nome de órgão ou identidade visual de governo.
> - Dados da minha filha só com necessidade clara e o mínimo possível; desenhos originais nunca vão para o repositório (`originais/`).
> - Venda de qualquer produto (por exemplo, o ebook): **decisão à parte**, com conferência das regras aplicáveis antes. Informação normativa não localizada na base de conhecimento atualizada.

## Protocolo de sessão: cofre primeiro (usuário, 25/09/2026)
- **Início:** ler só `00 Estado atual` e `03 Pendências` (`python scripts/cofre.py estado`). Não reconstruir o contexto relendo o histórico do chat nem arquivos inteiros.
- **Programas abertos ao abrir o projeto (usuário, 26/09/2026):** toda vez que o projeto for aberto, abrir **juntos** o OpenSCAD e o Bambu Studio e deixá-los disponíveis para os testes, sem perguntar. Listar as instâncias antes (`Get-Process bambu-studio,openscad`); reaproveitar a que existir e nunca abrir uma segunda. Bambu Studio: uma única janela, nunca `open_application`. Layout e passos: skill `acompanhamento-visual`, seção "Ao abrir o projeto".
- **Consulta:** buscar antes de ler. `python scripts/cofre.py buscar termo1 termo2` devolve trechos com número de linha; abrir a nota inteira só se preciso. Referência técnica (fatos verificados, ciclo, biblioteca, arte em camadas, ebook, FAMÍLIA, skills): nota `Guia técnico do projeto (movido do CLAUDE.md)`.
- **Registro:** ao terminar cada unidade de trabalho, `python scripts/cofre.py checkpoint "o que foi feito"`; decisão do usuário: `decisao`; pendência: `pendencia`. Referência do usuário (imagem, desenho, ideia): arquivar na hora.
- **Fim de fase:** atualizar o Estado atual, rodar `python scripts/cofre.py verificar` (deve dar 0 erros) e `python scripts/sincronizar_cofre.py`, e recomendar conversa nova. Conversa longa custa mais tokens e favorece erro.
- **Backup:** ao fechar uma fase, `python scripts/backup_cofre.py criar` (zip com imagens e manifesto, verificado) e, se possível, enviar ao Drive (guia `Guia - Backup e conector do Obsidian`); conector do Obsidian: `python scripts/verificar_obsidian.py`.
- **Medição:** ao fechar uma fase, `python scripts/medir_sessao.py --sessao ID --registrar` (tokens, maior contexto, compactações, carga fixa; só números, só a sessão informada).
- **Saída longa de comando:** resumir (`tail`, contagem, script); nunca colar inteira no chat.
- **Depois de compactação do contexto:** reler o Estado atual e as Pendências; o resumo automático **não** é fonte para números.

## Proibido alucinar (usuário, 25/09/2026)
- **Hierarquia de fontes:** arquivo verificável do projeto (params, componentes, config, testes, código) > nota do cofre com fonte > fonte externa consultada na sessão. **A memória do modelo não vale como fonte de fato do projeto.**
- Antes de citar arquivo, função, parâmetro, número ou norma, verifique que existe (busca no repositório ou no cofre). Número em resposta: cite a fonte ou marque como estimativa ou hipótese.
- Sem fonte: `Informação não localizada no cofre nem nos arquivos do projeto.` (norma: `Informação normativa não localizada na base de conhecimento atualizada.`).
- Notas com números críticos declaram `fatos:` no frontmatter (`rotulo = valor <- arquivo#chave`); `cofre.py verificar` reprova divergência. Regra completa: nota `Regra - Proibido alucinar`.

## Stack
- Modelagem: **OpenSCAD 2025.09.23 (snapshot, padrão do projeto)**, em `C:\Program Files\OpenSCAD (Nightly)\`. Usar `openscad.com` na linha de comando (o `.exe` é a interface gráfica e não imprime saída). Motor Manifold: `--backend=manifold` (o padrão é CGAL). Instalador baixado do servidor oficial com SHA-256 conferido. A versão estável 2021.01 continua instalada em `C:\Program Files\OpenSCAD\` como reserva.
- Fontes `.scad` em `/modelos`, saídas em `/stl`.
- Vetorização de desenhos: Inkscape (instalação registrada em `docs/`).
- Fatiador: Bambu Studio (manual nesta fase; abre STL/3MF sem impressora conectada).
- Automação: scripts em `/scripts`, testes em `/tests`.
- Impressora de referência: Bambu Lab A1 mini. **Ainda não adquirida.**

## Regras de modelagem
- Todas as dimensões como variáveis parametrizadas no topo do `.scad`, comentadas.
- Peças maiores que 180 mm: dividir em módulos com encaixe.
- Após gerar: renderizar PNG de pré-visualização e exportar STL; relatar dimensões finais (bounding box).
- Regra de negócio (cálculo de preço, checagem de limites) em módulo puro, com teste unitário incluindo um caso de borda e um de erro.

## Acompanhamento visual (diretriz do usuário, 24/09/2026)
- O usuário quer **acompanhar visualmente todas as ações**, com os programas abertos na tela e operados pelo Claude (OpenSCAD, Bambu Studio, Inkscape, Blender, Obsidian).
- Antes de cada etapa de modelagem, abrir o programa correspondente com o arquivo em questão e narrar o que está sendo feito; ao final, mostrar o resultado na tela (captura) e não só no terminal.
- Toda instalação de MCP, skill ou outra solução para viabilizar isso exige **plano prévio aprovado** (finalidade, origem, licença, manutenção, permissões, risco, como remover).
- Nunca sair, trocar credenciais ou agir na conta do Bambu Studio (a conta do usuário aparece logada); só usar o programa para o trabalho da tarefa.

## Governança
- Apresentar plano antes de qualquer ação que crie, altere ou apague arquivos.
- Registrar cada fase concluída e cada modelo no cofre Obsidian `Cerebro Pessoal` (`C:\Users\marce\Cerebro Pessoal`), pasta `Impressão 3D/` e `Impressão 3D/Modelos/`, com link para `[[Impressão 3D com IA - MOC]]`.
- **Não usar o cofre nem os equipamentos institucionais neste projeto.**
- Nada que envolva a filha do usuário (desenhos, licença, produto derivado) é iniciado antes do Bloco 3 do plano (ver `[[Plano de Ação - Impressão 3D]]`). Desenhos de menor de idade ficam locais; nada é enviado a serviço externo sem decisão do responsável.
- Somente designs próprios ou com licença comercial expressa entram em catálogo de venda; nunca reproduzir marcas ou personagens de terceiros.
- Não citar lei, artigo ou norma sem fonte verificada. Na ausência: "Informação normativa não localizada na base de conhecimento atualizada."
- Credenciais (impressora, APIs, chave do Obsidian) apenas em variáveis de ambiente; nunca em arquivo versionado. Chave do Obsidian: `OBSIDIAN_API_KEY_PESSOAL`.
- Commits pequenos, no imperativo. Nunca comitar `.env`, credencial, STL/3MF grandes de terceiros ou desenho original de pessoa.
- **Commit só com a suíte verde:** o código de saída de `python -m unittest discover -s tests` tem de ser 0, sem passar por filtro (`| tail` mascara o código); não despejar saída volumosa de falha (lição validada em 26/09/2026).
- **Automação de janelas só por teclado:** confirmar por título de janela ou captura; nunca clicar por coordenada sem confirmar o monitor; parar se outra janela cobrir o programa (lição validada em 26/09/2026).

## Regra de validação: usar sempre os programas (usuário, 25/09/2026; substitui a de 24/09/2026)
- **A cada criação ou alteração de um modelo, abra ou atualize o modelo no OpenSCAD e importe no Bambu Studio, para o usuário acompanhar. Não pergunte antes** ("Utilize sempre os sistemas, quero acompanhar a criação e alterações").
- Depois da análise (ciclo, requisitos, verificação espacial), resuma: o que passou, o que reprovou, o que está pendente e a maturidade (M0 a M5). A validação da peça é do usuário; a análise do assistente não a substitui e não sobe a maturidade além do provado.
- Registre na nota do modelo no cofre o que foi apresentado.
- Onde está: skill `acompanhamento-visual` (regra de apresentação e passo 0 do ritual) e skill `uso-e-viabilidade-3d` (portão G6b).

## Referências do usuário: arquivar no cofre (usuário, 25/09/2026)
- Todo rascunho, desenho, ideia ou imagem enviado no chat é arquivado **na hora** em `Cerebro Pessoal/Impressão 3D/Referências/<data>_<nome>/`, com nota de metadados (autor, data, origem, direitos, privacidade, modelos relacionados, sha256) e linha no `00 Índice de referências`. A imagem colada no chat não vira arquivo: só existe no registro local da sessão (`~/.claude/projects/.../<sessão>.jsonl`), de onde se recupera; ler apenas o registro da sessão do projeto 3D.
- Três casos: **obra do autor ou da família** = sempre arquivar; **imagem de IA** = arquivar local, sem redistribuir; **imagem de terceiros com direitos** = só link e descrição.
- Privacidade: imagens só no cofre local; o repositório guarda as notas, sem nomes reais (marcadores NOME1 a NOME4). Sincronize o cofre com `python scripts/sincronizar_cofre.py` (exclui imagens de `Referências`; testado).
- Plano completo (memória no cofre, menos tokens, anti-alucinação): nota `Plano - Cofre como memória do projeto` (V0 concluído em 25/09/2026).

## Skills do projeto (`.claude/skills/`; detalhe em cada SKILL.md e no Guia técnico)
- `ideia-para-peca-3d`: entender a ideia ou referência e propor alternativas. `uso-e-viabilidade-3d`: contexto de uso, requisitos, criticidade (C0 a C3), maturidade (M0 a M5), verificação espacial. `openscad-parametrico`: escrever, depurar e verificar `.scad`. `acompanhamento-visual`: ritual de telas e regra de validação.
- Todo modelo tem `params/<modelo>.meta.json`; requisitos em `params/<modelo>.requisitos.json`; componentes reais em `componentes/`. O ciclo (`python scripts/ciclo.py <modelo>`) reprova rótulo de produto sem maturidade e requisito de uso não cumprido.
