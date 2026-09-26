"""Prancha comparativa: referência e render do modelo lado a lado, em uma página HTML única.

Uso:
  python prancha_comparativa.py --ref referencia.png --modelo render.png \\
      --legenda-ref "Rascunho do autor" --legenda-modelo "Variante A" --titulo "FAMÍLIA" [--saida arquivo.html]

Pode repetir --modelo (e --legenda-modelo) para várias alternativas. As imagens ficam embutidas (base64), então a
página é um arquivo só. Saída padrão: stl/pranchas/ (fora do Git, porque a referência pode ter dado pessoal).
Só biblioteca padrão. Códigos de saída: 0 ok, 2 uso inválido (arquivo ausente, tipo não aceito, imagem grande demais).
"""

import argparse
import base64
import html
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]
TIPOS = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif", ".webp": "image/webp"}
LIMITE_MB = 8
ASPECTOS = ["Composição", "Proporção", "Estilo da letra", "Volume", "Acabamento", "Leitura", "Uso", "Intenção"]


class ErroPrancha(ValueError):
    """Entrada inválida para a prancha."""


def tipo_da_imagem(caminho):
    """Tipo MIME pela extensão; levanta ErroPrancha se não for imagem aceita."""
    extensao = Path(caminho).suffix.lower()
    if extensao not in TIPOS:
        raise ErroPrancha(f"tipo de imagem não aceito: '{extensao or 'sem extensão'}' (use {', '.join(sorted(TIPOS))})")
    return TIPOS[extensao]


def ler_imagem(caminho, limite_mb=LIMITE_MB):
    """Devolve a imagem como data URI. Confere existência, tipo e tamanho."""
    caminho = Path(caminho)
    tipo = tipo_da_imagem(caminho)
    if not caminho.is_file():
        raise ErroPrancha(f"arquivo não encontrado: {caminho.name}")
    tamanho = caminho.stat().st_size
    if tamanho == 0:
        raise ErroPrancha(f"arquivo vazio: {caminho.name}")
    if tamanho > limite_mb * 1024 * 1024:
        raise ErroPrancha(f"{caminho.name} tem {tamanho / 1024 / 1024:.1f} MB; o limite é {limite_mb} MB")
    return f"data:{tipo};base64," + base64.b64encode(caminho.read_bytes()).decode("ascii")


def _figura(uri, legenda, papel):
    texto = html.escape(legenda)
    return (f'<figure class="{papel}"><img src="{uri}" alt="{texto}"><figcaption>{texto}</figcaption></figure>')


