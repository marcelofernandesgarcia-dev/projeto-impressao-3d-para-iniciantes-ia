// Peça de calibração de folga: duas placas para descobrir, com a impressora real, qual folga faz um pino
// de 5 mm entrar no furo sem ficar frouxo. Imprimir as duas, testar cada par e anotar o menor valor que
// encaixa com leve pressão. Esse valor substitui `folga_encaixe` (provisório) em lib/padroes.scad e
// config/projeto.json.
//
// A folga é POR LADO: o furo tem diâmetro = pino + 2 x folga. A faixa (0,05 a 0,30 mm) cobre os valores
// citados em vídeos de referência (0,1 a 0,2 mm por lado); NÃO é dado do fabricante.
//
// REGRA: use folga no modelo OU compensação do fatiador (XY hole/contour compensation), nunca as duas ao
// mesmo tempo, senão a folga é aplicada em dobro. Para testar a compensação do fatiador em vez da folga
// geométrica, gere com folga_no_modelo = false (furos exatos, rótulos mantidos) e varie a compensação
// no fatiador em cada cópia impressa.
//
// Ambas as placas imprimem deitadas, sem suporte. Uso: python scripts/ciclo.py calibracao_folga
use <../lib/encaixe.scad>
use <../lib/texto.scad>
include <../lib/padroes.scad>

// ---------- Parâmetros (mm) ----------
parte = "soquetes";                          // "soquetes" (placa com furos) ou "pinos" (placa com pinos)
folgas_por_lado = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30];
folga_no_modelo = true;                      // false: furos exatos (para calibrar a compensação do fatiador)
diam_pino = 5;
altura_pino = 4;                             // quanto o pino sobressai da placa
chanfro_pino = 0.5;
chanfro_soquete = 0.4;                       // chanfro na entrada do furo (0 = sem chanfro)
espessura_placa = 4;
passo = 14;                                  // distância entre centros de furos vizinhos
margem = 6;                                  // sobra nas extremidades em X
largura_placa = 26;                          // Y
tamanho_texto = 4;
altura_texto = 0.6;                          // relevo dos rótulos
rotulos = true;                              // false só para medir volume em testes

// ---------- Derivados e verificações ----------
n = len(folgas_por_lado);
comprimento_placa = 2 * margem + (n - 1) * passo;
maior_folga = n > 0 ? max(folgas_por_lado) : 0;      // lista vazia é barrada pelo assert abaixo
diam_maior_furo = diam_pino + 2 * maior_folga;
y_furo = largura_placa - margem - diam_maior_furo / 2;
y_rotulo = margem - 1;
assert(n >= 1, "informe ao menos uma folga");
assert(min(folgas_por_lado) >= 0, "folga não pode ser negativa");
assert(parte == "soquetes" || parte == "pinos", str("parte inválida: ", parte));
assert(passo - diam_maior_furo >= parede_minima,
       str("parede entre furos (", passo - diam_maior_furo, " mm) menor que o mínimo (", parede_minima, " mm)"));
assert(comprimento_placa <= 180 && largura_placa <= 180, "placa excede o volume do A1 mini (180 mm)");
assert(y_furo - diam_maior_furo / 2 >= tamanho_texto + 2 * altura_texto,
       "largura da placa não comporta furo e rótulo; aumente largura_placa");
assert(espessura_placa >= parede_minima, "placa fina demais");

function x_do_par(i) = margem + i * passo;
function folga_do_furo(i) = folga_no_modelo ? folgas_por_lado[i] : 0;

module base() { cube([comprimento_placa, largura_placa, espessura_placa]); }

module rotulos_da_placa() {
    if (rotulos)
        for (i = [0 : n - 1])
            translate([x_do_par(i), y_rotulo, espessura_placa])
                texto_relevo(str(folgas_por_lado[i]), tamanho_texto, altura_texto, fonte_padrao);
}

module placa_de_soquetes() {
    difference() {
        base();
        // Espelhado em z: a entrada chanfrada fica na face de cima (onde o pino entra) e o corte
        // atravessa a placa toda, saindo 0,01 mm por baixo e por cima para evitar faces coincidentes.
        for (i = [0 : n - 1])
            translate([x_do_par(i), y_furo, espessura_placa])
                mirror([0, 0, 1])
                    soquete(diam_pino, espessura_placa + 0.01, 2 * folga_do_furo(i), chanfro_soquete);
    }
    rotulos_da_placa();
}

module placa_de_pinos() {
    base();
    for (i = [0 : n - 1])
        translate([x_do_par(i), y_furo, espessura_placa])
            pino(diam_pino, altura_pino, chanfro_pino);
    rotulos_da_placa();
}

if (parte == "soquetes") placa_de_soquetes();
else placa_de_pinos();
