"""Verificação espacial de peças contra componentes reais (fase F3 do estudo de uso e viabilidade).

O que verifica, sempre por geometria (não simula física: vibração, fadiga, fluência e calor exigem teste real):
  retencao       o componente não sai por nenhuma translação (±X, ±Y, ±Z) nem basculamento (levantar cada lado)
  folga_minima   distância livre na direção antes de tocar a peça
  interferencia  volume de interseção entre duas partes
  zona_livre     a peça não invade zonas (câmera, porta USB, botões...) do componente
  empilhamento   folga de pior caso de uma cota crítica (cálculo puro)

Como mede: o OpenSCAD calcula o volume da interseção entre os STL da peça e do componente deslocado. Um
deslocamento por varredura usa a união de cópias do componente em passos pequenos (o passo tem de ser menor que a
menor parede, senão o componente "atravessa" a parede sem ser visto) e busca binária para achar o primeiro contato.

REGRA DE SEGURANÇA (lição de 24/09/2026): se o OpenSCAD falhar ou avisar, a verificação FALHA. Ausência de arquivo
NUNCA vale como "sem colisão"; só a mensagem "top level object is empty", sozinha, vale como interseção vazia.
Só biblioteca padrão; o OpenSCAD é chamado por uma função injetada (executar), o que permite testar sem ele.
"""

import math
import tempfile
from pathlib import Path

import malha
from regras import ErroConfiguracao, Resultado

DIRECOES = {"+X": (1, 0, 0), "-X": (-1, 0, 0), "+Y": (0, 1, 0), "-Y": (0, -1, 0), "+Z": (0, 0, 1), "-Z": (0, 0, -1)}
# Basculamento: "L+X" levanta o lado +X girando em torno da borda inferior do lado oposto (-X), e assim por diante.
BASCULAMENTOS = ("L+X", "L-X", "L+Y", "L-Y")
MODOS = tuple(DIRECOES) + BASCULAMENTOS

ESTADOS = ("verificado", "reprovado", "pendente", "erro")


class ErroEspacial(RuntimeError):
    """A medição não pôde ser feita com segurança (OpenSCAD falhou, avisou ou não gerou geometria)."""


# ---------------------------------------------------------------------------------------------------------------
# Cálculos puros
# ---------------------------------------------------------------------------------------------------------------

def primeira_colisao(colide, n):
    """Menor k em 1..n tal que colide(k) é verdadeiro, supondo colide monótono (uma vez verdadeiro, segue verdadeiro).

    `colide(k)` responde: o percurso até o passo k já tocou a peça? Devolve None se nem colide(n) é verdadeiro.
    """
    if n < 1:
        raise ErroConfiguracao("n deve ser pelo menos 1")
    if not colide(n):
        return None
    baixo, alto = 0, n          # invariante: colide(baixo) é falso (ou baixo = 0), colide(alto) é verdadeiro
    while alto - baixo > 1:
        meio = (baixo + alto) // 2
        if colide(meio):
            alto = meio
        else:
            baixo = meio
    return alto


def folga_pior_caso(cadeia):
    """Folga mínima e máxima de uma cadeia de cotas: [{nome, nominal, tol, sinal}], sinal +1 para vãos e -1 para objetos."""
    if not isinstance(cadeia, list) or len(cadeia) < 2:
        raise ErroConfiguracao("a cadeia de cotas precisa de pelo menos 2 itens")
    total, tol = 0.0, 0.0
    for item in cadeia:
        if not isinstance(item, dict) or item.get("sinal") not in (1, -1):
            raise ErroConfiguracao(f"item de cadeia inválido (sinal deve ser 1 ou -1): {item!r}")
        for campo in ("nominal", "tol"):
            v = item.get(campo)
            if isinstance(v, bool) or not isinstance(v, (int, float)) or (campo == "tol" and v < 0):
                raise ErroConfiguracao(f"item de cadeia {item.get('nome', '?')}: '{campo}' inválido")
        total += item["sinal"] * item["nominal"]
        tol += item["tol"]
    return total - tol, total + tol


