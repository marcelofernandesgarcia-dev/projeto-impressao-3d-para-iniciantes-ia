"""Backup do cofre Obsidian do projeto 3D: zip com manifesto de hashes, verificação, restauração segura e retenção.

Por que existe: o cofre local não tinha cópia de segurança. Este backup inclui as imagens de `Referências` (que NUNCA vão ao Git) e
o `MANIFESTO.json` com o sha256 de cada arquivo, para provar que a cópia está íntegra e restaurável.

Uso:
    python scripts/backup_cofre.py criar [--destino PASTA] [--origem PASTA] [--manter 10]
    python scripts/backup_cofre.py verificar ARQUIVO.zip
    python scripts/backup_cofre.py restaurar ARQUIVO.zip --para PASTA_VAZIA
O destino pode ser uma pasta sincronizada com o Google Drive (Google Drive para computador): então a nuvem recebe cada backup.
Códigos de saída: 0 ok; 1 backup com problema; 2 uso inválido. Só biblioteca padrão.
"""

import argparse
import hashlib
import json
import os
import sys
import tempfile
import zipfile
from datetime import datetime
from pathlib import Path, PurePosixPath

ORIGEM_PADRAO = Path(r"C:\Users\marce\Cerebro Pessoal\Impressão 3D")
DESTINO_PADRAO = Path(r"C:\Users\marce\Backups\cofre-impressao-3d")
PREFIXO = "cofre-impressao-3d_"
NOME_MANIFESTO = "MANIFESTO.json"
PASTA_NO_ZIP = "Impressão 3D"
EXTENSOES_TEMPORARIAS = {".tmp", ".swp", ".lock"}


class ErroBackup(ValueError):
    """Origem, destino ou arquivo de backup inválido."""


def sha256_bytes(dados):
    return hashlib.sha256(dados).hexdigest()


def listar_arquivos(origem):
    origem = Path(origem)
    if not origem.is_dir():
        raise ErroBackup(f"origem não é uma pasta: {origem}")
    return sorted(p for p in origem.rglob("*") if p.is_file() and p.suffix.lower() not in EXTENSOES_TEMPORARIAS)


def montar_manifesto(origem, arquivos, agora):
    itens = []
    for p in arquivos:
        dados = p.read_bytes()
        itens.append({"caminho": p.relative_to(origem).as_posix(), "tamanho": len(dados), "sha256": sha256_bytes(dados)})
    return {"criado_em": agora.strftime("%Y-%m-%d %H:%M:%S"), "origem": str(origem.name), "arquivos": itens,
            "total_arquivos": len(itens), "total_bytes": sum(i["tamanho"] for i in itens)}


def criar_backup(origem, destino_dir, agora=None, manter=10):
    """Cria `<destino>/cofre-impressao-3d_AAAAMMDD-HHMMSS.zip` de forma atômica e devolve (caminho, manifesto)."""
    origem, destino_dir = Path(origem), Path(destino_dir)
    if manter < 1:
        raise ErroBackup("manter deve ser pelo menos 1")
    arquivos = listar_arquivos(origem)
    if not arquivos:
        raise ErroBackup("a origem não tem arquivos; nada a copiar")
    agora = agora or datetime.now()
    destino_dir.mkdir(parents=True, exist_ok=True)
    manifesto = montar_manifesto(origem, arquivos, agora)
    final = destino_dir / f"{PREFIXO}{agora.strftime('%Y%m%d-%H%M%S')}.zip"
    if final.exists():
        raise ErroBackup(f"já existe {final.name}; aguarde um segundo ou escolha outro destino")
    descritor, temporario = tempfile.mkstemp(suffix=".tmp", dir=destino_dir)
    os.close(descritor)
    try:
        with zipfile.ZipFile(temporario, "w", zipfile.ZIP_DEFLATED) as z:
            for p in arquivos:
                z.write(p, f"{PASTA_NO_ZIP}/{p.relative_to(origem).as_posix()}")
            z.writestr(NOME_MANIFESTO, json.dumps(manifesto, ensure_ascii=False, indent=2))
        problemas = verificar_backup(temporario)
        if problemas:
            raise ErroBackup("backup recém-criado não passou na verificação: " + "; ".join(problemas[:3]))
        os.replace(temporario, final)
    except Exception:
        Path(temporario).unlink(missing_ok=True)
        raise
    aplicar_retencao(destino_dir, manter)
    return final, manifesto


