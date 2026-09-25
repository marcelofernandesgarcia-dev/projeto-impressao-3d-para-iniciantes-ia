"""Diagnostica o conector do Obsidian (plugin Local REST API com MCP) e diz exatamente qual passo falta.

Causas que este verificador separa, em ordem: Obsidian fechado, plugin ou servidor HTTP desligado, chave de ambiente ausente ou
recusada, servidor MCP ausente da configuração do Claude, e chave da configuração diferente da chave que o servidor aceita
(a causa encontrada em 25/09/2026: a chave gravada no ~/.claude.json foi recusada com HTTP 401).

NUNCA imprime chave nem parte dela; compara com hmac.compare_digest.

Uso:
    python scripts/verificar_obsidian.py
Códigos de saída: 0 tudo certo; 1 há passo a corrigir. Só biblioteca padrão.
"""

import hmac
import json
import os
import socket
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

HOST, PORTA = "127.0.0.1", 27123
NOME_VARIAVEL = "OBSIDIAN_API_KEY_PESSOAL"
CONFIG_CLAUDE = Path.home() / ".claude.json"
CORPO_INICIALIZAR = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
    "protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "verificar_obsidian", "version": "1"}}}).encode()


# ---------------------------------------------------------------------------------------------------------------
# Diagnóstico (função pura: recebe observações, devolve passos)
# ---------------------------------------------------------------------------------------------------------------

def chaves_iguais(a, b):
    """Comparação em tempo constante; duas chaves ausentes NÃO são iguais."""
    if not a or not b:
        return False
    return hmac.compare_digest(a.encode("utf-8"), b.encode("utf-8"))


def diagnosticar(o):
    """Lista de (nivel, mensagem, passo) a partir das observações. `nivel`: 'erro' para o que impede a conexão, 'ok' para tudo certo.

    Chaves esperadas em `o`: obsidian_rodando, porta_aberta, api_responde, chave_ambiente_definida, chave_ambiente_status (HTTP ou None),
    config_encontrada, config_url, config_bearer, chaves_iguais, chave_config_status (HTTP ou None), mcp_status_com_chave_ambiente.
    """
    if not o.get("obsidian_rodando"):
        return [("erro", "O Obsidian não está aberto.", "Abra o Obsidian com o cofre 'Cerebro Pessoal' (a conexão MCP só existe com ele aberto) e rode este verificador de novo.")]
    if not o.get("porta_aberta") or not o.get("api_responde"):
        return [("erro", f"A porta {PORTA} não responde: o plugin ou o servidor HTTP está desligado.",
                 "No Obsidian: Configurações > Plugins da comunidade > 'Local REST API with MCP' ativado; nas opções do plugin, ligue "
                 f"'Enable Non-encrypted (HTTP) Server' na porta {PORTA}.")]
    passos = []
    if not o.get("chave_ambiente_definida"):
        passos.append(("erro", f"A variável de ambiente {NOME_VARIAVEL} não está definida.",
                       f"Copie a chave em Configurações > Local REST API e defina {NOME_VARIAVEL} nas variáveis de ambiente do usuário."))
    elif o.get("chave_ambiente_status") in (401, 403):
        passos.append(("erro", "A chave da variável de ambiente é recusada pelo servidor.",
                       f"A chave mudou no plugin. Copie a chave atual em Configurações > Local REST API e atualize {NOME_VARIAVEL}."))
    if not o.get("config_encontrada"):
        passos.append(("erro", "O servidor 'obsidian' não está na configuração do Claude (~/.claude.json).",
                       "Adicione o servidor MCP (comandos no guia 'Guia - Backup e conector do Obsidian')."))
    else:
        if o.get("config_url") != f"http://{HOST}:{PORTA}/mcp":
            passos.append(("erro", f"URL da configuração diferente de http://{HOST}:{PORTA}/mcp.", "Corrija a URL do servidor MCP."))
        if not o.get("config_bearer"):
            passos.append(("erro", "O cabeçalho Authorization da configuração não começa com 'Bearer '.", "Use 'Authorization: Bearer <chave>'."))
        if o.get("chave_config_status") in (401, 403):
            causa = ("é diferente da chave da variável de ambiente" if o.get("chave_ambiente_status") == 200 and not o.get("chaves_iguais")
                     else "é recusada pelo servidor")
            passos.append(("erro", f"A chave gravada na configuração do MCP {causa} (HTTP {o['chave_config_status']}).",
                           "Atualize a chave na configuração: remova e adicione de novo o servidor 'obsidian' (guia, passo 4). "
                           "Depois reinicie a conversa do Claude para reconectar."))
    if not passos:
        if o.get("chave_config_status") == 200 or o.get("mcp_status_com_chave_ambiente") == 200:
            return [("ok", "Tudo certo: o servidor aceita a chave.", "Se o Claude ainda não mostra as ferramentas do Obsidian, "
                                                                     "inicie uma conversa nova (a conexão MCP é feita na abertura da conversa).")]
        return [("erro", "Não foi possível confirmar a autenticação do servidor MCP.", "Rode de novo com o Obsidian aberto e o plugin ativo.")]
    return passos


