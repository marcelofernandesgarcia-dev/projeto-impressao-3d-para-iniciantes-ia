"""Arquivamento de referências do usuário (rascunhos, desenhos, imagens) no cofre Obsidian do projeto 3D.

Regra (25/09/2026): toda ideia, desenho ou imagem enviada é arquivada NA HORA no cofre local, com nota de metadados e sha256.
A imagem colada no chat não vira arquivo: fica em base64 no registro local da sessão (~/.claude/projects/<pasta>/<sessão>.jsonl).
Este módulo lista e extrai imagens desse registro, mas SÓ da sessão cujo id você informar (nunca varre outras conversas), e
arquiva com nota, índice e verificação de integridade. Imagens ficam somente no cofre local (o espelho do repositório as exclui).

Uso:
    python scripts/referencias.py listar --sessao ID [--ultimas 5]
    python scripts/referencias.py capturar --sessao ID --linha N --slug rascunho-x --titulo "..." --origem obra_do_autor --descricao "..."
    python scripts/referencias.py registrar --arquivo foto.png --slug ... --titulo ... --origem imagem_de_ia --descricao "..."
    python scripts/referencias.py verificar
Códigos de saída: 0 ok; 1 problema de integridade; 2 uso inválido. Só biblioteca padrão.
"""

import argparse
import base64
import hashlib
import json
import re
import shutil
import sys
import tempfile
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
COFRE_PADRAO = Path(r"C:\Users\marce\Cerebro Pessoal\Impressão 3D")
PASTA_REGISTROS_PADRAO = Path.home() / ".claude" / "projects" / "C--Users-marce-OneDrive-Documentos-PROJETOS-CLAUDE-PRODU--O"
NOME_INDICE = "00 Índice de referências.md"

ORIGENS = {
    "obra_do_autor": ("obra original do usuário ou da família; uso pessoal", "pode conter nomes de familiares; não versionar no Git"),
    "imagem_de_ia": ("incertos (imagem gerada por IA); só referência, uso pessoal, sem redistribuição",
                     "pode mostrar nomes de familiares; não versionar no Git"),
    "terceiros": ("de terceiros, conforme licença de origem; sem redistribuição sem licença", "não versionar no Git"),
}
EXTENSOES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".heic"}
MIME_EXTENSAO = {"image/png": ".png", "image/jpeg": ".jpg", "image/webp": ".webp", "image/gif": ".gif"}
TAMANHO_MAXIMO = 25 * 1024 * 1024
_SLUG = re.compile(r"^[a-z0-9][a-z0-9-]{1,60}$")


class ErroReferencia(ValueError):
    """Argumento, arquivo ou registro de sessão inválido."""


def sha256_bytes(dados):
    return hashlib.sha256(dados).hexdigest()


def sha256_arquivo(caminho):
    return sha256_bytes(Path(caminho).read_bytes())


def nome_de_arquivo_seguro(texto):
    limpo = re.sub(r'[\\/:*?"<>|]', "", texto).strip().rstrip(".")
    if not limpo:
        raise ErroReferencia("título vazio ou só com caracteres inválidos")
    return limpo


# ---------------------------------------------------------------------------------------------------------------
# Registro de sessão (imagens coladas no chat)
# ---------------------------------------------------------------------------------------------------------------

def caminho_da_sessao(id_sessao, pasta_registros=PASTA_REGISTROS_PADRAO):
    """Caminho do registro da sessão pelo id (só letras, dígitos e hífen). Nunca aceita caminho arbitrário."""
    if not re.fullmatch(r"[0-9a-fA-F-]{8,64}", id_sessao or ""):
        raise ErroReferencia("id de sessão inválido (use o identificador da sessão do projeto 3D)")
    caminho = Path(pasta_registros) / f"{id_sessao}.jsonl"
    if not caminho.is_file():
        raise ErroReferencia(f"registro da sessão não encontrado: {caminho.name}")
    return caminho


def _imagens_do_registro(d):
    """[(origem, bloco)] das imagens de uma linha do registro. Só mensagens do usuário e anexos; nunca resultados de ferramenta."""
    achadas = []
    mensagem = d.get("message") or {}
    if mensagem.get("role") == "user" and isinstance(mensagem.get("content"), list):
        achadas += [("mensagem", b) for b in mensagem["content"] if isinstance(b, dict) and b.get("type") == "image"]
    anexo = d.get("attachment")
    if isinstance(anexo, dict) and isinstance(anexo.get("prompt"), list):
        achadas += [("anexo", b) for b in anexo["prompt"] if isinstance(b, dict) and b.get("type") == "image"]
    return achadas