def verificar_backup(caminho):
    """Lista de problemas do zip: corrompido, sem manifesto, arquivo ausente, extra ou com hash diferente."""
    caminho = Path(caminho)
    if not caminho.is_file():
        return [f"arquivo não encontrado: {caminho}"]
    try:
        with zipfile.ZipFile(caminho) as z:
            ruim = z.testzip()
            if ruim:
                return [f"zip corrompido em {ruim}"]
            if NOME_MANIFESTO not in z.namelist():
                return ["backup sem MANIFESTO.json"]
            manifesto = json.loads(z.read(NOME_MANIFESTO).decode("utf-8"))
            esperados = {f"{PASTA_NO_ZIP}/{i['caminho']}": i for i in manifesto["arquivos"]}
            problemas = []
            for nome, item in esperados.items():
                if nome not in z.namelist():
                    problemas.append(f"arquivo ausente no backup: {item['caminho']}")
                elif sha256_bytes(z.read(nome)) != item["sha256"]:
                    problemas.append(f"hash diverge: {item['caminho']}")
            extras = [n for n in z.namelist() if n != NOME_MANIFESTO and n not in esperados and not n.endswith("/")]
            problemas += [f"arquivo fora do manifesto: {n}" for n in extras]
            return problemas
    except (zipfile.BadZipFile, json.JSONDecodeError, KeyError, UnicodeDecodeError) as erro:
        return [f"backup ilegível: {type(erro).__name__}"]


def aplicar_retencao(destino_dir, manter):
    """Apaga os backups mais antigos além de `manter` (só arquivos com o nosso prefixo). Devolve os removidos."""
    antigos = sorted(Path(destino_dir).glob(f"{PREFIXO}*.zip"))
    removidos = antigos[:-manter] if len(antigos) > manter else []
    for arq in removidos:
        arq.unlink()
    return removidos


def restaurar(caminho, para):
    """Extrai para uma pasta vazia (ou inexistente), depois de verificar. Recusa nomes que escapam da pasta."""
    problemas = verificar_backup(caminho)
    if problemas:
        raise ErroBackup("backup com problema, restauração recusada: " + "; ".join(problemas[:3]))
    para = Path(para)
    if para.exists() and any(para.iterdir()):
        raise ErroBackup(f"a pasta de destino não está vazia: {para}")
    para.mkdir(parents=True, exist_ok=True)
    raiz = para.resolve()
    with zipfile.ZipFile(caminho) as z:
        for nome in z.namelist():
            if nome == NOME_MANIFESTO or nome.endswith("/"):
                continue
            partes = PurePosixPath(nome.replace("\\", "/")).parts
            if ".." in partes or nome.startswith(("/", "\\")) or (partes and ":" in partes[0]):
                raise ErroBackup(f"nome perigoso no backup: {nome}")
            alvo = (para / nome).resolve()
            if raiz not in alvo.parents:
                raise ErroBackup(f"nome perigoso no backup: {nome}")
            try:
                alvo.parent.mkdir(parents=True, exist_ok=True)
                alvo.write_bytes(z.read(nome))
            except OSError as erro:
                raise ErroBackup(f"não foi possível gravar {nome!r}: {erro.strerror or type(erro).__name__}") from erro
    return sum(1 for _ in raiz.rglob("*") if _.is_file())


def principal(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="comando", required=True)
    c = sub.add_parser("criar")
    c.add_argument("--origem", default=str(ORIGEM_PADRAO))
    c.add_argument("--destino", default=str(DESTINO_PADRAO))
    c.add_argument("--manter", type=int, default=10)
    v = sub.add_parser("verificar")
    v.add_argument("arquivo")
    r = sub.add_parser("restaurar")
    r.add_argument("arquivo")
    r.add_argument("--para", required=True)
    args = p.parse_args(argv)
    try:
        if args.comando == "criar":
            arquivo, m = criar_backup(args.origem, args.destino, manter=args.manter)
            print(f"backup criado e verificado: {arquivo} ({m['total_arquivos']} arquivos, {m['total_bytes']} B de conteúdo, "
                  f"{arquivo.stat().st_size} B no zip)")
        elif args.comando == "verificar":
            problemas = verificar_backup(args.arquivo)
            for x in problemas:
                print("PROBLEMA", x)
            print(f"{len(problemas)} problema(s)")
            return 1 if problemas else 0
        elif args.comando == "restaurar":
            print(f"{restaurar(args.arquivo, args.para)} arquivo(s) restaurado(s) em {args.para}")
    except ErroBackup as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(principal())
