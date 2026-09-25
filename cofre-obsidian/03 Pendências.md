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
- [ ] Extrair a proporção entre palavra, coração e nomes do rascunho FAMÍLIA arquivado (quem responde: assistente; bloqueia: FAMÍLIA v2; desde 2026-09-25)

- [x] Plano do cofre: V3 a V7 (regras de sessão, enxugar o CLAUDE.md do projeto, anti-alucinação, referências completas, métricas) (quem responde: assistente; desde 2026-09-25; resolvida em 2026-09-25)

## Técnicas e de licença
- [x] Licença da fonte Segoe Script antes de qualquer venda (variantes cursivas) (quem responde: usuário; desde 2026-09-24; resolvida em 2026-09-25)
- [ ] Folga de encaixe, tombamento mínimo e camada de cor mínima seguem provisórios até haver peça impressa (bloqueia: validar valores; desde 2026-09-24)
- [x] Conector do Obsidian sem conexão (ECONNREFUSED); os arquivos são gravados direto no cofre (desde 2026-09-25; resolvida em 2026-09-25)
- [ ] Conector do Obsidian: atualizar a chave na configuração do MCP (guia, passo 4) e reabrir a conversa; rodar python scripts/verificar_obsidian.py (quem responde: usuario; bloqueia: ferramentas do Obsidian na conversa (não é dependência: o cofre é gravado direto); desde 2026-09-25)
- [ ] Backup automático do cofre: instalar Google Drive para computador e confirmar a unidade; depois o assistente cria a tarefa agendada (quem responde: usuario; bloqueia: backup sem intervenção; desde 2026-09-25)
- [ ] Rodar scripts/verificar_obsidian.py numa sessão local com o Obsidian aberto no cofre 'Cerebro Pessoal': em sessão remota/cloud o script falha com 'Obsidian não está aberto', pois a conexão MCP com o Obsidian só existe na máquina local do usuário (quem responde: usuario; bloqueia: confirmar que o conector do Obsidian está funcionando; desde 2026-09-25)
- [ ] Acesso ao Obsidian não pode ser resolvido em sessão remota/cloud do Claude Code: o plugin 'Local REST API with MCP' só escuta em 127.0.0.1:27123 no PC do usuário e a chave do servidor 'obsidian' fica em ~/.claude.json local, sem rota de rede desde o container remoto; correção exige sessão local, seguindo 'Guia - Backup e conector do Obsidian' (passos 1 a 6: Obsidian aberto, plugin ativo, verificar_obsidian.py local, claude mcp remove/add com a chave de OBSIDIAN_API_KEY_PESSOAL, reconectar, conferir) (quem responde: usuario; bloqueia: ferramentas do Obsidian em qualquer sessão remota/cloud; desde 2026-09-25)
