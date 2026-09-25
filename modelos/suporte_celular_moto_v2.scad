// Berço de celular para moto, versão 2: garras, trava por parafuso e canal para a cinta do guidão.
// Substitui o rascunho v1 (suporte_celular_moto), que não prendia o celular (ciclo reprovou o requisito R1).
// Celular: Samsung Galaxy A57 com capa ROBUSTA (167,5 x 82,8 x 12,9 mm), medidas INFORMADAS PELO USUÁRIO em 24/09/2026 (capa: estimativa
// de tabela). Guidão: 22 mm (valor de teste informado). Cinta de velcro: 25 mm (informada). Tudo NÃO conferido no objeto real.
// Retenção: garras (cunhas) nas laterais e no batente inferior cobrem a face do celular; a saída pela extremidade aberta é travada por
// um parafuso M4 passante (marcador PROVISÓRIO: conferir o parafuso e a porca reais). Cinta do guidão: ranhuras + canal raso na placa.
// Não verificado: impressão real, flexão e encaixe da capa, vibração, calor, sol e segurança de uso em moto. Peça de teste (C3).
// Impressora de referência: Bambu Lab A1 mini (180 x 180 x 180 mm). Impressão: berço deitado (paredes para cima); apoio com o canal para cima.
// Partes: "berco", "apoio", "tudo" (as duas na mesa), "conferencia" (montado, só para olhar) e, para a verificação espacial e nunca para
// impressão, "maquete_celular", "maquete_guidao", "maquete_pino" e "berco_travado" (berço com o parafuso instalado).
// Uso: openscad.com -D parte="berco" -o stl/suporte_celular_moto_v2.stl modelos/suporte_celular_moto_v2.scad
include <../lib/padroes.scad>   // parede_minima, folga_furo, $fn

/* [Peça] */
parte = "berco";              // "berco", "apoio", "tudo", "conferencia", "maquete_celular", "maquete_guidao", "maquete_pino", "berco_travado"
espessura_placa = 5;          // mm, placa de fundo (2 mm a mais para o canal da cinta), PROVISÓRIO
parede = 2.4;                 // mm, paredes laterais e batente inferior (mínimo do projeto: 1,2 mm)

/* [Celular: Galaxy A57 com capa robusta, informado; conferir no aparelho] */
cel_largura = 82.8;           // mm, informado (estimativa da capa)
cel_altura = 167.5;           // mm, informado (estimativa da capa)
cel_espessura = 12.9;         // mm, informado, sem a saliência da câmera
folga_celular = 1;            // mm por lado e no batente, PROVISÓRIO: sem teste de encaixe impresso
raio_celular = 8;             // mm, raio dos cantos da maquete

/* [Garras: PROVISÓRIAS] */
folga_z = 0.7;                // mm entre a face do celular e a parte de baixo da garra (a folga lateral efetiva na altura da garra é folga_z / garra_inclinacao), PROVISÓRIO
garra_avanco = 3;             // mm que a garra cobre do celular além da folga, PROVISÓRIO
garra_inclinacao = 1.15;      // mm de subida por mm para dentro (41 graus da vertical: imprime sem suporte), PROVISÓRIO

/* [Trava por parafuso: PROVISÓRIA] */
diam_pino = 4;                // mm, parafuso M4 passante (marcador; conferir o parafuso real)
folga_pino = 1;               // mm entre a extremidade do celular e o parafuso, PROVISÓRIO

/* [Guidão e cinta: informados; conferir] */
diam_guidao = 22;             // mm, informado pelo usuário como valor de teste
folga_guidao = 1;             // mm no diâmetro do canal, PROVISÓRIO
largura_cinta = 25;           // mm, informado pelo usuário
folga_cinta = 2;              // mm no comprimento da ranhura e do canal, PROVISÓRIO
ranhura_larg = 3.5;           // mm, espessura da cinta com folga, PROVISÓRIO
margem_ranhura_guidao = 10;   // mm entre o canal do apoio e a ranhura da cinta do guidão, PROVISÓRIO
canal_prof = 2;               // mm, profundidade do canal raso da cinta na face do celular, PROVISÓRIO (espessura da cinta não informada)

/* [Apoio no guidão] */
apoio_largura = 60;           // mm, dimensão em X do apoio
apoio_altura = 14;            // mm, altura do apoio (Z)
apoio_profundidade_canal = 9; // mm, profundidade do canal no apoio
apoio_margem = 8;             // mm de material de cada lado do canal

/* [Hidden] */
largura_interna = cel_largura + 2 * folga_celular;                 // mm
largura_total = largura_interna + 2 * parede;                      // mm
diam_furo_pino = diam_pino + folga_furo;                           // mm
y_cel_ini = parede + folga_celular;                                // mm, início do celular no berço
y_cel_fim = y_cel_ini + cel_altura;                                // mm
y_pino = y_cel_fim + folga_pino + diam_pino / 2;                   // mm, centro do parafuso
comprimento_berco = y_pino + diam_furo_pino / 2 + parede;          // mm, dimensão em Y do berço
z_cel_topo = espessura_placa + cel_espessura;                      // mm, face do celular
z_pino = espessura_placa + cel_espessura / 2;                      // mm, centro do parafuso
z_base_garra = z_cel_topo + folga_z;                               // mm, parte de baixo da garra sobre a borda do celular
ponta_x = folga_celular + garra_avanco;                            // mm, quanto a garra entra a partir da parede
ponta_z = z_base_garra + garra_avanco * garra_inclinacao;          // mm, topo da parede e da garra
z_garra_na_parede = z_base_garra - folga_celular * garra_inclinacao;   // mm, onde a inclinação encontra a parede
ranhura_comp = largura_cinta + folga_cinta;                        // mm
canal_larg = ranhura_comp;                                         // mm
diam_canal = diam_guidao + folga_guidao;                           // mm
raio_canal = diam_canal / 2;                                       // mm
corda_canal = 2 * sqrt(pow(raio_canal, 2) - pow(raio_canal - apoio_profundidade_canal, 2));   // mm
apoio_comprimento = corda_canal + 2 * apoio_margem;                // mm
deslocamento_ranhura_guidao = raio_canal + margem_ranhura_guidao;  // mm a partir do centro do apoio
centro_apoio_y = comprimento_berco / 2;                            // mm, o apoio fica no meio do berço
centro_canal_z = apoio_altura + raio_canal - apoio_profundidade_canal;   // mm, no referencial do apoio deitado

