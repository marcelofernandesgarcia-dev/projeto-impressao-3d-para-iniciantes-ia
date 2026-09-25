"""Gestão do cofre Obsidian do projeto 3D: o cofre é a memória; a conversa é descartável.

Comandos (a busca devolve trechos, não arquivos inteiros, para gastar poucos tokens):
    python scripts/cofre.py estado                       mostra `00 Estado atual`
    python scripts/cofre.py buscar termo1 termo2         notas que contêm todos os termos, com trechos e linhas
    python scripts/cofre.py indice                       regenera `01 Índice` a partir do campo `resumo` de cada nota
    python scripts/cofre.py verificar                    metadados obrigatórios, links quebrados, `fatos:` contra os arquivos
    python scripts/cofre.py metadados [--aplicar]        propõe (ou grava) tipo, status, data e resumo que faltam
    python scripts/cofre.py checkpoint "o que foi feito" registra no `00 Estado atual` (guarda as 10 últimas)
    python scripts/cofre.py decisao "decisão" --motivo "..." --quem usuario
    python scripts/cofre.py pendencia "texto" [--quem X] [--bloqueia Y]   |   pendencia --resolver "trecho"

Metadados obrigatórios de toda nota: tipo, status, data, resumo (uma linha). Notas com números críticos podem declarar
`fatos:` (lista) no formato `rotulo = valor <- caminho/do/arquivo.json#chave.subchave`; `verificar` confere o valor no arquivo
do repositório e reprova divergência (proteção contra número inventado ou desatualizado).
Códigos de saída: 0 ok; 1 problemas encontrados; 2 uso inválido. Só biblioteca padrão.
"""

import argparse
import json
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
COFRE_PADRAO = Path(r"C:\Users\marce\Cerebro Pessoal\Impressão 3D")

CAMPOS_OBRIGATORIOS = ("tipo", "status", "data", "resumo")
TIPOS = ("modelo", "biblioteca", "estudo", "registro", "regra", "skill", "plano", "referencia", "indice", "estado",
         "decisoes", "pendencias", "guia")
RESUMO_MAXIMO = 300
NOME_ESTADO = "00 Estado atual.md"
NOME_INDICE = "01 Índice.md"
NOME_DECISOES = "02 Decisões.md"
NOME_PENDENCIAS = "03 Pendências.md"
NOTAS_FIXAS = (NOME_ESTADO, NOME_INDICE, NOME_DECISOES, NOME_PENDENCIAS)
MAXIMO_ATIVIDADES = 10


class ErroCofre(ValueError):
    """Cofre, nota ou argumento inválido."""


# ---------------------------------------------------------------------------------------------------------------
# Texto e metadados (funções puras)
# ---------------------------------------------------------------------------------------------------------------

def normalizar(texto):
    """Minúsculas e sem acento, para buscar sem se importar com acentuação."""
    sem = unicodedata.normalize("NFD", texto)
    return "".join(c for c in sem if unicodedata.category(c) != "Mn").lower()


def dividir_frontmatter(texto):
    """(linhas do frontmatter sem os '---', corpo). Sem frontmatter válido devolve ([], texto)."""
    linhas = texto.split("\n")
    if not linhas or linhas[0].strip() != "---":
        return [], texto
    for i in range(1, len(linhas)):
        if linhas[i].strip() == "---":
            return linhas[1:i], "\n".join(linhas[i + 1:])
    return [], texto


def ler_frontmatter(texto):
    """Dicionário chave -> str ou lista (para `chave:` seguida de itens `- x`). Tolera linhas fora do padrão."""
    linhas, _ = dividir_frontmatter(texto)
    dados, chave_lista = {}, None
    for linha in linhas:
        if chave_lista and re.match(r"^\s+-\s+", linha):
            dados[chave_lista].append(re.sub(r"^\s+-\s+", "", linha).strip())
            continue
        m = re.match(r"^([A-Za-zÀ-ÿ_][\wÀ-ÿ_-]*)\s*:\s*(.*)$", linha)
        if not m:
            chave_lista = None
            continue
        chave, valor = m.group(1), m.group(2).strip()
        if valor == "":
            dados[chave] = []
            chave_lista = chave
        else:
            dados[chave] = valor
            chave_lista = None
    return dados


