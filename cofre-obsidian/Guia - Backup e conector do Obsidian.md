---
tipo: guia
status: ativo
data: 2026-09-25
resumo: Passo a passo para resolver de vez o conector do Obsidian (chave da configuração recusada com HTTP 401) e para manter o backup do cofre no Google Drive; inclui os comandos dos scripts de verificação e backup.
fonte: diagnóstico feito em 25/09/2026 com scripts/verificar_obsidian.py e envio verificado do backup ao Drive
---
# Guia: conector do Obsidian e backup do cofre

Pedido do usuário em 25/09/2026: apresentar os caminhos passo a passo para resolver definitivamente o conector do Obsidian e fazer a cópia de segurança do cofre no Drive da conta Google pessoal do usuário. Ver [[00 Estado atual]], [[03 Pendências]] e [[Plano - Cofre como memória do projeto]].

## Parte 1. Conector do Obsidian

### O que foi medido (não é suposição)
- O Obsidian estava **aberto**, com o plugin "Local REST API with MCP" versão 5.1.0. A porta 27123 respondeu e o endpoint `/mcp` respondeu 200 ao teste de MCP com a chave da variável de ambiente `OBSIDIAN_API_KEY_PESSOAL`.
- A chave gravada na configuração do Claude (`~/.claude.json`, servidor `obsidian`) **é diferente** da chave da variável de ambiente e o servidor a **recusa com HTTP 401**. Essa é a causa do erro de conexão. (Se o Obsidian estivesse fechado na abertura da conversa, o erro seria "conexão recusada": o que apareceu no início desta sessão.)

### Passo a passo definitivo
1. **Deixe o Obsidian aberto** com o cofre `Cerebro Pessoal` antes de abrir a conversa do Claude. Opcional: configurar o Obsidian para iniciar com o Windows.
2. **Confirme o plugin.** Obsidian > Configurações > Plugins da comunidade > "Local REST API with MCP" ativado. Nas opções do plugin: "Enable Non-encrypted (HTTP) Server" ligado (porta 27123). Copie a **chave da API** mostrada ali.
3. **Diagnostique:** `python scripts/verificar_obsidian.py`. Ele nunca imprime a chave e diz qual passo falta. Hoje ele acusa o passo 4.
4. **Atualize a chave na configuração do Claude** (feito por você, no PowerShell, fora da conversa; é credencial). Comandos da CLI do Claude Code (confirmar a sintaxe com `claude mcp add --help` se a versão mudar):
   ```
   claude mcp remove obsidian --scope user
   claude mcp add --transport http obsidian http://127.0.0.1:27123/mcp --scope user --header "Authorization: Bearer COLE_AQUI_A_CHAVE"
   ```
   Use a chave do passo 2 (a mesma que está na variável de ambiente `OBSIDIAN_API_KEY_PESSOAL`). Se você preferir não deixar a chave no histórico do PowerShell, cole o comando apagando o histórico depois.
5. **Reconecte:** feche e reabra o Claude, ou inicie uma conversa nova (a conexão MCP é feita na abertura da conversa; na CLI, `/mcp` e reconectar `obsidian`).
6. **Confira:** `python scripts/verificar_obsidian.py` deve mostrar "Tudo certo". Na conversa, as ferramentas do Obsidian aparecem na lista de ferramentas.
7. **Se a chave mudar no futuro** (regenerada no plugin): atualize **os dois lugares**, a variável `OBSIDIAN_API_KEY_PESSOAL` e o servidor `obsidian` do Claude (passo 4). O verificador aponta qual dos dois ficou velho.

### Enquanto isso
Os arquivos do cofre são gravados direto no disco (funciona sem o conector). O conector é uma comodidade, não uma dependência.

## Parte 2. Backup do cofre no Google Drive

### Feito em 25/09/2026
- `python scripts/backup_cofre.py criar` gerou `cofre-impressao-3d_20260925-083852.zip`: 54 arquivos, **incluindo as imagens de `Referências`** (que nunca vão ao Git), com `MANIFESTO.json` de sha256 por arquivo. Verificado e com restauração testada.
- O zip foi enviado ao Drive de **conta Google pessoal do usuário** (conta confirmada no navegador e no conector), na pasta **Backup - Cofre Impressao 3D**. Tamanho no Drive: 976 385 bytes, igual ao arquivo local.
- Cópia local: `C:\Users\marce\Backups\cofre-impressao-3d\` (mantém os 10 mais recentes).

### Como repetir
- `python scripts/backup_cofre.py criar` (local) e enviar o zip à pasta do Drive. **Verificar** um backup: `python scripts/backup_cofre.py verificar ARQUIVO.zip`. **Restaurar** em pasta vazia: `python scripts/backup_cofre.py restaurar ARQUIVO.zip --para PASTA`.
- O assistente consegue enviar o zip pelo Chrome já logado (foi o que se fez), sob pedido; não é automático.

### Automação definitiva (decisão do usuário pendente)
Não há "Google Drive para computador" instalado. Para o backup ir sozinho à nuvem:
1. Instale o **Google Drive para computador** (baixe pelo site oficial do Drive) e entre com conta Google pessoal do usuário. A entrada com senha é feita por você.
2. Depois de instalado, aparece uma unidade (por exemplo `G:`) com `Meu Drive`.
3. Rode: `python scripts/backup_cofre.py criar --destino "G:\Meu Drive\Backup - Cofre Impressao 3D"`; o Drive sincroniza sozinho.
4. Agende no Agendador de Tarefas do Windows (semanal). O assistente pode criar a tarefa quando o passo 3 funcionar.

### Observações
- Página do Drive mostrou o aviso "A assinatura do Google One foi cancelada" e 8,81 GB de 15 GB usados. É informação da conta; nada foi alterado. O backup pesa cerca de 1 MB.
- O backup contém imagens com nomes de familiares: é seu Drive pessoal, por decisão do usuário; não compartilhe a pasta.