def avaliar_empilhamento(cadeia, folga_minima_mm):
    minima, maxima = folga_pior_caso(cadeia)
    if minima < folga_minima_mm:
        return Resultado(False, f"folga de pior caso {minima:g} mm abaixo do mínimo de {folga_minima_mm:g} mm "
                                f"(folga máxima {maxima:g} mm)")
    return Resultado(True, f"folga de pior caso {minima:g} mm (mínimo {folga_minima_mm:g}); folga máxima {maxima:g} mm")


def avaliar_retencao(modos, permitidos):
    """`modos`: {modo: distancia_livre_mm ou None (=livre até o limite) ou True/False para basculamento}.

    Cada modo de MODOS deve estar presente. Um modo 'livre' que não está em `permitidos` reprova.
    Entrada normalizada: valor False = bloqueado; qualquer outro (None, número maior que zero, True) = ver abaixo.
    """
    faltando = [m for m in MODOS if m not in modos]
    if faltando:
        raise ErroConfiguracao(f"modos não medidos: {', '.join(faltando)}")
    desconhecidos = [p for p in permitidos if p not in MODOS]
    if desconhecidos:
        raise ErroConfiguracao(f"modos permitidos desconhecidos: {', '.join(desconhecidos)}; use {', '.join(MODOS)}")
    livres = sorted(m for m, v in modos.items() if v is None or v is True)
    indevidos = [m for m in livres if m not in permitidos]
    if indevidos:
        return Resultado(False, "o componente sai livremente por: " + ", ".join(indevidos)
                         + ("; permitidos: " + ", ".join(permitidos) if permitidos else ""))
    if livres:
        return Resultado(True, "retido em todos os modos, exceto os permitidos: " + ", ".join(livres))
    return Resultado(True, "retido em todos os modos")


def avaliar_folga(distancias, minimo_mm):
    """`distancias`: {direcao: distancia livre em mm, ou None se livre até o limite testado}."""
    ruins = {d: v for d, v in distancias.items() if v is not None and v < minimo_mm}
    if ruins:
        return Resultado(False, "folga abaixo de " + f"{minimo_mm:g} mm em " + ", ".join(f"{d} ({v:g} mm)" for d, v in ruins.items()))
    partes = ", ".join(f"{d} {'>= limite' if v is None else f'{v:g} mm'}" for d, v in distancias.items())
    return Resultado(True, f"folga de pelo menos {minimo_mm:g} mm ({partes})")


def avaliar_interferencia(volume_mm3, maximo_mm3):
    if volume_mm3 > maximo_mm3:
        return Resultado(False, f"as partes interferem: {volume_mm3:.2f} mm3 de interseção (máximo {maximo_mm3:g} mm3)")
    return Resultado(True, f"sem interferência ({volume_mm3:.2f} mm3, máximo {maximo_mm3:g})")


def avaliar_zonas(volumes_por_zona, maximo_mm3):
    invadidas = {z: v for z, v in volumes_por_zona.items() if v > maximo_mm3}
    if invadidas:
        return Resultado(False, "a peça invade a zona livre: " + ", ".join(f"{z} ({v:.2f} mm3)" for z, v in invadidas.items()))
    return Resultado(True, "nenhuma zona livre invadida: " + ", ".join(volumes_por_zona))


def maturidade_sustentada(maturidade, estados, metodos):
    """A maturidade declarada é sustentada pelos requisitos? M3 pede os automáticos verificados; M4 e M5 pedem todos.

    `estados`: {id: estado}; `metodos`: {id: metodo}. Requisitos em erro ou reprovados nunca sustentam M3 ou mais.
    """
    nivel = int(maturidade[1])
    if nivel < 3:
        return Resultado(True, f"maturidade {maturidade} não exige requisitos verificados")
    exigidos = [i for i in estados if nivel >= 4 or metodos[i] == "analise"]
    faltam = sorted(i for i in exigidos if estados[i] != "verificado")
    if faltam:
        return Resultado(False, f"maturidade {maturidade} declarada, mas não estão verificados: {', '.join(faltam)}")
    return Resultado(True, f"maturidade {maturidade} sustentada pelos requisitos verificados")


# ---------------------------------------------------------------------------------------------------------------
# Cenas OpenSCAD (texto) e medição
# ---------------------------------------------------------------------------------------------------------------