def definir_campo(texto, chave, valor):
    """Grava `chave: valor` no frontmatter (substitui a linha simples ou insere no fim). Cria o frontmatter se faltar."""
    valor = str(valor).replace("\n", " ").strip()
    linhas, corpo = dividir_frontmatter(texto)
    if not linhas and not texto.startswith("---"):
        return f"---\n{chave}: {valor}\n---\n{texto}"
    padrao = re.compile(rf"^{re.escape(chave)}\s*:")
    for i, linha in enumerate(linhas):
        if padrao.match(linha):
            linhas[i] = f"{chave}: {valor}"
            break
    else:
        linhas.append(f"{chave}: {valor}")
    return "---\n" + "\n".join(linhas) + "\n---\n" + corpo.lstrip("\n") if not corpo.startswith("\n") else "---\n" + "\n".join(linhas) + "\n---" + corpo


def titulo_da_nota(corpo, padrao):
    for linha in corpo.split("\n"):
        if linha.startswith("# "):
            return linha[2:].strip()
    return padrao


_NAVEGACAO = re.compile(r"^(Índice:|Voltar ao|Ver \[\[|Detalhes e tabelas:|Segue a \[\[|Origem:)", re.IGNORECASE)


def sugerir_resumo(corpo, limite=200):
    """Primeira frase de conteúdo da nota (só o que a nota já diz; nada é inventado). '' se não achar."""
    em_codigo = False
    for linha in corpo.split("\n")[0:80]:
        cru = linha.strip()
        if cru.startswith("```"):
            em_codigo = not em_codigo
            continue
        if em_codigo or not cru or cru.startswith(("#", "|", ">", "!", "---")) or _NAVEGACAO.match(cru):
            continue
        cru = re.sub(r"^[-*]\s+(\[.\]\s+)?", "", cru)
        cru = re.sub(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]*))?\]\]", lambda m: m.group(2) or m.group(1), cru)
        cru = re.sub(r"[*`_]{1,3}", "", cru).strip()
        if len(cru) < 12:
            continue
        if len(cru) > limite:
            corte = cru[:limite].rsplit(" ", 1)[0].rstrip(",;:.")
            cru = corte + "..."
        return cru
    return ""


def tipo_inferido(relativo):
    """Tipo provável da nota pelo lugar e pelo nome (o usuário pode trocar depois)."""
    partes = Path(relativo).parts
    nome = Path(relativo).stem
    if relativo in NOTAS_FIXAS:
        return {NOME_ESTADO: "estado", NOME_INDICE: "indice", NOME_DECISOES: "decisoes", NOME_PENDENCIAS: "pendencias"}[relativo]
    if partes[0] == "Modelos":
        return "modelo"
    if partes[0] == "Biblioteca":
        return "biblioteca"
    if partes[0] == "Estudos":
        return "estudo"
    if partes[0] == "Referências":
        return "indice" if nome.startswith("00 ") else "referencia"
    for prefixo, tipo in (("Registro", "registro"), ("Regra", "regra"), ("Skill", "skill"), ("Plano", "plano")):
        if nome.startswith(prefixo):
            return tipo
    return "indice" if "MOC" in nome else "guia"


_LINK = re.compile(r"(!?)\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")


def extrair_links(corpo):
    """[(alvo, e_embed)] dos wikilinks, ignorando blocos e trechos de código."""
    limpo = re.sub(r"```.*?```", "", corpo, flags=re.DOTALL)
    limpo = re.sub(r"`[^`\n]*`", "", limpo)
    return [(m.group(2).strip(), m.group(1) == "!") for m in _LINK.finditer(limpo)]


def resolver_link(alvo, notas_por_nome, arquivos_por_nome, arquivos_por_caminho):
    """Lista de caminhos relativos que casam com o link (vazia = quebrado; mais de uma = ambíguo)."""
    chave = normalizar(alvo)
    if "/" in alvo:
        achados = []
        for c in (chave, chave + ".md"):
            for caminho_norm, original in arquivos_por_caminho.items():
                if caminho_norm == c or caminho_norm.endswith("/" + c):     # o Obsidian aceita o final do caminho
                    achados.append(original)
        return sorted(set(achados))
    if chave in notas_por_nome:
        return notas_por_nome[chave]
    if chave in arquivos_por_nome:
        return arquivos_por_nome[chave]
    return []