def montar_prancha(titulo, referencias, modelos, aspectos=ASPECTOS, data=None, invertida=False):
    """HTML da prancha. `referencias` e `modelos` são listas de (uri, legenda). Função pura.

    `invertida=True` gira todas as imagens em 180 graus (exercício de percepção do notebook Fronteiras: comparar de ponta-cabeça
    desliga o reconhecimento simbólico e mostra proporção, ângulo e espaço negativo). O texto e a tabela não giram.
    """
    if not referencias:
        raise ErroPrancha("é preciso ao menos uma referência")
    if not modelos:
        raise ErroPrancha("é preciso ao menos um render do modelo")
    for uri, legenda in list(referencias) + list(modelos):
        if not legenda.strip():
            raise ErroPrancha("toda imagem precisa de legenda (ela vira o texto alternativo)")
    data = data or date.today().isoformat()
    classe_corpo = ' class="inv"' if invertida else ""
    aviso_inversao = ("<p class=\"aviso\">Imagens de ponta-cabeça: compare proporções, ângulos e o espaço vazio entre os elementos (espaço negativo) "
                      "antes de responder ao checklist.</p>") if invertida else ""
    linhas = "".join(f"<tr><th scope=\"row\">{html.escape(a)}</th><td></td><td></td></tr>" for a in aspectos)
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Prancha comparativa: {html.escape(titulo)}</title>
<style>
body{{font:16px/1.5 system-ui,sans-serif;margin:0;padding:16px;background:#f5f7f6;color:#1b2a2f}}
main{{max-width:1100px;margin:0 auto}}
h1{{font-size:1.4rem;margin:.2rem 0}} h2{{font-size:1.05rem;margin:1.6rem 0 .5rem}}
.grade{{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}}
figure{{margin:0;background:#fff;border:1px solid #d5dedb;padding:8px}}
figure.ref{{border-color:#0f766e}}
img{{max-width:100%;height:auto;display:block}}
figcaption{{font-size:.85rem;color:#55676d;padding-top:6px}}
table{{border-collapse:collapse;width:100%;background:#fff}} th,td{{border:1px solid #d5dedb;padding:.5rem;text-align:left}}
td{{min-width:8rem;height:2.2rem}}
.aviso{{font-size:.85rem;color:#55676d}}
body.inv img{{transform:rotate(180deg)}}
@media (prefers-color-scheme:dark){{body{{background:#111a1d;color:#e3ecea}}figure,table{{background:#182428}}th,td,figure{{border-color:#2b3c41}}figcaption,.aviso{{color:#9bb0b3}}}}
</style></head><body{classe_corpo}><main>
<h1>Prancha comparativa: {html.escape(titulo)}</h1>
<p class="aviso">{html.escape(data)} · produzido com apoio de IA · a referência é só para comparação e não deve ser versionada.</p>
{aviso_inversao}<h2>Referência</h2><div class="grade">{"".join(_figura(u, l, "ref") for u, l in referencias)}</div>
<h2>Modelo</h2><div class="grade">{"".join(_figura(u, l, "modelo") for u, l in modelos)}</div>
<h2>Checklist de fidelidade (preencher com o usuário)</h2>
<div style="overflow-x:auto"><table><thead><tr><th scope="col">Aspecto</th><th scope="col">Resposta do usuário</th><th scope="col">Ajuste combinado</th></tr></thead><tbody>{linhas}</tbody></table></div>
</main></body></html>
"""


def principal(argv=None):
    a = argparse.ArgumentParser(description="Prancha comparativa referência x modelo")
    a.add_argument("--ref", action="append", required=True, help="imagem de referência (pode repetir)")
    a.add_argument("--legenda-ref", action="append", help="legenda de cada referência, na mesma ordem")
    a.add_argument("--modelo", action="append", required=True, help="render do modelo (pode repetir)")
    a.add_argument("--legenda-modelo", action="append", help="legenda de cada render, na mesma ordem")
    a.add_argument("--titulo", required=True)
    a.add_argument("--invertida", action="store_true", help="gira as imagens em 180 graus (comparar de ponta-cabeça)")
    a.add_argument("--saida", help="arquivo HTML de saída (padrão: stl/pranchas/<titulo>.html)")
    args = a.parse_args(argv)
    try:
        legendas_ref = args.legenda_ref or []
        legendas_mod = args.legenda_modelo or []
        if len(legendas_ref) != len(args.ref) or len(legendas_mod) != len(args.modelo):
            raise ErroPrancha("informe uma legenda para cada --ref e cada --modelo")
        refs = [(ler_imagem(p), l) for p, l in zip(args.ref, legendas_ref)]
        mods = [(ler_imagem(p), l) for p, l in zip(args.modelo, legendas_mod)]
        pagina = montar_prancha(args.titulo, refs, mods, invertida=args.invertida)
    except ErroPrancha as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    if args.saida:
        saida = Path(args.saida)
        if saida.suffix.lower() != ".html":
            print(f"ERRO: a prancha é uma página HTML; use --saida com a extensão .html (recebido: {saida.name})", file=sys.stderr)
            return 2
    else:
        nome = "".join(c if c.isalnum() else "_" for c in args.titulo).strip("_") or "prancha"
        saida = RAIZ / "stl" / "pranchas" / f"{nome}.html"
    try:
        saida.parent.mkdir(parents=True, exist_ok=True)
        saida.write_text(pagina, encoding="utf-8", newline="\n")
    except OSError as erro:
        print(f"ERRO: não foi possível escrever '{saida}': {erro}", file=sys.stderr)
        return 2
    print(f"Prancha gerada: {saida}")
    return 0


if __name__ == "__main__":
    sys.exit(principal())
