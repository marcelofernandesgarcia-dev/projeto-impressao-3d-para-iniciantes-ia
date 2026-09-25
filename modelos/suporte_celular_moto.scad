// Berço de celular para moto + apoio no guidão (caso-piloto da skill openscad-parametrico).
// Celular: Samsung Galaxy A57 com capa ROBUSTA (167,5 x 82,8 x 12,9 mm), medidas INFORMADAS PELO USUÁRIO em 24/09/2026
// (a tabela da capa é estimativa; sem capa: 161,5 x 76,8 x 6,9 mm; a câmera pode somar 1,5 a 2,5 mm). Conferir no aparelho.
// Guidão: 22 mm de diâmetro (ajustado em teste; antes 45 mm) e cinta de 25 mm, informados pelo usuário; suporte AO LADO da manopla. Conferir com paquímetro.
// Fixação: a cinta do guidão passa pelas duas ranhuras centrais, contorna o guidão por trás e fecha sobre a placa,
// entre o celular e a placa (o celular apoia sobre a cinta: limitação a resolver). A cinta do celular usa as ranhuras das pontas.
// Não verificado: impressão real, vibração, calor, sol e segurança de uso em moto. Peça de teste.
// Impressora de referência: Bambu Lab A1 mini (180 x 180 x 180 mm). Impressão: berço deitado (paredes para cima);
// apoio com o canal para cima (sem suporte). Partes: "berco", "apoio", "tudo" (as duas na mesa), "conferencia" (montado, só para olhar),
// "maquete_celular" e "maquete_guidao" (os componentes reais, sem %, para a verificação espacial; nunca vão à impressora).
// Uso: openscad.com -D parte="berco" -o stl/suporte_celular_moto.stl modelos/suporte_celular_moto.scad
include <../lib/padroes.scad>   // parede_minima, $fn

/* [Peça] */
parte = "berco";              // "berco", "apoio", "tudo", "conferencia", "maquete_celular" ou "maquete_guidao"
comprimento_berco = 130;      // mm, dimensão em Y do berço (o celular é maior que o berço)
espessura_placa = 3;          // mm, placa de fundo
parede = 2.4;                 // mm, paredes laterais e batente inferior (mínimo do projeto: 1,2 mm)
altura_parede = 6;            // mm, altura das paredes acima da placa

/* [Celular: Galaxy A57 com capa robusta, informado; conferir no aparelho] */
cel_largura = 82.8;           // mm, informado (estimativa da capa)
cel_altura = 167.5;           // mm, informado (estimativa da capa)
cel_espessura = 12.9;         // mm, informado, sem a saliência da câmera
folga_celular = 1;            // mm por lado, PROVISÓRIO: sem teste de encaixe impresso
raio_celular = 8;             // mm, raio dos cantos da maquete

/* [Guidão e cinta: informados; conferir] */
diam_guidao = 22;             // mm, ajustado pelo usuário em 24/09/2026 (teste; antes 45 mm)
folga_guidao = 1;             // mm no diâmetro do canal, PROVISÓRIO
largura_cinta = 25;           // mm, informado pelo usuário
folga_cinta = 2;              // mm no comprimento da ranhura, PROVISÓRIO
ranhura_larg = 3.5;           // mm, espessura da cinta com folga, PROVISÓRIO
ranhura_celular_y = [12, 118];// mm, posição Y das ranhuras da cinta do celular, PROVISÓRIO
margem_ranhura_guidao = 10;   // mm entre o canal e a ranhura da cinta do guidão, PROVISÓRIO

/* [Apoio no guidão] */
apoio_largura = 60;           // mm, dimensão em X do apoio
apoio_altura = 14;            // mm, altura do apoio (Z)
apoio_profundidade_canal = 9; // mm, profundidade do canal no apoio
apoio_margem = 8;             // mm de material de cada lado do canal

