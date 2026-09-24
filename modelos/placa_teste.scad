// Placa de identificação paramétrica, com texto em relevo e dois furos escareados.
// Impressora de referência: Bambu Lab A1 mini (volume 180 x 180 x 180 mm).
// Uso: openscad.com -D parte="placa" -o stl/placa.stl modelos/placa_teste.scad
// Usa a biblioteca própria: valores comuns em lib/padroes.scad e o texto em lib/texto.scad.
use <../lib/texto.scad>
include <../lib/padroes.scad>   // parede_minima, folga_furo, fonte_padrao, $fn

// ---------- Parâmetros (mm, salvo indicação) ----------
parte = "tudo";                    // "tudo", "placa" ou "texto" (texto separado permite trocar de cor por camada)
comprimento = 150;                 // dimensão em X
largura = 50;                      // dimensão em Y
espessura = 3;                     // altura da placa em Z
raio_canto = 5;                    // raio dos cantos arredondados

texto = "TESTE";                   // texto em relevo
fonte = fonte_padrao;
tamanho_texto = 18;               // altura nominal das letras
altura_relevo = 1;                 // relevo do texto acima da placa

diam_parafuso = 4;                 // parafuso M4
                                   // folga_furo vem de lib/padroes.scad (0,3 mm, provisória)
dist_furo_extremidade = 10;        // distância do centro do furo até a borda menor
diam_cabeca_escareado = 7.5;       // diâmetro da cabeça na face superior (PROVISÓRIO: conferir com o parafuso real)
angulo_escareado = 90;             // ângulo total do cone do escareado

// ---------- Derivados ----------
diam_furo = diam_parafuso + folga_furo;
profundidade_escareado = (diam_cabeca_escareado - diam_furo) / 2 / tan(angulo_escareado / 2);
parede_sob_escareado = espessura - profundidade_escareado;

// Falha a renderização se o escareado deixar menos que a parede mínima.
assert(parede_sob_escareado >= parede_minima,
       str("Parede sob o escareado (", parede_sob_escareado, " mm) menor que o mínimo (", parede_minima, " mm)"));
assert(diam_cabeca_escareado > diam_furo, "Cabeça do escareado deve ser maior que o furo");
assert(parte == "tudo" || parte == "placa" || parte == "texto", str("parte inválida: ", parte));
assert(comprimento <= 180 && largura <= 180, "Peça excede o volume do A1 mini (180 mm); dividir em módulos");

// ---------- Módulos ----------
module furo_escareado(x, y) {
    translate([x, y, 0]) {
        translate([0, 0, -0.01]) cylinder(d = diam_furo, h = espessura + 0.02);
        translate([0, 0, espessura - profundidade_escareado])
            cylinder(d1 = diam_furo, d2 = diam_cabeca_escareado, h = profundidade_escareado + 0.01);
    }
}

module placa() {
    difference() {
        linear_extrude(espessura)
            offset(r = raio_canto)
                translate([raio_canto, raio_canto])
                    square([comprimento - 2 * raio_canto, largura - 2 * raio_canto]);
        furo_escareado(dist_furo_extremidade, largura / 2);
        furo_escareado(comprimento - dist_furo_extremidade, largura / 2);
    }
}

module texto_da_placa() {
    translate([comprimento / 2, largura / 2, espessura])
        texto_relevo(texto, tamanho_texto, altura_relevo, fonte);
}

// ---------- Saída ----------
if (parte == "placa") placa();
else if (parte == "texto") texto_da_placa();
else { placa(); texto_da_placa(); }