def _scad_path(caminho):
    return str(Path(caminho).resolve()).replace("\\", "/")


def _num(v):
    return repr(round(float(v), 6))


def cena_interseccao(peca, componente, transformacoes):
    """Interseção entre a peça e a união das cópias do componente, cada uma com sua transformação (texto OpenSCAD)."""
    copias = "\n".join(f"        {t} import(\"{_scad_path(componente)}\");" for t in transformacoes)
    return f'intersection() {{\n    import("{_scad_path(peca)}");\n    union() {{\n{copias}\n    }}\n}}\n'


def t_translacao(direcao, distancia):
    dx, dy, dz = (c * distancia for c in DIRECOES[direcao])
    return f"translate([{_num(dx)},{_num(dy)},{_num(dz)}])"


def t_basculamento(modo, graus, caixa):
    """Gira o componente `graus` em torno da borda inferior oposta ao lado que sobe. `caixa` = (min, max) do componente."""
    (x0, y0, z0), (x1, y1, z1) = caixa
    if modo == "L+X":
        p, rot = (x0, 0, z0), (0, -graus, 0)
    elif modo == "L-X":
        p, rot = (x1, 0, z0), (0, graus, 0)
    elif modo == "L+Y":
        p, rot = (0, y0, z0), (graus, 0, 0)
    elif modo == "L-Y":
        p, rot = (0, y1, z0), (-graus, 0, 0)
    else:
        raise ErroConfiguracao(f"basculamento desconhecido: {modo}")
    return (f"translate([{_num(p[0])},{_num(p[1])},{_num(p[2])}]) rotate([{_num(rot[0])},{_num(rot[1])},{_num(rot[2])}]) "
            f"translate([{_num(-p[0])},{_num(-p[1])},{_num(-p[2])}])")


def caixa_do_stl(caminho):
    """(mínimo, máximo) do STL binário."""
    triangulos = malha.ler_stl_binario(caminho)
    if not triangulos:
        raise ErroEspacial(f"{caminho} não tem triângulos")
    xs = [v[0] for t in triangulos for v in t]
    ys = [v[1] for t in triangulos for v in t]
    zs = [v[2] for t in triangulos for v in t]
    return (min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))


class Motor:
    """Mede volumes de interseção pelo OpenSCAD. `executar(argumentos) -> (codigo, texto)` é injetado."""

    def __init__(self, executar, tolerancia_mm3=1.0, pasta=None):
        if tolerancia_mm3 < 0:
            raise ErroConfiguracao("tolerância de interseção não pode ser negativa")
        self.executar = executar
        self.tolerancia = tolerancia_mm3
        self._pasta = Path(pasta) if pasta else Path(tempfile.mkdtemp(prefix="espacial_"))
        self._n = 0
        self.execucoes = 0

    def volume(self, cena):
        """Volume (mm3) do sólido descrito pela cena. Levanta ErroEspacial se algo der errado."""
        self._n += 1
        scad = self._pasta / f"cena_{self._n}.scad"
        stl = self._pasta / f"cena_{self._n}.stl"
        scad.write_text(cena, encoding="utf-8")
        self.execucoes += 1
        codigo, texto = self.executar(["--backend=manifold", "--export-format", "binstl", "-o", str(stl), str(scad)])
        ruins = [l.strip() for l in texto.splitlines() if l.strip().startswith(("ERROR", "WARNING"))]
        if ruins:
            raise ErroEspacial("o OpenSCAD avisou ou falhou na cena; a verificação não vale: " + " | ".join(ruins[:3]))
        if "top level object is empty" in texto:
            return 0.0                                  # única forma aceita de "sem colisão"
        if codigo != 0:
            raise ErroEspacial(f"o OpenSCAD retornou {codigo} sem explicação: {texto.strip()[-200:]}")
        if not stl.exists():
            raise ErroEspacial("o OpenSCAD não gerou arquivo e não disse que o resultado é vazio")
        try:
            return malha.volume_de_triangulos(malha.ler_stl_binario(stl))
        except malha.ErroMalha as erro:
            raise ErroEspacial(f"STL da cena ilegível: {erro}") from erro

    def toca(self, cena):
        return self.volume(cena) > self.tolerancia

    def autoteste(self, peca):
        """Sentinela: a interseção da peça com ela mesma tem de ter volume. Se der zero, o motor está cego."""
        v = self.volume(cena_interseccao(peca, peca, ["translate([0,0,0])"]))
        if v <= self.tolerancia:
            raise ErroEspacial(f"autoteste falhou: a peça {peca} contra ela mesma deu {v:g} mm3; a verificação está cega")
        return v


