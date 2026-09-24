// Moldura retangular com abertura, aba de apoio e rebaixo (bolso) para o painel.
// Centrada em (0, 0). z = 0 é a FACE FRONTAL (a que fica sobre a mesa ao imprimir); o rebaixo abre
// para cima, portanto a peça imprime sem suporte. O chanfro fica na borda inferior (z = 0).
include <padroes.scad>

module moldura(abertura = [60, 40], apoio = 2, borda = 4, espessura = 5, rebaixo = 2.5,
               raio_canto = 3, chanfro = 0.6) {
    assert(len(abertura) == 2 && abertura[0] > 0 && abertura[1] > 0, "abertura deve ser [largura, altura] positivas");
    assert(apoio >= parede_minima,
           str("apoio (aba que segura o painel) de ", apoio, " mm menor que o mínimo (", parede_minima, " mm)"));
    assert(borda >= parede_minima,
           str("borda de ", borda, " mm menor que o mínimo (", parede_minima, " mm)"));
    assert(rebaixo > 0, "rebaixo deve ser positivo");
    assert(espessura - rebaixo >= parede_minima,
           str("parede frontal (", espessura - rebaixo, " mm) menor que o mínimo (", parede_minima, " mm)"));
    assert(chanfro >= 0 && chanfro < borda, "chanfro deve estar entre 0 e a borda");

    bolso = [abertura[0] + 2 * apoio, abertura[1] + 2 * apoio];
    externo = [bolso[0] + 2 * borda, bolso[1] + 2 * borda];
    assert(raio_canto >= 0 && 2 * raio_canto < min(externo), "raio dos cantos incompatível com o tamanho externo");

    difference() {
        corpo_chanfrado(externo, espessura, raio_canto, chanfro);
        translate([-abertura[0] / 2, -abertura[1] / 2, -0.01]) cube([abertura[0], abertura[1], espessura + 0.02]);
        translate([-bolso[0] / 2, -bolso[1] / 2, espessura - rebaixo]) cube([bolso[0], bolso[1], rebaixo + 0.01]);
    }
}

module forma_2d(dim, raio) {
    offset(r = raio) square([dim[0] - 2 * raio, dim[1] - 2 * raio], center = true);
}

// Prisma com chanfro de 45 graus na borda inferior (z = 0).
module corpo_chanfrado(dim, altura, raio, chanfro) {
    if (chanfro > 0) {
        hull() {
            linear_extrude(0.001) offset(delta = -chanfro) forma_2d(dim, raio);
            translate([0, 0, chanfro]) linear_extrude(altura - chanfro) forma_2d(dim, raio);
        }
    } else {
        linear_extrude(altura) forma_2d(dim, raio);
    }
}
