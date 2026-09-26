// Furos para peças FDM. Convenção do projeto (ver skill openscad-parametrico, "abordagem do escultor"): estes módulos
// são para SUBTRAIR (dentro de difference()) DEPOIS que o corpo sólido está completo.
// `extra` (padrão 1 mm, valor já testado em 24/09/2026; o texto do usuário sugere 0,01) prolonga o corte para fora das duas
// faces, para nunca haver faces coincidentes. Ver docs em idiomas-testados.md.
include <padroes.scad>

// Furo em gota: círculo de diâmetro d com a ponta a 45° para +z. Com o eixo na HORIZONTAL (ao longo de +y, de y = 0 a y = h)
// e a ponta para cima, o topo do furo imprime sem suporte (regra dos 45°). Para furos horizontais acima de 3 mm, que tendem a
// ceder no topo (informado pelo usuário, pesquisa de 26/09/2026). Some a folga ao diâmetro: furo_gota(d = parafuso + folga_do_tipo("close"), ...).
module furo_gota(d, h, extra = 1) {
    assert(d > 0, "diâmetro do furo deve ser positivo");
    assert(h > 0, "comprimento do furo deve ser positivo");
    assert(extra >= 0, "extra não pode ser negativo");
    translate([0, h + extra, 0]) rotate([90, 0, 0]) linear_extrude(h + 2 * extra)
        hull() {
            circle(d = d);
            translate([0, d / 2 * sqrt(2)]) square(0.01, center = true);
        }
}
