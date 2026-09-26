// Chaveiro do robozinho em DUAS ETAPAS de impressão, preto e branco, na mesma impressora de uma cor (exercício de 26/09/2026).
// Etapa 1: base PRETA com o contorno da figura em negativo (bolso) e a argola. Etapa 2: figura BRANCA, impressa à parte
// e encaixada no bolso; a viseira e os pneus ficam vazados e mostram o preto do fundo. Olhos e sorriso são peças brancas soltas.
// Contorno e regiões vêm de assets/svg/chaveiro_robozinho_2c_*.svg (scripts/silhueta_svg.py). Uso pessoal; origem da imagem
// a confirmar; proporções ESTIMADAS sem escala.
// Partes: "preto" e "branco" (cada uma em sua impressão, deitada, sem suporte) e "montado" (conferência, não imprime).
// Uso: python scripts/ciclo.py chaveiro_robozinho_duas_cores
use <../lib/argola.scad>
include <../lib/padroes.scad>

parte = "montado";                   // vista de conferência; o ciclo gera cada parte pelo nome
prefixo = "../assets/svg/chaveiro_robozinho_2c_";
altura_preto = 3.0;            // mm, espessura da base preta (e da argola)
profundidade_bolso = 1.8;      // mm, o branco tem esta espessura e fica rente à borda preta
borda_preta = 1.2;             // mm, moldura preta em volta da figura (o contorno escuro da ilustração)
folga_bolso = folga_close;     // mm DIAMETRAL entre a figura e o bolso (tabela do projeto, ainda sem peça impressa)
altura_quadro = 51.5;          // mm, enquadramento dos SVGs (ver chaveiro_robozinho_2c_enquadramento.json)
argola_x = 24.25;
argola_y_do_topo = 5.0;
argola_diam_externo = 10;
argola_diam_furo = 5;

assert(parte == "preto" || parte == "branco" || parte == "montado", str("parte inválida: ", parte));
assert(altura_preto - profundidade_bolso >= parede_minima,
       str("fundo do bolso (", altura_preto - profundidade_bolso, " mm) menor que a parede mínima (", parede_minima, " mm)"));
assert(profundidade_bolso >= camada_cor_minima, "a figura branca é mais fina que a camada mínima");
assert(borda_preta >= parede_minima, "a borda preta é mais fina que a parede mínima");

module svg2d(nome) { import(str(prefixo, nome, ".svg")); }
module silhueta() { svg2d("camada_1"); }

// Figura branca em 2D, pronta no SVG: silhueta sem viseira e sem pneus, barba por cima da viseira, olhos e sorriso
// (sem lascas menores que 1,5 mm2; ver scripts/silhueta_svg.py).
module figura_2d() { svg2d("branco"); }

module preto() {
    difference() {
        union() {
            linear_extrude(altura_preto) offset(delta = borda_preta) silhueta();
            translate([argola_x, altura_quadro - argola_y_do_topo, 0])
                argola_chaveiro(argola_diam_externo, argola_diam_furo, altura_preto);
        }
        translate([0, 0, altura_preto - profundidade_bolso])
            linear_extrude(profundidade_bolso + 0.01) offset(delta = folga_bolso / 2) silhueta();
    }
}

module branco() { linear_extrude(profundidade_bolso) figura_2d(); }

if (parte == "preto") preto();
else if (parte == "branco") branco();
else { preto(); translate([0, 0, altura_preto - profundidade_bolso]) branco(); }
