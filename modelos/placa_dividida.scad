// Placa comprida dividida em duas metades (A e B) unidas por meia-junta com pinos e soquetes.
// Cada metade cabe no volume do A1 mini (180 mm) mesmo com a placa montada maior que isso.
// Impressão sem suporte: A imprime como modelada (pinos para cima); B é virada 180 graus (imprimir = true),
// assim sua aba fica sobre a mesa e os soquetes abrem para cima.
// Folga do encaixe e da junta: PROVISÓRIAS, validar com impressão real.
use <../lib/encaixe.scad>
include <../lib/padroes.scad>

// ---------- Parâmetros (mm) ----------
parte = "montado";          // "A", "B" ou "montado"
comprimento_total = 300;    // comprimento da placa montada (X)
largura = 50;               // Y
espessura = 8;              // Z (a meia-junta usa metade da espessura)
comprimento_aba = 24;       // comprimento da meia-junta ao longo de X
n_pinos = 2;                // pinos distribuídos ao longo de Y
diam_pino = 5;
altura_pino = 2.5;
chanfro_pino = 0.6;
imprimir = true;            // vira a peça B para imprimir sem suporte (não afeta "montado")

// ---------- Derivados e verificações ----------
corte = comprimento_total / 2;
meia = espessura / 2;
profundidade_soquete = altura_pino + folga_encaixe;
assert(parte == "A" || parte == "B" || parte == "montado", str("parte inválida: ", parte));
assert(corte + comprimento_aba <= 180, "metade A excede o volume do A1 mini (180 mm)");
assert(comprimento_total - corte <= 180, "metade B excede o volume do A1 mini (180 mm)");
assert(comprimento_aba >= diam_pino + folga_encaixe + 2 * parede_minima, "aba curta demais para o pino");
assert(largura / n_pinos >= diam_pino + folga_encaixe + 2 * parede_minima, "pinos muito próximos entre si ou da borda");
assert(meia - profundidade_soquete >= parede_minima,
       str("fundo do soquete (", meia - profundidade_soquete, " mm) menor que a parede mínima (", parede_minima, " mm)"));
assert(altura_pino <= meia, "pino não pode ser mais alto que a meia espessura");

function posicoes_y() = [for (i = [0 : n_pinos - 1]) largura * (i + 0.5) / n_pinos];

module metade_a() {
    cube([corte, largura, espessura]);
    translate([corte, 0, 0]) cube([comprimento_aba, largura, meia]);
    for (y = posicoes_y()) translate([corte + comprimento_aba / 2, y, meia])
        pino(diam_pino, altura_pino, chanfro_pino);
}

module metade_b() {
    difference() {
        union() {
            translate([corte + comprimento_aba, 0, 0])
                cube([comprimento_total - corte - comprimento_aba, largura, espessura]);
            translate([corte, 0, meia]) cube([comprimento_aba, largura, meia]);
        }
        for (y = posicoes_y()) translate([corte + comprimento_aba / 2, y, meia])
            soquete(diam_pino, profundidade_soquete, folga_encaixe, chanfro_pino);
    }
}

if (parte == "A") metade_a();
else if (parte == "B") {
    if (imprimir) translate([0, largura, espessura]) rotate([180, 0, 0]) metade_b();
    else metade_b();
} else {
    metade_a();
    metade_b();
}