/* [Hidden] */
largura_interna = cel_largura + 2 * folga_celular;                 // mm
largura_total = largura_interna + 2 * parede;                      // mm
ranhura_comp = largura_cinta + folga_cinta;                        // mm
diam_canal = diam_guidao + folga_guidao;                           // mm
raio_canal = diam_canal / 2;                                       // mm
corda_canal = 2 * sqrt(pow(raio_canal, 2) - pow(raio_canal - apoio_profundidade_canal, 2));   // mm, largura do canal na face
apoio_comprimento = corda_canal + 2 * apoio_margem;                // mm, dimensão em Y do apoio
deslocamento_ranhura_guidao = raio_canal + margem_ranhura_guidao;  // mm a partir do centro do berço
centro_canal_z = apoio_altura + raio_canal - apoio_profundidade_canal;   // mm, no referencial do apoio deitado

assert(parte == "berco" || parte == "apoio" || parte == "tudo" || parte == "conferencia"
       || parte == "maquete_celular" || parte == "maquete_guidao", str("parte inválida: ", parte));
assert(parede >= parede_minima, str("parede ", parede, " mm menor que o mínimo ", parede_minima, " mm"));
assert(largura_total + 6 + apoio_largura <= 180 && comprimento_berco <= 180, "Berço e apoio juntos excedem o volume do A1 mini");
assert(ranhura_comp < largura_interna, "Ranhura da cinta maior que o vão interno");
assert(apoio_largura <= largura_total, "Apoio mais largo que o berço");
assert(apoio_altura - (centro_canal_z - raio_canal) >= parede_minima, "Fundo do canal menor que a parede mínima");
assert(deslocamento_ranhura_guidao - ranhura_larg / 2 > apoio_comprimento / 2, "Ranhura do guidão bate no apoio");
assert(deslocamento_ranhura_guidao + ranhura_larg / 2 < comprimento_berco / 2 - parede, "Ranhura do guidão fora do berço");

// Maquetes dos componentes reais: só para conferir folga e alinhamento. Nunca entram na peça impressa.
module maquete_celular() {
    translate([parede + folga_celular, parede, espessura_placa])
        linear_extrude(cel_espessura)
            offset(r = raio_celular) offset(delta = -raio_celular)
                square([cel_largura, cel_altura]);
}

module maquete_guidao() {
    // eixo em X; centro do guidão no centro do canal, abaixo da placa
    translate([-10, comprimento_berco / 2, -centro_canal_z])
        rotate([0, 90, 0]) cylinder(d = diam_guidao, h = largura_total + 20);
}

module ranhura(y) {
    translate([(largura_total - ranhura_comp) / 2, y - ranhura_larg / 2, -1])
        cube([ranhura_comp, ranhura_larg, espessura_placa + 2]);   // corte de 1 mm abaixo a 1 mm acima da placa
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
        for (y = ranhura_celular_y) ranhura(y);
        for (d = [-1, 1]) ranhura(comprimento_berco / 2 + d * deslocamento_ranhura_guidao);
    }
}

// Apoio deitado: face plana na mesa, canal para cima (sem balanço a suportar).
module apoio() {
    difference() {
        cube([apoio_largura, apoio_comprimento, apoio_altura]);
        translate([-1, apoio_comprimento / 2, centro_canal_z])
            rotate([0, 90, 0]) cylinder(d = diam_canal, h = apoio_largura + 2);
    }
}

module apoio_montado() {   // face plana contra as costas da placa, canal para baixo
    translate([(largura_total - apoio_largura) / 2, (comprimento_berco - apoio_comprimento) / 2, 0])
        mirror([0, 0, 1]) apoio();
}

if (parte == "berco") berco();
else if (parte == "apoio") apoio();
else if (parte == "tudo") { berco(); translate([largura_total + 6, 0, 0]) apoio(); }
else if (parte == "maquete_celular") maquete_celular();
else if (parte == "maquete_guidao") maquete_guidao();
else { berco(); apoio_montado(); %maquete_celular(); %maquete_guidao(); }