def _texto_do_registro(d):
    blocos = []
    mensagem = d.get("message") or {}
    if isinstance(mensagem.get("content"), list):
        blocos += mensagem["content"]
    anexo = d.get("attachment")
    if isinstance(anexo, dict) and isinstance(anexo.get("prompt"), list):
        blocos += anexo["prompt"]
    return " ".join(b.get("text", "") for b in blocos if isinstance(b, dict) and b.get("type") == "text").replace("\n", " ").strip()


def _decodificar(bloco):
    fonte = bloco.get("source") or {}
    if fonte.get("type") != "base64" or not fonte.get("data"):
        raise ErroReferencia("imagem sem dados em base64 no registro")
    try:
        return base64.b64decode(fonte["data"], validate=True), fonte.get("media_type", "")
    except (ValueError, base64.binascii.Error) as erro:
        raise ErroReferencia(f"imagem corrompida no registro: {erro}") from erro


def listar_imagens(caminho, id_sessao, ultimas=None):
    """Imagens da sessão: [{linha, indice, origem, mime, bytes, sha256, texto}]. Confere que o registro é da sessão pedida."""
    caminho = Path(caminho)
    imagens, confirmou = [], False
    with open(caminho, encoding="utf-8") as arquivo:
        for numero, linha in enumerate(arquivo):
            try:
                d = json.loads(linha)
            except json.JSONDecodeError:
                continue
            if not confirmou and d.get("sessionId"):
                if d["sessionId"] != id_sessao:
                    raise ErroReferencia("o registro não pertence à sessão informada; nada foi lido")
                confirmou = True
            for k, (origem, bloco) in enumerate(_imagens_do_registro(d), 1):
                try:
                    dados, mime = _decodificar(bloco)
                except ErroReferencia:
                    continue
                imagens.append({"linha": numero, "indice": k, "origem": origem, "mime": mime, "bytes": len(dados),
                                "sha256": sha256_bytes(dados), "texto": _texto_do_registro(d)[:100]})
    return imagens[-ultimas:] if ultimas else imagens


def extrair_imagem(caminho, id_sessao, linha, indice, destino):
    """Grava em `destino` (pasta) a imagem `indice` da linha `linha` e devolve (arquivo, sha256)."""
    with open(caminho, encoding="utf-8") as arquivo:
        for numero, texto in enumerate(arquivo):
            if numero != linha:
                continue
            d = json.loads(texto)
            if d.get("sessionId") not in (None, id_sessao):
                raise ErroReferencia("a linha não pertence à sessão informada")
            imagens = _imagens_do_registro(d)
            if not 1 <= indice <= len(imagens):
                raise ErroReferencia(f"a linha {linha} tem {len(imagens)} imagem(ns); índice {indice} inválido")
            dados, mime = _decodificar(imagens[indice - 1][1])
            extensao = MIME_EXTENSAO.get(mime)
            if extensao is None:
                raise ErroReferencia(f"tipo de imagem não suportado: {mime!r}")
            saida = Path(destino) / f"sessao_l{linha}_i{indice}{extensao}"
            saida.write_bytes(dados)
            return saida, sha256_bytes(dados)
    raise ErroReferencia(f"linha {linha} não existe no registro")


# ---------------------------------------------------------------------------------------------------------------
# Arquivamento no cofre
# ---------------------------------------------------------------------------------------------------------------

def _validar_arquivo(caminho):
    caminho = Path(caminho)
    if not caminho.is_file():
        raise ErroReferencia(f"arquivo não encontrado: {caminho}")
    if caminho.suffix.lower() not in EXTENSOES:
        raise ErroReferencia(f"extensão não aceita {caminho.suffix!r}; use {', '.join(sorted(EXTENSOES))}")
    tamanho = caminho.stat().st_size
    if tamanho == 0:
        raise ErroReferencia(f"arquivo vazio: {caminho.name}")
    if tamanho > TAMANHO_MAXIMO:
        raise ErroReferencia(f"arquivo acima de {TAMANHO_MAXIMO // (1024 * 1024)} MB: {caminho.name}")
    return caminho


def hashes_arquivados(pasta_referencias):
    """{sha256: caminho relativo} das imagens já arquivadas."""
    pasta = Path(pasta_referencias)
    return {sha256_arquivo(p): p.relative_to(pasta).as_posix() for p in pasta.rglob("*")
            if p.is_file() and p.suffix.lower() in EXTENSOES} if pasta.is_dir() else {}