# ---------------------------------------------------------------------------------------------------------------
# Leitura do cofre
# ---------------------------------------------------------------------------------------------------------------

def _validar_cofre(cofre):
    cofre = Path(cofre)
    if not cofre.is_dir():
        raise ErroCofre(f"cofre não encontrado: {cofre}")
    return cofre


def listar_notas(cofre):
    cofre = _validar_cofre(cofre)
    return sorted(p for p in cofre.rglob("*.md") if p.is_file())


def ler_nota(cofre, caminho):
    texto = Path(caminho).read_text(encoding="utf-8")
    relativo = Path(caminho).relative_to(cofre).as_posix()
    fm = ler_frontmatter(texto)
    _, corpo = dividir_frontmatter(texto)
    return {"caminho": relativo, "texto": texto, "corpo": corpo, "fm": fm,
            "titulo": titulo_da_nota(corpo, Path(caminho).stem)}


# ---------------------------------------------------------------------------------------------------------------
# Busca
# ---------------------------------------------------------------------------------------------------------------

def buscar(cofre, termos, maximo=8, linhas_por_nota=3, largura=170):
    """Notas que contêm TODOS os termos (sem acento, sem diferenciar maiúsculas). Devolve trechos, não notas inteiras."""
    termos = [normalizar(t) for t in termos if t.strip()]
    if not termos:
        raise ErroCofre("informe ao menos um termo de busca")
    achados = []
    for arquivo in listar_notas(cofre):
        nota = ler_nota(cofre, arquivo)
        todo = normalizar(nota["texto"] + " " + nota["caminho"])
        if not all(t in todo for t in termos):
            continue
        titulo, resumo = normalizar(nota["titulo"] + " " + nota["caminho"]), normalizar(nota["fm"].get("resumo", "") if isinstance(nota["fm"].get("resumo", ""), str) else "")
        pontos = sum(5 for t in termos if t in titulo) + sum(3 for t in termos if t in resumo)
        candidatas = []
        for i, linha in enumerate(nota["texto"].split("\n"), 1):
            n = normalizar(linha)
            acertos = sum(1 for t in termos if t in n)
            if acertos:
                candidatas.append((acertos, -i, i, linha.strip()))
        candidatas.sort(reverse=True)
        pontos += sum(c[0] for c in candidatas[:linhas_por_nota])
        trechos = [(c[2], c[3][:largura] + ("..." if len(c[3]) > largura else "")) for c in sorted(candidatas[:linhas_por_nota], key=lambda c: c[2])]
        achados.append({"caminho": nota["caminho"], "pontos": pontos, "trechos": trechos})
    achados.sort(key=lambda a: (-a["pontos"], a["caminho"]))
    return achados[:maximo]


# ---------------------------------------------------------------------------------------------------------------
# Metadados e verificação
# ---------------------------------------------------------------------------------------------------------------

def propor_metadados(cofre):
    """{caminho: {campo: valor}} do que falta em cada nota, sem alterar nada."""
    cofre = _validar_cofre(cofre)
    propostas = {}
    for arquivo in listar_notas(cofre):
        nota = ler_nota(cofre, arquivo)
        faltam = {}
        fm = nota["fm"]
        if not fm.get("tipo"):
            faltam["tipo"] = tipo_inferido(nota["caminho"])
        if not fm.get("status"):
            faltam["status"] = "ativo"
        if not fm.get("data"):
            faltam["data"] = fm.get("criado") or datetime.fromtimestamp(arquivo.stat().st_mtime).strftime("%Y-%m-%d")
        if not fm.get("resumo"):
            resumo = sugerir_resumo(nota["corpo"])
            faltam["resumo"] = resumo or nota["titulo"]
        if faltam:
            propostas[nota["caminho"]] = faltam
    return propostas


def aplicar_metadados(cofre, propostas):
    cofre = _validar_cofre(cofre)
    for relativo, campos in propostas.items():
        arquivo = cofre / relativo
        texto = arquivo.read_text(encoding="utf-8")
        for chave in ("tipo", "status", "data", "resumo"):
            if chave in campos:
                texto = definir_campo(texto, chave, campos[chave])
        arquivo.write_text(texto, encoding="utf-8", newline="\n")
    return len(propostas)


