// Encaixe pino-e-soquete para unir peças. Base em z = 0, eixo em +z, centrado em (0, 0).
// O pino tem ponta chanfrada e o soquete tem entrada chanfrada: imprimem sem suporte quando o eixo
// fica na vertical. A folga é diametral (soquete = pino + folga) e é PROVISÓRIA: só a impressão
// real diz se o encaixe fica justo ou frouxo.
include <padroes.scad>

module pino(diam = 5, altura = 2.5, chanfro = 0.6) {
    assert(diam >= 2 * parede_minima,
           str("pino de ", diam, " mm é fino demais (mínimo ", 2 * parede_minima, " mm)"));
    assert(chanfro >= 0 && 2 * chanfro < diam, "chanfro do pino incompatível com o diâmetro");
    assert(altura > chanfro, "altura do pino deve ser maior que o chanfro");
    cylinder(d = diam, h = altura - chanfro);
    translate([0, 0, altura - chanfro]) cylinder(d1 = diam, d2 = diam - 2 * chanfro, h = chanfro);
}

// Volume a subtrair da peça que recebe o pino. `extra` prolonga o corte para fora da face
// (evita superfícies coincidentes); use extra = 0 para medir o volume exato.
module soquete(diam = 5, profundidade = 2.8, folga = folga_encaixe, chanfro = 0.6, extra = 0.01) {
    assert(folga >= 0, "folga não pode ser negativa");
    assert(profundidade > chanfro, "profundidade do soquete deve ser maior que o chanfro");
    d = diam + folga;
    translate([0, 0, -extra]) cylinder(d = d, h = profundidade + extra);
    if (chanfro > 0) cylinder(d1 = d + 2 * chanfro, d2 = d, h = chanfro);
}