def montar_nota(titulo, origem, recebida, descricao, arquivos_e_hashes, modelos="", pedido="", aprendizado=""):
    direitos, privacidade = ORIGENS[origem]
    arquivos = ", ".join(a for a, _ in arquivos_e_hashes)
    embeds = "\n".join(f"![[{a}]]" for a, _ in arquivos_e_hashes)
    tabela = "\n".join(f"| `{a}` | `{h}` |" for a, h in arquivos_e_hashes)
    data = recebida[:10]
    return f"""---
tipo: referencia
status: arquivada
data: {data}
recebida: {recebida}
resumo: {titulo}; {origem.replace('_', ' ')}.
fonte: mensagem do usuário na sessão do projeto 3D; arquivada por scripts/referencias.py em {datetime.now().strftime('%Y-%m-%d')}
origem: {origem}
direitos: {direitos}
privacidade: {privacidade}
arquivos: [{arquivos}]
---
# {titulo}

{embeds}

**Origem:** {origem.replace('_', ' ')}. **Recebida:** {recebida}. **Direitos:** {direitos}.
{('**Modelos relacionados:** ' + modelos) if modelos else ''}

{pedido}

## Conteúdo observado
{descricao}

## O que esta referência ensina
{aprendizado or 'A preencher pelo assistente e confirmar com o usuário.'}

## Arquivos e integridade
| Arquivo | sha256 |
|---|---|
{tabela}

Fica **somente no cofre local**; o espelho `cofre-obsidian/` do repositório exclui imagens desta pasta. Ver [[00 Índice de referências]].
"""


def atualizar_indice(pasta_referencias, nome_nota, titulo, origem, recebida, modelos):
    indice = Path(pasta_referencias) / NOME_INDICE
    linha = f"| [[{nome_nota}]] | {titulo} | {origem.replace('_', ' ')} | {recebida[:10]} | {modelos or '-'} |"
    if not indice.exists():
        indice.write_text("---\ntipo: indice\nstatus: ativo\ndata: " + datetime.now().strftime("%Y-%m-%d") +
                          "\nresumo: Índice das referências (rascunhos e imagens) arquivadas do projeto 3D.\nfonte: notas desta pasta\n---\n"
                          "# Índice de referências\n\n| Nota | Conteúdo | Origem | Recebida | Modelos |\n|---|---|---|---|---|\n",
                          encoding="utf-8", newline="\n")
    texto = indice.read_text(encoding="utf-8")
    if f"[[{nome_nota}]]" in texto:
        return False
    indice.write_text(texto.rstrip("\n") + "\n" + linha + "\n", encoding="utf-8", newline="\n")
    return True


def registrar(pasta_referencias, arquivos, slug, titulo, origem, descricao, recebida=None, modelos="", pedido="", aprendizado="",
              nome_nota=None):
    """Copia os arquivos para `<pasta>/<AAAA-MM-DD>_<slug>/`, confere o hash, cria a nota e atualiza o índice."""
    if origem not in ORIGENS:
        raise ErroReferencia(f"origem deve ser uma de {', '.join(ORIGENS)}")
    if not _SLUG.match(slug or ""):
        raise ErroReferencia("slug inválido: use minúsculas, dígitos e hífen (2 a 61 caracteres), sem barras")
    if not titulo.strip() or not descricao.strip():
        raise ErroReferencia("título e descrição são obrigatórios (descreva só o que a imagem mostra)")
    arquivos = [_validar_arquivo(a) for a in arquivos]
    if not arquivos:
        raise ErroReferencia("informe ao menos um arquivo")
    recebida = recebida or datetime.now().strftime("%Y-%m-%d %H:%M")
    if not re.match(r"^\d{4}-\d{2}-\d{2}", recebida):
        raise ErroReferencia("recebida deve começar com AAAA-MM-DD")
    pasta = Path(pasta_referencias)
    existentes = hashes_arquivados(pasta)
    hashes = [sha256_arquivo(a) for a in arquivos]
    for a, h in zip(arquivos, hashes):
        if h in existentes:
            raise ErroReferencia(f"{a.name} já está arquivada como {existentes[h]}")
    if len(set(hashes)) != len(hashes):
        raise ErroReferencia("há arquivos idênticos na mesma remessa")
    destino = pasta / f"{recebida[:10]}_{slug}"
    if destino.exists():
        raise ErroReferencia(f"a pasta {destino.name} já existe; escolha outro slug")
    nomes = []
    destino.mkdir(parents=True)
    try:
        for i, (a, h) in enumerate(zip(arquivos, hashes), 1):
            nome = f"{slug}{'' if len(arquivos) == 1 else '-' + str(i)}{a.suffix.lower()}"
            shutil.copy2(a, destino / nome)
            if sha256_arquivo(destino / nome) != h:
                raise ErroReferencia(f"hash diverge depois da cópia: {nome}")
            nomes.append((nome, h))
        nome_nota = nome_de_arquivo_seguro(nome_nota or titulo)
        nota = montar_nota(titulo, origem, recebida, descricao, nomes, modelos, pedido, aprendizado)
        (destino / f"{nome_nota}.md").write_text(nota, encoding="utf-8", newline="\n")
        atualizar_indice(pasta, nome_nota, titulo, origem, recebida, modelos)
    except Exception:
        shutil.rmtree(destino, ignore_errors=True)         # não deixa referência pela metade
        raise
    return destino, nomes