def raiz_de_links(cofre):
    """Raiz do cofre do Obsidian onde os links se resolvem: a pasta acima, se ela se chamar 'Cerebro Pessoal'."""
    cofre = Path(cofre)
    return cofre.parent if cofre.parent.name == "Cerebro Pessoal" else cofre


def verificar(cofre, raiz_repo=None, raiz_links=None):
    """Lista de (nivel, caminho, mensagem); nivel 'erro' ou 'aviso'. Só as notas de `cofre` são verificadas; os links
    podem apontar para qualquer arquivo de `raiz_links` (por padrão, o cofre do Obsidian que contém a pasta)."""
    cofre = _validar_cofre(cofre)
    raiz_links = Path(raiz_links) if raiz_links else raiz_de_links(cofre)
    arquivos = listar_notas(cofre)
    notas = [ler_nota(cofre, a) for a in arquivos]
    notas_por_nome, arquivos_por_nome, arquivos_por_caminho = {}, {}, {}
    for p in raiz_links.rglob("*"):
        if p.is_file():
            rel = p.relative_to(raiz_links).as_posix()
            arquivos_por_caminho[normalizar(rel)] = rel
            arquivos_por_nome.setdefault(normalizar(p.name), []).append(rel)
            if p.suffix.lower() == ".md":
                notas_por_nome.setdefault(normalizar(p.stem), []).append(rel)
    problemas, entrada = [], {n["caminho"]: 0 for n in notas}
    prefixo = cofre.relative_to(raiz_links).as_posix() + "/" if cofre != raiz_links else ""
    for nome, caminhos in notas_por_nome.items():
        if len(caminhos) > 1 and any(c.startswith(prefixo) for c in caminhos):
            problemas.append(("aviso", caminhos[0], f"nome de nota repetido (links ficam ambíguos): {', '.join(caminhos)}"))
    for n in notas:
        for campo in CAMPOS_OBRIGATORIOS:
            if not n["fm"].get(campo):
                problemas.append(("erro", n["caminho"], f"metadado obrigatório ausente: {campo}"))
        tipo = n["fm"].get("tipo")
        if tipo and tipo not in TIPOS:
            problemas.append(("erro", n["caminho"], f"tipo inválido '{tipo}'; use {', '.join(TIPOS)}"))
        resumo = n["fm"].get("resumo")
        if isinstance(resumo, str) and len(resumo) > RESUMO_MAXIMO:
            problemas.append(("erro", n["caminho"], f"resumo com {len(resumo)} caracteres (máximo {RESUMO_MAXIMO})"))
        for alvo, embed in extrair_links(n["corpo"]):
            achados = resolver_link(alvo, notas_por_nome, arquivos_por_nome, arquivos_por_caminho)
            if not achados:
                problemas.append(("erro", n["caminho"], f"link quebrado: [[{alvo}]]"))
            else:
                for a in achados:
                    a_local = a[len(prefixo):] if a.startswith(prefixo) else a
                    if a_local in entrada and a_local != n["caminho"]:
                        entrada[a_local] += 1
                if len(achados) > 1 and not embed:
                    problemas.append(("aviso", n["caminho"], f"link ambíguo: [[{alvo}]] -> {', '.join(achados)}"))
    for caminho, qtd in sorted(entrada.items()):
        if qtd == 0 and caminho not in NOTAS_FIXAS:
            problemas.append(("aviso", caminho, "nota órfã: nenhuma outra nota aponta para ela"))
    if raiz_repo is not None:
        for n in notas:
            for msg in verificar_fatos(n["fm"].get("fatos", []), raiz_repo):
                problemas.append(("erro", n["caminho"], msg))
    return problemas


# ---------------------------------------------------------------------------------------------------------------
# Fatos verificáveis (proteção contra número inventado ou desatualizado)
# ---------------------------------------------------------------------------------------------------------------

_FATO = re.compile(r"^(?P<rotulo>[^=]+?)\s*=\s*(?P<valor>.+?)\s*<-\s*(?P<arquivo>[^#]+?)\s*#(?P<caminho>\S+)\s*$")


