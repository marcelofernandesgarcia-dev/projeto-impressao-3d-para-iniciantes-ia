// Chaveiro do robozinho em silhueta gráfica sobre placa em forma de escudo, PRETO e BRANCO por pausa de camada (26/09/2026).
// Uma peça só: base preta (camadas de baixo) + relevo branco (moldura em filete e robô, camadas de cima). Imprime deitada, sem suporte.
// A cor muda numa pausa de camada na altura da base (altura_base): imprime-se o preto até lá e troca-se o filamento para o branco.
// A viseira e os pneus ficam vazados no branco e mostram o preto; olhos e sorriso são relevos brancos sobre a viseira.
// A arte do robô vem de assets/svg/chaveiro_robozinho_pl2_branco.svg (scripts/silhueta_svg.py --placa 44 50 35 22 42 --linhas), no enquadramento do
// escudo (44 x 50 mm, Y para baixo no SVG). Uso pessoal; origem da imagem a confirmar; proporções ESTIMADAS sem escala.
// Partes: "peca" (a impressão inteira), "preto" e "branco" (só para conferência de volume e interferência).
// Uso: python scripts/ciclo.py chaveiro_robozinho_placa_v2
include <../lib/padroes.scad>

parte = "peca";
svg_robo = "../assets/svg/chaveiro_robozinho_pl2_branco.svg";
altura_quadro = 50;          // mm, altura do enquadramento do SVG e altura total da peça (com a aba da argola)
altura_base = 2.4;           // mm, preto (12 camadas de 0,2 mm); a pausa de camada fica logo acima
altura_relevo = 1.2;         // mm, branco (6 camadas de 0,2 mm)
filete_recuo = 2.0;          // mm, da borda do escudo até o filete
filete_largura = 1.2;        // mm, largura do filete (parede mínima)
argola_x = 22;               // mm, centro da aba no eixo X (meio do escudo)
argola_y_do_topo = 4.5;      // mm, centro da argola a partir do topo do enquadramento
argola_diam_externo = 9;     // mm
argola_diam_furo = 4.5;      // mm
// Escudo (X, Y para baixo a partir do topo do enquadramento): topo reto com cantos chanfrados, lados retos e fundo em ponta suave.
escudo_pts = [[4, 7], [40, 7], [44, 11], [44, 42], [22, 50], [0, 42], [0, 11]];

assert(parte == "peca" || parte == "preto" || parte == "branco", str("parte inválida: ", parte));
assert(altura_base >= camada_cor_minima && altura_relevo >= camada_cor_minima, "camada abaixo do mínimo de camada de cor");
assert(filete_largura >= parede_minima, "filete mais fino que a parede mínima");
assert((argola_diam_externo - argola_diam_furo) / 2 >= parede_minima, "parede da argola menor que o mínimo");

module para_scad(pts) { polygon([for (p = pts) [p[0], altura_quadro - p[1]]]); }
module escudo() { para_scad(escudo_pts); }

module aba_argola() {
    translate([argola_x, altura_quadro - argola_y_do_topo]) circle(d = argola_diam_externo);
}

module base_2d() {
    difference() {
        union() { escudo(); aba_argola(); }
        translate([argola_x, altura_quadro - argola_y_do_topo]) circle(d = argola_diam_furo);
    }
}

module filete_2d() {
    difference() {
        offset(delta = -filete_recuo) escudo();
        offset(delta = -(filete_recuo + filete_largura)) escudo();
    }
}

module relevo_2d() { union() { filete_2d(); import(svg_robo); } }

module preto() { linear_extrude(altura_base) base_2d(); }
module branco() { translate([0, 0, altura_base]) linear_extrude(altura_relevo) relevo_2d(); }

if (parte == "preto") preto();
else if (parte == "branco") branco();
else { preto(); branco(); }
