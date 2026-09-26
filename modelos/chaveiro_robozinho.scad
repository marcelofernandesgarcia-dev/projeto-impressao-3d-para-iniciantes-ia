// Chaveiro do robozinho em relevo, uma cor (teste de 26/09/2026). Uso pessoal; origem da imagem a confirmar.
// Contorno e degraus vêm de assets/svg/chaveiro_robozinho_camada_*.svg, gerados por scripts/silhueta_svg.py a partir
// da imagem de referência arquivada no cofre. Proporções ESTIMADAS sem escala, a confirmar pelo autor.
// Peça única, imprime deitada (costas na mesa), sem suporte: cada camada está contida na de baixo.
// Partes: "peca" (a que vai para a mesa).
// Uso: python scripts/ciclo.py chaveiro_robozinho
use <../lib/arte_extrudada.scad>
use <../lib/argola.scad>
include <../lib/padroes.scad>

parte = "peca";
svg_camada_1 = "../assets/svg/chaveiro_robozinho_camada_1.svg";   // silhueta (base)
svg_camada_2 = "../assets/svg/chaveiro_robozinho_camada_2.svg";   // tudo, menos a viseira; olhos e sorriso
svg_camada_3 = "../assets/svg/chaveiro_robozinho_camada_3.svg";   // barba, gravata, fones e pneus
altura_camada_1 = 3.0;                                             // mm (a argola tem a mesma espessura)
altura_camada_2 = 1.0;                                             // mm
altura_camada_3 = 1.0;                                             // mm
altura_total_quadro = 51.5;                                        // mm, altura do enquadramento dos SVGs (peça de 50 mm com folga embaixo)
// Posição do centro da argola no enquadramento (assets/svg/chaveiro_robozinho_enquadramento.json), Y medido a partir do topo.
argola_x = 25.48;
argola_y_do_topo = 5.0;
argola_diam_externo = 10;                                          // mm
argola_diam_furo = 5;                                              // mm

assert(parte == "peca", str("parte inválida: ", parte));
assert(altura_camada_2 >= camada_cor_minima && altura_camada_3 >= camada_cor_minima,
       "camadas de relevo abaixo do mínimo de camada de cor");

alturas = [altura_camada_1, altura_camada_2, altura_camada_3];

union() {
    arte_empilhada([svg_camada_1, svg_camada_2, svg_camada_3], alturas);
    // Argola na espessura da base; encosta e se funde ao topo da cabeça.
    translate([argola_x, altura_total_quadro - argola_y_do_topo, 0])
        argola_chaveiro(argola_diam_externo, argola_diam_furo, altura_camada_1);
}
