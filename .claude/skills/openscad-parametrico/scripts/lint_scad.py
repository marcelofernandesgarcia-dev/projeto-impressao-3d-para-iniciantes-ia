"""Lint simples de modelos OpenSCAD: pega os erros que os estudos apontaram como mais comuns.

Uso:
    python .claude/skills/openscad-parametrico/scripts/lint_scad.py modelos/x.scad [outros.scad]

Regras (todas por texto, sem executar o OpenSCAD; podem dar falso positivo, então são avisos):
  L1 ponto e vírgula logo depois de translate/rotate/scale/mirror/color (a transformação age sobre nada)
  L2 variável de nível superior definida mais de uma vez (vale a última)
  L3 uso de -p/-P na documentação do cabeçalho (ignora variável não literal em silêncio)
  L4 variável `parte` sem assert que a valide
  L5 maquete chamada sem % e fora de if (entra na peça impressa)
  L6 linha de parâmetro numérico sem comentário de unidade ou origem

Códigos de saída: 0 sem avisos; 1 com avisos; 2 uso inválido. Só biblioteca padrão.
"""

import re
import sys
from pathlib import Path

ATRIBUICAO_TOPO = re.compile(r"^([a-zA-Z_]\w*)\s*=\s*[^=;].*;")
PARAMETRO_NUMERICO = re.compile(r"^([a-zA-Z_]\w*)\s*=\s*-?\d+(\.\d+)?\s*;\s*(//.*)?$")
CHAMADA_MAQUETE = re.compile(r"\bmaquete_\w+\s*\(")
TRANSFORMACAO = re.compile(r"\b(translate|rotate|scale|mirror|color)\s*\(")
SE = re.compile(r"\bif\b")


def sem_comentario(linha):
    return linha.split("//", 1)[0]


def transformacao_vazia(codigo):
    """True se alguma transformação fecha os parênteses e é seguida direto de ponto e vírgula."""
    for m in TRANSFORMACAO.finditer(codigo):
        nivel, j = 1, m.end()
        while j < len(codigo) and nivel:
            nivel += (codigo[j] == "(") - (codigo[j] == ")")
            j += 1
        if nivel == 0 and codigo[j:].lstrip().startswith(";"):
            return True
    return False


def analisar(texto):
    """Devolve lista de (linha, codigo, mensagem)."""
    avisos = []
    linhas = texto.splitlines()
    vistas = {}
    profundidade = 0
    tem_parte = False
    tem_assert_parte = False
    for i, bruta in enumerate(linhas, 1):
        codigo = sem_comentario(bruta).strip()
        if not codigo:
            continue
        if transformacao_vazia(codigo):
            avisos.append((i, "L1", "ponto e vírgula depois de transformação: ela não age sobre nada"))
        if profundidade == 0:
            m = ATRIBUICAO_TOPO.match(codigo)
            if m and not codigo.startswith(("module", "function", "include", "use")):
                nome = m.group(1)
                if nome in vistas:
                    avisos.append((i, "L2", f"'{nome}' já definida na linha {vistas[nome]}: vale a última"))
                vistas[nome] = i
                if nome == "parte":
                    tem_parte = True
            if PARAMETRO_NUMERICO.match(codigo) and "//" not in bruta and not codigo.startswith("$"):
                avisos.append((i, "L6", "parâmetro numérico sem comentário de unidade ou origem"))
        if "assert" in codigo and "parte" in codigo:
            tem_assert_parte = True
        if re.search(r"(?<![\w-])-[pP]\b", bruta) and bruta.lstrip().startswith("//"):
            avisos.append((i, "L3", "use -D por parâmetro; -p/-P ignora variável não literal em silêncio"))
        if CHAMADA_MAQUETE.search(codigo) and not codigo.startswith("module"):
            if "%" not in codigo and not SE.search(codigo) and "mostrar" not in codigo and profundidade == 0:
                avisos.append((i, "L5", "maquete fora de % ou if: vai para a peça impressa"))
        profundidade += codigo.count("{") - codigo.count("}")
        profundidade = max(profundidade, 0)
    if tem_parte and not tem_assert_parte:
        avisos.append((0, "L4", "variável 'parte' sem assert que valide os valores aceitos"))
    return avisos


def principal(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        print("uso: lint_scad.py arquivo.scad [...]", file=sys.stderr)
        return 2
    total = 0
    for nome in argv:
        caminho = Path(nome)
        try:
            texto = caminho.read_text(encoding="utf-8")
        except OSError as erro:
            print(f"erro: não foi possível ler {nome}: {erro.strerror}", file=sys.stderr)
            return 2
        for linha, codigo, msg in analisar(texto):
            total += 1
            local = f"{nome}:{linha}" if linha else nome
            print(f"{local}: {codigo} {msg}")
    print(f"{total} aviso(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(principal())
