// __NOME__: modelo paramétrico (esqueleto da skill openscad-parametrico).
// Impressora de referência: Bambu Lab A1 mini (180 x 180 x 180 mm).
// Uso: openscad.com -D parte="tudo" -o stl/__NOME__.stl modelos/__NOME__.scad
include <../lib/padroes.scad>   // parede_minima, folga_furo, folga_encaixe, $fn

/* [Peça] */
parte = "tudo";          // "tudo" (imprimível) ou "conferencia" (tudo + maquete, só para olhar)
comprimento = __X__;     // mm, dimensão em X
largura = __Y__;         // mm, dimensão em Y
altura = __Z__;          // mm, dimensão em Z
diam_furo_nominal = 4;   // mm, PROVISÓRIO: conferir com o parafuso real

/* [Hidden] */
diam_furo = diam_furo_nominal + folga_furo;   // mm, furo com folga (provisória)

assert(parte == "tudo" || parte == "conferencia", str("parte inválida: ", parte));
assert(comprimento <= 180 && largura <= 180 && altura <= 180, "Excede o volume do A1 mini; dividir em módulos");
assert(comprimento > 2 * parede_minima && largura > 2 * parede_minima, "Menor que duas paredes mínimas");

// Maquete do componente real: medidas do objeto (mm). Nunca entra na peça impressa.
module maquete_componente() {
    color("gray", 0.4) cube([comprimento * 0.5, largura * 0.5, altura * 0.5]);   // TROCAR pelas medidas reais
}

module corpo() {
    difference() {
        cube([comprimento, largura, altura]);
        // corte que começa 1 mm abaixo da face e sobra 2 mm acima (evita face coincidente)
        translate([comprimento / 2, largura / 2, -1]) cylinder(d = diam_furo, h = altura + 2);
    }
}

corpo();
if (parte == "conferencia") %translate([comprimento / 4, largura / 4, altura]) maquete_componente();