def verificar_integridade(pasta_referencias):
    """Lista de problemas: arquivo ausente, hash diferente do registrado na nota, imagem sem nota."""
    pasta = Path(pasta_referencias)
    problemas, registrados = [], set()
    if not pasta.is_dir():
        return [f"pasta de referências não existe: {pasta}"]
    for nota in sorted(pasta.rglob("*.md")):
        texto = nota.read_text(encoding="utf-8")
        if "tipo: referencia" not in texto.split("\n---")[0]:
            continue
        for m in re.finditer(r"^\| `([^`]+)` \|(?: [^|`]* \|)? `([0-9a-f]{64})` \|", texto, flags=re.MULTILINE):
            alvo = nota.parent / m.group(1)
            registrados.add(alvo.resolve())
            if not alvo.is_file():
                problemas.append(f"{nota.name}: arquivo ausente {m.group(1)}")
            elif sha256_arquivo(alvo) != m.group(2):
                problemas.append(f"{nota.name}: hash diverge em {m.group(1)} (arquivo alterado ou corrompido)")
    for p in pasta.rglob("*"):
        if p.is_file() and p.suffix.lower() in EXTENSOES and p.resolve() not in registrados:
            problemas.append(f"imagem sem nota de metadados: {p.relative_to(pasta).as_posix()}")
    return problemas


def nota_arquivada(nome_nota, raiz_repo=RAIZ):
    """A nota de referência existe no espelho versionado do repositório? (usado pelo ciclo)"""
    pasta = Path(raiz_repo) / "cofre-obsidian" / "Referências"
    return any(p.stem == nome_nota for p in pasta.rglob("*.md")) if pasta.is_dir() else False


# ---------------------------------------------------------------------------------------------------------------
# Linha de comando
# ---------------------------------------------------------------------------------------------------------------

def principal(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--cofre", default=str(COFRE_PADRAO))
    p.add_argument("--registros", default=str(PASTA_REGISTROS_PADRAO))
    sub = p.add_subparsers(dest="comando", required=True)
    for nome in ("listar", "capturar"):
        s = sub.add_parser(nome)
        s.add_argument("--sessao", required=True)
        if nome == "listar":
            s.add_argument("--ultimas", type=int)
    comuns = {}
    for nome in ("capturar", "registrar"):
        s = sub.choices.get(nome) or sub.add_parser(nome)
        s.add_argument("--slug", required=True)
        s.add_argument("--titulo", required=True)
        s.add_argument("--origem", required=True, choices=list(ORIGENS))
        s.add_argument("--descricao", required=True)
        s.add_argument("--modelos", default="")
        s.add_argument("--pedido", default="")
        s.add_argument("--recebida")
        s.add_argument("--aprendizado", default="")
    sub.choices["capturar"].add_argument("--linha", type=int, required=True)
    sub.choices["capturar"].add_argument("--imagem", type=int, default=1)
    sub.choices["registrar"].add_argument("--arquivo", nargs="+", required=True)
    sub.add_parser("verificar")
    args = p.parse_args(argv)
    pasta_ref = Path(args.cofre) / "Referências"
    try:
        if args.comando == "listar":
            caminho = caminho_da_sessao(args.sessao, args.registros)
            for i in listar_imagens(caminho, args.sessao, args.ultimas):
                print(f"linha {i['linha']} imagem {i['indice']} [{i['origem']}] {i['mime']} {i['bytes']} B sha256={i['sha256'][:12]} | {i['texto']}")
        elif args.comando == "capturar":
            caminho = caminho_da_sessao(args.sessao, args.registros)
            with tempfile.TemporaryDirectory() as tmp:
                arquivo, _ = extrair_imagem(caminho, args.sessao, args.linha, args.imagem, tmp)
                destino, nomes = registrar(pasta_ref, [arquivo], args.slug, args.titulo, args.origem, args.descricao, args.recebida,
                                           args.modelos, args.pedido, args.aprendizado)
            print(f"arquivada em {destino.name}: " + ", ".join(n for n, _ in nomes))
        elif args.comando == "registrar":
            destino, nomes = registrar(pasta_ref, [Path(a) for a in args.arquivo], args.slug, args.titulo, args.origem, args.descricao,
                                       args.recebida, args.modelos, args.pedido, args.aprendizado)
            print(f"arquivada em {destino.name}: " + ", ".join(n for n, _ in nomes))
        elif args.comando == "verificar":
            problemas = verificar_integridade(pasta_ref)
            for x in problemas:
                print("PROBLEMA", x)
            print(f"{len(problemas)} problema(s)")
            return 1 if problemas else 0
    except ErroReferencia as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(principal())