def volume_interseccao(motor, a, b):
    return motor.volume(cena_interseccao(a, b, ["translate([0,0,0])"]))


def distancia_livre(motor, peca, componente, direcao, limite_mm, passo_mm):
    """Quanto o componente anda em `direcao` sem tocar a peça. None = livre até o limite; 0.0 = já está tocando."""
    if direcao not in DIRECOES:
        raise ErroConfiguracao(f"direção desconhecida: {direcao}")
    if passo_mm <= 0 or limite_mm <= 0:
        raise ErroConfiguracao("passo e limite devem ser positivos")
    n = max(1, math.ceil(limite_mm / passo_mm))
    if motor.toca(cena_interseccao(peca, componente, [t_translacao(direcao, 0)])):
        return 0.0

    def colide(k):
        return motor.toca(cena_interseccao(peca, componente, [t_translacao(direcao, i * passo_mm) for i in range(k + 1)]))

    primeiro = primeira_colisao(colide, n)
    return None if primeiro is None else (primeiro - 1) * passo_mm


def basculamento_livre(motor, peca, componente, modo, graus_max, passo_graus=1.0):
    """True se o componente levanta o lado `modo` até `graus_max` sem tocar a peça (ou seja, escapa por tombamento)."""
    if graus_max <= 0 or passo_graus <= 0:
        raise ErroConfiguracao("graus e passo devem ser positivos")
    caixa = caixa_do_stl(componente)
    n = max(1, math.ceil(graus_max / passo_graus))
    cena = cena_interseccao(peca, componente, [t_basculamento(modo, min(i * passo_graus, graus_max), caixa)
                                                for i in range(1, n + 1)])
    return not motor.toca(cena)


def volume_na_zona(motor, peca, referencia, caixa_local):
    """Interseção da peça com uma zona dada relativa ao canto mínimo do componente de referência."""
    (x0, y0, z0), _ = caixa_do_stl(referencia)
    ax, ay, az, bx, by, bz = caixa_local
    cubo = (f"translate([{_num(x0 + ax)},{_num(y0 + ay)},{_num(z0 + az)}]) "
            f"cube([{_num(bx - ax)},{_num(by - ay)},{_num(bz - az)}]);")
    return motor.volume(f'intersection() {{\n    import("{_scad_path(peca)}");\n    {cubo}\n}}\n')


# ---------------------------------------------------------------------------------------------------------------
# Execução dos requisitos de um modelo
# ---------------------------------------------------------------------------------------------------------------

def _parte(partes, nome, req_id):
    if nome not in partes:
        raise ErroEspacial(f"a parte '{nome}' exigida pelo requisito {req_id} não foi gerada; liste-a em "
                           "params/<modelo>.esperado.json (as maquetes entram com \"imprimivel\": false)")
    return partes[nome]


def _direcoes(valor):
    lista = [valor] if isinstance(valor, str) else list(valor)
    invalidas = [d for d in lista if d not in DIRECOES]
    if invalidas:
        raise ErroConfiguracao(f"direções inválidas: {', '.join(invalidas)}")
    return lista


