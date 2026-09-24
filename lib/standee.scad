// Base para chapa em pé (standee): bloco com ranhura para a chapa. Centrada em (0, 0); base em z = 0.
// A ranhura atravessa apenas parte do bloco (paredes nas pontas seguram a chapa) e abre para cima.
// Estabilidade em uso real ainda NÃO validada.
include <padroes.scad>

module base_standee(espessura_chapa = 3, largura_chapa = 60, largura_base = 70, profundidade_base = 20,
                    altura_base = 10, ranhura = 6, folga = folga_encaixe, chanfro = 1) {
    assert(espessura_chapa > 0 && largura_chapa > 0, "medidas da chapa devem ser positivas");
    assert(folga >= 0, "folga não pode ser negativa");
    larg_ranhura = largura_chapa + folga;      // ao longo de X
    esp_ranhura = espessura_chapa + folga;     // ao longo de Y
    assert(largura_base >= larg_ranhura + 2 * parede_minima,
           str("largura da base (", largura_base, " mm) não deixa parede mínima nas pontas da ranhura"));
    assert(profundidade_base >= esp_ranhura + 2 * parede_minima,
           str("profundidade da base (", profundidade_base, " mm) não deixa parede mínima ao redor da ranhura"));
    assert(ranhura > 0 && altura_base - ranhura >= parede_minima,
           str("fundo sob a ranhura (", altura_base - ranhura, " mm) menor que o mínimo (", parede_minima, " mm)"));
    assert(chanfro >= 0 && chanfro < min(largura_base, profundidade_base) / 2, "chanfro inválido");

    difference() {
        corpo();
        translate([-larg_ranhura / 2, -esp_ranhura / 2, altura_base - ranhura])
            cube([larg_ranhura, esp_ranhura, ranhura + 0.01]);
    }

    module corpo() {
        if (chanfro > 0) {
            hull() {
                translate([-(largura_base - 2 * chanfro) / 2, -(profundidade_base - 2 * chanfro) / 2, 0])
                    cube([largura_base - 2 * chanfro, profundidade_base - 2 * chanfro, 0.001]);
                translate([-largura_base / 2, -profundidade_base / 2, chanfro])
                    cube([largura_base, profundidade_base, altura_base - chanfro]);
            }
        } else {
            translate([-largura_base / 2, -profundidade_base / 2, 0])
                cube([largura_base, profundidade_base, altura_base]);
        }
    }
}