assert(parte == "berco" || parte == "apoio" || parte == "tudo" || parte == "conferencia" || parte == "maquete_celular"
       || parte == "maquete_guidao" || parte == "maquete_pino" || parte == "berco_travado", str("parte inválida: ", parte));
assert(parede >= parede_minima, str("parede ", parede, " mm menor que o mínimo ", parede_minima, " mm"));
assert(comprimento_berco <= 180 && largura_total + 6 + apoio_largura <= 180, str("Excede o volume do A1 mini: berço com ", comprimento_berco, " mm"));
assert(ranhura_comp < largura_interna, "Ranhura da cinta maior que o vão interno");
assert(apoio_largura <= largura_total, "Apoio mais largo que o berço");
assert(apoio_altura - (centro_canal_z - raio_canal) >= parede_minima, "Fundo do canal menor que a parede mínima");
assert(deslocamento_ranhura_guidao - ranhura_larg / 2 > apoio_comprimento / 2, "Ranhura do guidão bate no apoio");
assert(centro_apoio_y + deslocamento_ranhura_guidao + ranhura_larg / 2 < y_cel_fim - 10, "Ranhura do guidão longe demais do meio do berço");
assert(espessura_placa - canal_prof >= parede_minima, "Fundo do canal da cinta menor que a parede mínima");
assert(garra_avanco > 0 && garra_inclinacao >= 1, "Garra sem cobertura, ou mais horizontal que 45 graus (pediria suporte)");

// Maquetes dos componentes reais: só para conferir folga e alinhamento e para a verificação espacial. Nunca vão à impressora.
module maquete_celular() {
    translate([parede + folga_celular, y_cel_ini, espessura_placa])
        linear_extrude(cel_espessura)
            offset(r = raio_celular) offset(delta = -raio_celular)
                square([cel_largura, cel_altura]);
}

module maquete_guidao() {
    translate([-10, centro_apoio_y, -centro_canal_z])
        rotate([0, 90, 0]) cylinder(d = diam_guidao, h = largura_total + 20);
}

module maquete_pino() {
    translate([-8, y_pino, z_pino]) rotate([0, 90, 0]) cylinder(d = diam_pino, h = largura_total + 16);
}

module ranhura(y) {
    translate([(largura_total - ranhura_comp) / 2, y - ranhura_larg / 2, -1])
        cube([ranhura_comp, ranhura_larg, espessura_placa + 2]);   // corte de 1 mm abaixo a 1 mm acima da placa
}

// Furo em forma de gota (ponta para cima): imprime sem suporte com o eixo na horizontal.
module furo_gota() {
    translate([-1, 0, 0]) rotate([90, 0, 90]) linear_extrude(largura_total + 2)
        hull() {
            translate([y_pino, z_pino]) circle(d = diam_furo_pino);
            translate([y_pino, z_pino + diam_furo_pino / 2 * sqrt(2)]) square(0.01, center = true);
        }
}

module garras() {
    triangulo = [[0, z_garra_na_parede], [ponta_x, ponta_z], [0, ponta_z]];
    // laterais: perfil no plano XZ, extrudado ao longo de Y
    translate([parede, comprimento_berco, 0]) rotate([90, 0, 0]) linear_extrude(comprimento_berco)
        polygon(triangulo);
    translate([largura_total - parede, comprimento_berco, 0]) rotate([90, 0, 0]) linear_extrude(comprimento_berco)
        polygon([for (p = triangulo) [-p[0], p[1]]]);
    // batente inferior: perfil no plano YZ, extrudado ao longo de X
    translate([parede, parede, 0]) rotate([90, 0, 90]) linear_extrude(largura_interna)
        polygon(triangulo);
}

module berco() {
    difference() {
        union() {
            cube([largura_total, comprimento_berco, espessura_placa]);                    // placa
            cube([parede, comprimento_berco, ponta_z]);                                   // parede esquerda
            translate([largura_total - parede, 0, 0]) cube([parede, comprimento_berco, ponta_z]);   // parede direita
            cube([largura_total, parede, ponta_z]);                                       // batente inferior
            garras();
        }
        furo_gota();
        // ranhuras da cinta do guidão e canal raso entre elas
        for (d = [-1, 1]) ranhura(centro_apoio_y + d * deslocamento_ranhura_guidao);
        translate([(largura_total - canal_larg) / 2, centro_apoio_y - deslocamento_ranhura_guidao, espessura_placa - canal_prof])
            cube([canal_larg, 2 * deslocamento_ranhura_guidao, canal_prof + 1]);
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
else if (parte == "maquete_pino") maquete_pino();
else if (parte == "berco_travado") { berco(); maquete_pino(); }
else { berco(); apoio_montado(); %maquete_celular(); %maquete_guidao(); %maquete_pino(); }
