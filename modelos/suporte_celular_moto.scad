// Berço de celular para moto (caso-piloto da skill openscad-parametrico).
// Medidas do celular: Samsung Galaxy A57 sem capa, INFORMADAS PELO USUÁRIO em 24/09/2026 (161,5 x 76,8 x 6,9 mm).
// Origem não conferida com paquímetro no aparelho: conferir antes de imprimir. Variantes com capa em params/ (estimativas).
// A fixação na moto (guidão) NÃO está projetada: a placa tem furos e ranhuras de cinta apenas como ponto de partida.
// Não verificado: vibração, calor, sol e segurança de uso em moto. Peça de teste, sem impressão real.
// Impressora de referência: Bambu Lab A1 mini (180 x 180 x 180 mm). Impressão: placa deitada, paredes para cima.
// Uso: openscad.com -D parte="tudo" -o stl/suporte_celular_moto.stl modelos/suporte_celular_moto.scad
include <../lib/padroes.scad>   // parede_minima, folga_furo, $fn

/* [Peça] */
parte = "tudo";               // "tudo" (imprimível) ou "conferencia" (tudo + maquete do celular, só para olhar)
comprimento_berco = 110;      // mm, dimensão em Y do berço (o celular pode ser maior que o berço)
espessura_placa = 3;          // mm, placa de fundo
parede = 2.4;                 // mm, paredes laterais e batente inferior (mínimo do projeto: 1,2 mm)
altura_parede = 6;            // mm, altura das paredes acima da placa

/* [Celular: Galaxy A57 sem capa, informado; conferir no aparelho] */
cel_largura = 76.8;           // mm, informado pelo usuário, conferir no aparelho
cel_altura = 161.5;           // mm, informado pelo usuário, conferir no aparelho
cel_espessura = 6.9;          // mm, informado pelo usuário (sem a saliência da câmera), conferir
folga_celular = 1;            // mm por lado, PROVISÓRIO: sem teste de encaixe impresso
raio_celular = 8;             // mm, raio dos cantos da maquete

/* [Fixação: PROVISÓRIA] */
diam_parafuso = 5;            // mm, PROVISÓRIO: M5, conferir com o parafuso real
distancia_furos = 30;         // mm, entre centros dos dois furos, PROVISÓRIO
ranhura_cinta_comp = 30;      // mm, comprimento da ranhura de cinta (velcro), PROVISÓRIO
ranhura_cinta_larg = 3.5;     // mm, largura da ranhura, PROVISÓRIO
ranhura_cinta_y = [25, 85];   // mm, posição Y das ranhuras, PROVISÓRIO

/* [Hidden] */
largura_interna = cel_largura + 2 * folga_celular;   // mm
largura_total = largura_interna + 2 * parede;        // mm
diam_furo = diam_parafuso + folga_furo;              // mm

assert(parte == "tudo" || parte == "conferencia", str("parte inválida: ", parte));
assert(parede >= parede_minima, str("parede ", parede, " mm menor que o mínimo ", parede_minima, " mm"));
assert(largura_total <= 180 && comprimento_berco <= 180, "Excede o volume do A1 mini");
assert(distancia_furos / 2 + diam_furo / 2 < largura_total / 2 - parede, "Furos batem nas paredes laterais");
assert(ranhura_cinta_comp < largura_interna, "Ranhura da cinta maior que o vão interno");

// Maquete do celular real: só para conferir folga e alinhamento. Nunca entra na peça impressa.
module maquete_celular() {
    translate([parede + folga_celular, parede, espessura_placa])
        linear_extrude(cel_espessura)
            offset(r = raio_celular) offset(delta = -raio_celular)
                square([cel_largura, cel_altura]);
}

module berco() {
    difference() {
        union() {
            cube([largura_total, comprimento_berco, espessura_placa]);                        // placa
            cube([parede, comprimento_berco, espessura_placa + altura_parede]);               // parede esquerda
            translate([largura_total - parede, 0, 0])
                cube([parede, comprimento_berco, espessura_placa + altura_parede]);           // parede direita
            cube([largura_total, parede, espessura_placa + altura_parede]);                   // batente inferior
        }
        // furos de fixação (corte começa 1 mm abaixo da face e sobra 1 mm acima)
        for (dx = [-1, 1])
            translate([largura_total / 2 + dx * distancia_furos / 2, comprimento_berco / 2, -1])
                cylinder(d = diam_furo, h = espessura_placa + 2);
        // ranhuras de cinta
        for (y = ranhura_cinta_y)
            translate([(largura_total - ranhura_cinta_comp) / 2, y - ranhura_cinta_larg / 2, -1])
                cube([ranhura_cinta_comp, ranhura_cinta_larg, espessura_placa + 2]);
    }
}

berco();
if (parte == "conferencia") %maquete_celular();
