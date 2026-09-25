"""Sincroniza o cofre Obsidian do projeto 3D (fonte de verdade) com a cópia versionada `cofre-obsidian/`.

Uso:
    python scripts/sincronizar_cofre.py
    python scripts/sincronizar_cofre.py --origem "C:\\...\\Impressão 3D" --destino cofre-obsidian

Regra de privacidade (25/09/2026): imagens da pasta `Referências` (rascunhos, desenhos e imagens de IA, que podem mostrar
nomes de familiares) ficam SÓ no cofre local. Esta cópia leva as notas, nunca as imagens; imagens que já estejam no destino
dentro de `Referências` são removidas da cópia (o cofre local não é tocado). Não apaga nenhum outro arquivo do destino.
Códigos de saída: 0 ok; 2 uso inválido. Só biblioteca padrão.
"""

import argparse
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIGEM_PADRAO = Path(r"C:\Users\marce\Cerebro Pessoal\Impressão 3D")
DESTINO_PADRAO = RAIZ / "cofre-obsidian"
PASTA_PRIVADA = "Referências"
EXTENSOES_DE_IMAGEM = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tif", ".tiff", ".heic", ".heif"}


class ErroSincronizacao(ValueError):
    """Origem ou destino inválido."""


def e_imagem_privada(relativo):
    """O caminho relativo é uma imagem dentro da pasta de referências? (comparação sem diferenciar maiúsculas)"""
    partes = [p.lower() for p in Path(relativo).parts]
    return PASTA_PRIVADA.lower() in partes[:-1] and Path(relativo).suffix.lower() in EXTENSOES_DE_IMAGEM


def sincronizar(origem, destino):
    """Copia arquivos novos ou alterados de `origem` para `destino`. Devolve contagens."""
    origem, destino = Path(origem), Path(destino)
    if not origem.is_dir():
        raise ErroSincronizacao(f"origem não é uma pasta: {origem}")
    if origem.resolve() == destino.resolve():
        raise ErroSincronizacao("origem e destino são a mesma pasta")
    destino.mkdir(parents=True, exist_ok=True)
    resumo = {"copiados": 0, "iguais": 0, "imagens_privadas_ignoradas": 0, "imagens_privadas_removidas_do_destino": 0}
    for arquivo in sorted(origem.rglob("*")):
        if not arquivo.is_file():
            continue
        relativo = arquivo.relative_to(origem)
        if e_imagem_privada(relativo):
            resumo["imagens_privadas_ignoradas"] += 1
            continue
        alvo = destino / relativo
        if alvo.exists() and alvo.read_bytes() == arquivo.read_bytes():
            resumo["iguais"] += 1
            continue
        alvo.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(arquivo, alvo)
        resumo["copiados"] += 1
    for arquivo in sorted(destino.rglob("*")):
        if arquivo.is_file() and e_imagem_privada(arquivo.relative_to(destino)):
            arquivo.unlink()
            resumo["imagens_privadas_removidas_do_destino"] += 1
    return resumo


def principal(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--origem", default=str(ORIGEM_PADRAO))
    p.add_argument("--destino", default=str(DESTINO_PADRAO))
    args = p.parse_args(argv)
    try:
        resumo = sincronizar(args.origem, args.destino)
    except ErroSincronizacao as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    print("sincronizado: " + ", ".join(f"{k}={v}" for k, v in resumo.items()))
    return 0


if __name__ == "__main__":
    sys.exit(principal())