def executar_verificacao(req, partes, motor, catalogo, passo_maximo_mm, passo_maximo_graus):
    """Executa a verificação automática de um requisito e devolve Resultado. Não captura ErroEspacial."""
    v = req["verificacao"]
    tipo = v["tipo"]
    if tipo == "empilhamento":
        return avaliar_empilhamento(v["cadeia"], v["folga_minima_mm"])
    if tipo == "interferencia":
        return avaliar_interferencia(volume_interseccao(motor, _parte(partes, v["a"], req["id"]),
                                                         _parte(partes, v["b"], req["id"])), v["maximo_mm3"])
    peca = _parte(partes, v["peca"], req["id"])
    motor.autoteste(peca)
    if tipo == "folga_minima":
        comp = _parte(partes, v["componente"], req["id"])
        passo = v.get("passo_mm", passo_maximo_mm)
        if passo > passo_maximo_mm:
            raise ErroConfiguracao(f"{req['id']}: passo_mm {passo:g} acima do máximo {passo_maximo_mm:g} (risco de atravessar paredes)")
        limite = v.get("limite_mm", max(v["minimo_mm"] * 4, 5))
        return avaliar_folga({d: distancia_livre(motor, peca, comp, d, limite, passo) for d in _direcoes(v["direcao"])},
                             v["minimo_mm"])
    if tipo == "retencao":
        comp = _parte(partes, v["componente"], req["id"])
        passo = v["passo_mm"]
        if passo > passo_maximo_mm:
            raise ErroConfiguracao(f"{req['id']}: passo_mm {passo:g} acima do máximo {passo_maximo_mm:g} (risco de atravessar paredes)")
        graus = v.get("basculamento_graus", 15)
        modos = {d: distancia_livre(motor, peca, comp, d, v["limite_mm"], passo) for d in DIRECOES}
        for b in BASCULAMENTOS:
            modos[b] = True if basculamento_livre(motor, peca, comp, b, graus, min(1.0, passo_maximo_graus)) else False
        return avaliar_retencao(modos, v["modos_livres_permitidos"])
    if tipo == "zona_livre":
        ref = _parte(partes, v["referencia"], req["id"])
        zonas = v["zonas"]
        if isinstance(zonas, str) and zonas.startswith("catalogo:"):
            comp = (catalogo or {}).get(zonas.split(":", 1)[1])
            if comp is None:
                raise ErroEspacial(f"{req['id']}: componente {zonas!r} não existe no catálogo")
            zonas = [{"nome": n, **z} for n, z in comp.get("zonas_livres", {}).items()]
        pendentes = [z["nome"] for z in zonas if z.get("estado", "definida") == "pendente"]
        volumes = {z["nome"]: volume_na_zona(motor, peca, ref, z["caixa"]) for z in zonas if z.get("estado", "definida") != "pendente"}
        if pendentes:
            return Resultado(None, "zonas sem posição definida (pendentes): " + ", ".join(pendentes)
                             + ("; as definidas: " + avaliar_zonas(volumes, motor.tolerancia).mensagem if volumes else ""))
        return avaliar_zonas(volumes, motor.tolerancia)
    raise ErroConfiguracao(f"tipo de verificação sem implementação: {tipo}")


def verificar_requisitos(requisitos, partes, motor, catalogo=None, passo_maximo_mm=1.0, passo_maximo_graus=1.0):
    """Devolve, por requisito: {id, metodo, estado, mensagem}. estado em verificado, reprovado, pendente ou erro.

    Requisitos automáticos (metodo 'analise') são medidos. Os demais refletem o 'estado_manual' do arquivo.
    'erro' = a medição não pôde ser feita com segurança; conta como falha do ciclo.
    """
    saida = []
    for req in requisitos:
        base = {"id": req["id"], "metodo": req["metodo"]}
        if req["metodo"] != "analise":
            estado = req.get("estado_manual", "pendente")
            saida.append({**base, "estado": estado,
                          "mensagem": req.get("evidencia") or f"depende de {req['metodo']}: {req['criterio']}"})
            continue
        try:
            r = executar_verificacao(req, partes, motor, catalogo, passo_maximo_mm, passo_maximo_graus)
        except (ErroEspacial, ErroConfiguracao) as erro:
            saida.append({**base, "estado": "erro", "mensagem": str(erro)})
            continue
        estado = "pendente" if r.ok is None else ("verificado" if r.ok else "reprovado")
        saida.append({**base, "estado": estado, "mensagem": r.mensagem})
    return saida


def falhas_dos_requisitos(resultados):
    """Mensagens de falha (reprovado ou erro) para o ciclo."""
    return [f"[{r['id']}] {r['mensagem']}" for r in resultados if r["estado"] in ("reprovado", "erro")]
