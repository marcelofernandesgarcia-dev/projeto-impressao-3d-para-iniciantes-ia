// Argola para chaveiro. Centro em (0, 0); base em z = 0. Imprime deitada, sem suporte.
include <padroes.scad>

module argola_chaveiro(diam_externo = 12, diam_furo = 5, espessura = 3) {
    assert(diam_furo > 0, "diâmetro do furo deve ser positivo");
    assert(diam_externo > diam_furo, "diâmetro externo deve ser maior que o do furo");
    parede = (diam_externo - diam_furo) / 2;
    assert(parede >= parede_minima,
           str("parede da argola (", parede, " mm) menor que o mínimo (", parede_minima, " mm)"));
    assert(espessura >= parede_minima,
           str("espessura da argola (", espessura, " mm) menor que o mínimo (", parede_minima, " mm)"));
    difference() {
        cylinder(d = diam_externo, h = espessura);
        translate([0, 0, -0.01]) cylinder(d = diam_furo, h = espessura + 0.02);
    }
}