# ---------------------------------------------------------------------------------------------------------------
# Coleta (entrada e saída; nunca imprime chaves)
# ---------------------------------------------------------------------------------------------------------------

def _chave_do_ambiente():
    valor = os.environ.get(NOME_VARIAVEL)
    if valor:
        return valor
    try:
        import winreg  # noqa: PLC0415  (só existe no Windows)
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as chave:
            return winreg.QueryValueEx(chave, NOME_VARIAVEL)[0]
    except (ImportError, OSError):
        return None


def _http(caminho, metodo="GET", cabecalho=None, corpo=None, timeout=8):
    pedido = urllib.request.Request(f"http://{HOST}:{PORTA}{caminho}", data=corpo, method=metodo, headers=cabecalho or {})
    try:
        with urllib.request.urlopen(pedido, timeout=timeout) as r:
            return r.status
    except urllib.error.HTTPError as erro:
        return erro.code
    except (urllib.error.URLError, OSError, TimeoutError):
        return None


def _status_mcp(autorizacao):
    return _http("/mcp", "POST", {"Authorization": autorizacao, "Content-Type": "application/json",
                                  "Accept": "application/json, text/event-stream"}, CORPO_INICIALIZAR)


def _obsidian_rodando():
    try:
        saida = subprocess.run(["tasklist", "/FI", "IMAGENAME eq Obsidian.exe", "/NH"], capture_output=True, text=True, timeout=15).stdout
    except (OSError, subprocess.TimeoutExpired):
        return False
    return "Obsidian.exe" in saida


def _porta_aberta():
    try:
        with socket.create_connection((HOST, PORTA), timeout=3):
            return True
    except OSError:
        return False


def coletar(config=CONFIG_CLAUDE):
    o = {"obsidian_rodando": _obsidian_rodando(), "porta_aberta": _porta_aberta()}
    o["api_responde"] = _http("/") == 200 if o["porta_aberta"] else False
    chave = _chave_do_ambiente()
    o["chave_ambiente_definida"] = bool(chave)
    if o["api_responde"] and chave:
        o["chave_ambiente_status"] = _status_mcp("Bearer " + chave)
        o["mcp_status_com_chave_ambiente"] = o["chave_ambiente_status"]
    try:
        servidor = json.loads(Path(config).read_text(encoding="utf-8")).get("mcpServers", {}).get("obsidian")
    except (OSError, json.JSONDecodeError):
        servidor = None
    o["config_encontrada"] = isinstance(servidor, dict)
    if o["config_encontrada"]:
        cabecalho = (servidor.get("headers") or {}).get("Authorization", "")
        o["config_url"] = servidor.get("url")
        o["config_bearer"] = cabecalho.startswith("Bearer ")
        o["chaves_iguais"] = chaves_iguais(cabecalho, "Bearer " + chave if chave else None)
        if o["api_responde"] and cabecalho:
            o["chave_config_status"] = _status_mcp(cabecalho)
    return o


def principal():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    passos = diagnosticar(coletar())
    for nivel, mensagem, passo in passos:
        print(f"[{nivel.upper()}] {mensagem}\n       -> {passo}")
    return 0 if all(n == "ok" for n, _, _ in passos) else 1


if __name__ == "__main__":
    sys.exit(principal())