def _navegar(dados, caminho):
    atual = dados
    for parte in caminho.split("."):
        if isinstance(atual, dict) and parte in atual:
            atual = atual[parte]
        elif isinstance(atual, list) and parte.isdigit() and int(parte) < len(atual):
            atual = atual[int(parte)]
        else:
            raise KeyError(parte)
    return atual


def _iguais(declarado, real):
    if isinstance(real, bool):
        return declarado.strip().lower() in (("true", "verdadeiro") if real else ("false", "falso"))
    if isinstance(real, (int, float)):
        try:
            return abs(float(declarado.replace(",", ".")) - float(real)) < 1e-9
        except ValueError:
            return False
    return declarado.strip() == str(real)


def verificar_fatos(fatos, raiz_repo):
    """Mensagens de divergência para uma lista de fatos `rotulo = valor <- arquivo#chave.subchave`."""
    if isinstance(fatos, str):
        fatos = [fatos]
    mensagens = []
    for fato in fatos:
        m = _FATO.match(fato)
        if not m:
            mensagens.append(f"fato mal formado (use 'rotulo = valor <- arquivo#chave'): {fato}")
            continue
        alvo = (Path(raiz_repo) / m["arquivo"].strip()).resolve()
        try:
            alvo.relative_to(Path(raiz_repo).resolve())
        except ValueError:
            mensagens.append(f"fato aponta para fora do repositório: {m['arquivo']}")
            continue
        if not alvo.is_file():
            mensagens.append(f"fato '{m['rotulo'].strip()}': arquivo não existe: {m['arquivo']}")
            continue
        try:
            real = _navegar(json.loads(alvo.read_text(encoding="utf-8")), m["caminho"])
        except (json.JSONDecodeError, OSError) as erro:
            mensagens.append(f"fato '{m['rotulo'].strip()}': {m['arquivo']} ilegível ({erro})")
            continue
        except KeyError as erro:
            mensagens.append(f"fato '{m['rotulo'].strip()}': chave inexistente {erro} em {m['arquivo']}#{m['caminho']}")
            continue
        if not _iguais(m["valor"], real):
            mensagens.append(f"fato '{m['rotulo'].strip()}' diverge: nota diz {m['valor'].strip()}, arquivo diz {real} "
                             f"({m['arquivo']}#{m['caminho']})")
    return mensagens


# ---------------------------------------------------------------------------------------------------------------
# Índice, estado, decisões e pendências
# ---------------------------------------------------------------------------------------------------------------

def montar_indice(cofre, raiz_links=None):
    """Tabela das notas. Nome de nota repetido em outra pasta do cofre do Obsidian vira link com caminho, sem ambiguidade."""
    cofre = _validar_cofre(cofre)
    raiz_links = Path(raiz_links) if raiz_links else raiz_de_links(cofre)
    repetidos = {}
    for p in raiz_links.rglob("*.md"):
        repetidos[normalizar(p.stem)] = repetidos.get(normalizar(p.stem), 0) + 1
    linhas = []
    for arquivo in listar_notas(cofre):
        n = ler_nota(cofre, arquivo)
        if n["caminho"] == NOME_INDICE:
            continue
        resumo = n["fm"].get("resumo") or "(sem resumo)"
        resumo = resumo.replace("|", "/") if isinstance(resumo, str) else "(sem resumo)"
        status = n["fm"].get("status", "")
        alvo = Path(arquivo).stem
        if repetidos.get(normalizar(alvo), 0) > 1:
            alvo = f"{Path(arquivo).relative_to(raiz_links).with_suffix('').as_posix()}|{Path(arquivo).stem}"
        linhas.append((n["fm"].get("tipo", "?"), alvo, status if isinstance(status, str) else "", resumo))
    linhas.sort(key=lambda x: (x[0], normalizar(x[1].split("|")[-1])))
    corpo = "\n".join(f"| [[{nome}]] | {tipo} | {status} | {resumo} |" for tipo, nome, status, resumo in linhas)
    hoje = datetime.now().strftime("%Y-%m-%d")
    return (f"---\ntipo: indice\nstatus: gerado\ndata: {hoje}\nresumo: Índice gerado das notas do projeto 3D, com tipo, status e resumo de uma linha; "
            "use a busca (scripts/cofre.py buscar) antes de abrir notas inteiras.\n---\n# Índice das notas\n\n"
            "Gerado por `python scripts/cofre.py indice` a partir do campo `resumo` de cada nota. **Não edite à mão.**\n\n"
            "| Nota | Tipo | Status | Resumo |\n|---|---|---|---|\n" + corpo + "\n")


