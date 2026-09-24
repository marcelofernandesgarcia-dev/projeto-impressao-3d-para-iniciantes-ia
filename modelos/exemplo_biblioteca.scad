// Exemplos de uso da biblioteca própria (lib/): chaveiro, suporte de chapa em pé e moldura.
// Todos genéricos; nenhum desenho de terceiros. Cada parte imprime sem suporte, como modelada.
use <../lib/argola.scad>
use <../lib/texto.scad>
use <../lib/standee.scad>
use <../lib/moldura.scad>
include <../lib/padroes.scad>

parte = "chaveiro";        // "chaveiro", "suporte" ou "moldura"

// ---------- Chaveiro: placa retangular + argola + texto ----------
placa_x = 60; placa_y = 25; placa_z = 3; placa_raio = 4;
texto_chaveiro = "ABC";
argola_centro_x = -3.5;    // a argola sobrepõe 2,5 mm da placa para soldar bem

module chaveiro() {
    union() {
        linear_extrude(placa_z)
            offset(r = placa_raio)
                translate([placa_raio, placa_raio]) square([placa_x - 2 * placa_raio, placa_y - 2 * placa_raio]);
        translate([argola_centro_x, placa_y / 2, 0]) argola_chaveiro(12, 5, placa_z);
        translate([placa_x / 2, placa_y / 2, placa_z]) texto_relevo(texto_chaveiro, 10, 1);
    }
}

assert(parte == "chaveiro" || parte == "suporte" || parte == "moldura", str("parte inválida: ", parte));

if (parte == "chaveiro") chaveiro();
else if (parte == "suporte") base_standee(espessura_chapa = 3, largura_chapa = 60, largura_base = 70,
                                          profundidade_base = 20, altura_base = 10, ranhura = 6);
else moldura(abertura = [60, 40], apoio = 2, borda = 4, espessura = 5, rebaixo = 2.5);