def gravar_indice(cofre):
    cofre = _validar_cofre(cofre)
    texto = montar_indice(cofre)
    (cofre / NOME_INDICE).write_text(texto, encoding="utf-8", newline="\n")
    return texto.count("\n| [[")


def _secao(linhas, titulo):
    """(inicio, fim) das linhas do corpo da seção `## titulo`; (None, None) se não existir."""
    for i, l in enumerate(linhas):
        if l.strip() == f"## {titulo}":
            fim = next((j for j in range(i + 1, len(linhas)) if linhas[j].startswith("## ")), len(linhas))
            return i + 1, fim
    return None, None


def registrar_checkpoint(cofre, texto, agora=None):
    """Acrescenta a atividade no topo de `## Últimas atividades` do Estado atual e guarda só as 10 últimas."""
    cofre = _validar_cofre(cofre)
    texto = texto.replace("\n", " ").strip()
    if not texto:
        raise ErroCofre("descreva o que foi feito")
    arquivo = cofre / NOME_ESTADO
    if not arquivo.exists():
        raise ErroCofre(f"{NOME_ESTADO} não existe; crie-a antes")
    agora = agora or datetime.now()
    linhas = arquivo.read_text(encoding="utf-8").split("\n")
    ini, fim = _secao(linhas, "Últimas atividades")
    entrada = f"- {agora.strftime('%Y-%m-%d %H:%M')}: {texto}"
    if ini is None:
        linhas += ["", "## Últimas atividades", entrada]
    else:
        itens = [l for l in linhas[ini:fim] if l.startswith("- ")]
        novos = [entrada] + itens
        linhas[ini:fim] = [""] + novos[:MAXIMO_ATIVIDADES] + [""]
    arquivo.write_text("\n".join(linhas), encoding="utf-8", newline="\n")
    return entrada


def registrar_decisao(cofre, decisao, motivo, quem="usuario", fonte="", agora=None):
    cofre = _validar_cofre(cofre)
    if not decisao.strip() or not motivo.strip():
        raise ErroCofre("decisão e motivo são obrigatórios")
    arquivo = cofre / NOME_DECISOES
    if not arquivo.exists():
        raise ErroCofre(f"{NOME_DECISOES} não existe; crie-a antes")
    agora = agora or datetime.now()
    limpar = lambda t: t.replace("|", "/").replace("\n", " ").strip()  # noqa: E731
    linha = f"| {agora.strftime('%Y-%m-%d')} | {limpar(decisao)} | {limpar(motivo)} | {limpar(quem)} | {limpar(fonte) or '-'} |"
    texto = arquivo.read_text(encoding="utf-8").rstrip("\n")
    arquivo.write_text(texto + "\n" + linha + "\n", encoding="utf-8", newline="\n")
    return linha


def registrar_pendencia(cofre, texto, quem="", bloqueia="", agora=None):
    cofre = _validar_cofre(cofre)
    if not texto.strip():
        raise ErroCofre("descreva a pendência")
    arquivo = cofre / NOME_PENDENCIAS
    if not arquivo.exists():
        raise ErroCofre(f"{NOME_PENDENCIAS} não existe; crie-a antes")
    agora = agora or datetime.now()
    extras = [f"quem responde: {quem.strip()}" if quem.strip() else "", f"bloqueia: {bloqueia.strip()}" if bloqueia.strip() else "",
              f"desde {agora.strftime('%Y-%m-%d')}"]
    linha = f"- [ ] {texto.replace(chr(10), ' ').strip()} ({'; '.join(e for e in extras if e)})"
    conteudo = arquivo.read_text(encoding="utf-8").rstrip("\n")
    arquivo.write_text(conteudo + "\n" + linha + "\n", encoding="utf-8", newline="\n")
    return linha


def resolver_pendencia(cofre, trecho, agora=None):
    cofre = _validar_cofre(cofre)
    arquivo = cofre / NOME_PENDENCIAS
    if not arquivo.exists():
        raise ErroCofre(f"{NOME_PENDENCIAS} não existe")
    linhas = arquivo.read_text(encoding="utf-8").split("\n")
    alvo = normalizar(trecho.strip())
    if not alvo:
        raise ErroCofre("informe um trecho da pendência")
    candidatas = [i for i, l in enumerate(linhas) if l.startswith("- [ ]") and alvo in normalizar(l)]
    if len(candidatas) != 1:
        raise ErroCofre(f"{len(candidatas)} pendências abertas contêm '{trecho}'; use um trecho que identifique uma só")
    agora = agora or datetime.now()
    i = candidatas[0]
    linhas[i] = linhas[i].replace("- [ ]", "- [x]", 1).rstrip(")") + f"; resolvida em {agora.strftime('%Y-%m-%d')})"
    arquivo.write_text("\n".join(linhas), encoding="utf-8", newline="\n")
    return linhas[i]


# ---------------------------------------------------------------------------------------------------------------
# Linha de comando
# ---------------------------------------------------------------------------------------------------------------

def principal(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--cofre", default=str(COFRE_PADRAO))
    sub = p.add_subparsers(dest="comando", required=True)
    sub.add_parser("estado")
    b = sub.add_parser("buscar")
    b.add_argument("termos", nargs="+")
    b.add_argument("--maximo", type=int, default=8)
    sub.add_parser("indice")
    sub.add_parser("verificar")
    m = sub.add_parser("metadados")
    m.add_argument("--aplicar", action="store_true")
    c = sub.add_parser("checkpoint")
    c.add_argument("texto")
    d = sub.add_parser("decisao")
    d.add_argument("texto")
    d.add_argument("--motivo", required=True)
    d.add_argument("--quem", default="usuario")
    d.add_argument("--fonte", default="")
    pe = sub.add_parser("pendencia")
    pe.add_argument("texto", nargs="?", default="")
    pe.add_argument("--quem", default="")
    pe.add_argument("--bloqueia", default="")
    pe.add_argument("--resolver", default="")
    args = p.parse_args(argv)
    cofre = Path(args.cofre)
    try:
        if args.comando == "estado":
            arq = cofre / NOME_ESTADO
            if not arq.exists():
                raise ErroCofre(f"{NOME_ESTADO} não existe")
            print(arq.read_text(encoding="utf-8"))
        elif args.comando == "buscar":
            achados = buscar(cofre, args.termos, args.maximo)
            if not achados:
                print("Informação não localizada no cofre para: " + " ".join(args.termos))
                return 1
            for a in achados:
                print(f"{a['caminho']}")
                for linha, trecho in a["trechos"]:
                    print(f"  {linha}: {trecho}")
        elif args.comando == "indice":
            print(f"{gravar_indice(cofre)} notas no índice")
        elif args.comando == "verificar":
            problemas = verificar(cofre, RAIZ)
            for nivel, caminho, msg in problemas:
                print(f"{nivel.upper():<5} {caminho}: {msg}")
            erros = sum(1 for n, _, _ in problemas if n == "erro")
            print(f"{erros} erro(s), {len(problemas) - erros} aviso(s)")
            return 1 if erros else 0
        elif args.comando == "metadados":
            propostas = propor_metadados(cofre)
            for relativo, campos in propostas.items():
                print(f"{relativo}: " + "; ".join(f"{k}={v}" for k, v in campos.items()))
            if args.aplicar:
                print(f"{aplicar_metadados(cofre, propostas)} nota(s) atualizada(s)")
            else:
                print(f"{len(propostas)} nota(s) com metadados faltando (use --aplicar para gravar)")
        elif args.comando == "checkpoint":
            print(registrar_checkpoint(cofre, args.texto))
        elif args.comando == "decisao":
            print(registrar_decisao(cofre, args.texto, args.motivo, args.quem, args.fonte))
        elif args.comando == "pendencia":
            print(resolver_pendencia(cofre, args.resolver) if args.resolver else registrar_pendencia(cofre, args.texto, args.quem, args.bloqueia))
    except ErroCofre as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(principal())
