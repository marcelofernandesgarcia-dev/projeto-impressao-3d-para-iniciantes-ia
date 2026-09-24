// Letreiro "PAPAI é fo#a!" versão 2: em pé, em duas cores, com a frase SOBREPONDO a palavra, como no rascunho
// do usuário, e o estilo do letreiro de referência "ORE e confie" (palavra condensada pesada + assinatura
// manuscrita em outra cor). A versão 1 (letreiro_papai.scad) continua no projeto.
//
// Duas peças que se encaixam (cada cor impressa separada, sem AMS):
//   palavra: PAPAI, Impact, 20 mm de espessura, com um rebaixo (bolso) na face da frente no formato da frase.
//   frase:   "é fo#a!", Segoe Script Bold, 10 mm de espessura; 5 mm entram no bolso e 5 mm ficam para fora.
// O bolso é a frase + folga de encaixe (folga_encaixe / 2 por lado, provisória) e só corta onde há letra.
// Impressão sem suporte: palavra com a face da frente para CIMA (bolso aberto para cima); frase deitada.
// Fica em pé sobre a base das letras (parte "em_pe" confere o centro de massa e o ângulo de tombamento).
//
// Fontes: Impact e Segoe Script são fontes do Windows (Microsoft). Uso pessoal ok; CONFERIR a licença antes de
// vender o arquivo ou a peça.
// Uso: python scripts/ciclo.py letreiro_papai_v2
use <../lib/texto_unido.scad>
include <../lib/padroes.scad>

// ---------- Parâmetros (mm) ----------
parte = "palavra";               // "palavra", "frase", "montado" (vista deitada) ou "em_pe" (montado em pé)
palavra = "PAPAI";
frase = "é fo#a!";
fonte_palavra = "Impact";
fonte_frase = "Segoe Script:style=Bold";
tamanho_palavra = 44;            // PAPAI mede 115 x 48 mm com espaçamento 0,85 (medido)
espacamento_palavra = 0.85;      // funde as letras em uma peça (0,85 funde; 0,9 não)
tamanho_frase = 25;              // grande o bastante para os vazios e traços das letras sobreviverem ao fechamento
espacamento_frase = 0.85;
x_frase = 22;                    // onde a frase começa (sobre "P A I", passando 10 mm da borda direita da palavra)
y_frase = 11;                    // linha de base da frase (o "f" desce 9 mm: fica 2 mm acima da base da palavra)
altura_palavra = 20;             // espessura da palavra (Z); em pé vira a profundidade da base
altura_frase = 10;
profundidade_encaixe = 5;        // quanto da frase entra na palavra
folga_lado = folga_encaixe / 2;  // folga por lado no bolso (0,15 mm; provisória); os conjuntos de params a substituem via -D
arredondamento = 0.5;            // raio de arredondamento dos cantos da palavra
fecha_frase = 2.5;               // raio do fechamento aplicado só nas regiões abaixo
regioes_de_fechamento = [[4, 12, 22, 34],     // acento do "é"
                         [94, 2, 112, 30]];    // traço e ponto do "!"
floreio = true;                  // barra fina na linha de base da frase que une as letras e as palavras
floreio_altura = 1.6;
largura_frase = 102;             // largura medida da frase no tamanho 25 e espaçamento 0,85 (para o comprimento do floreio)

assert(parte == "palavra" || parte == "frase" || parte == "montado" || parte == "em_pe", str("parte inválida: ", parte));
assert(profundidade_encaixe > 0 && profundidade_encaixe <= altura_frase, "encaixe maior que a espessura da frase");
assert(altura_palavra - profundidade_encaixe >= parede_minima,
       str("fundo do bolso (", altura_palavra - profundidade_encaixe, " mm) menor que a parede mínima (", parede_minima, " mm)"));
assert(altura_frase - profundidade_encaixe >= parede_minima, "parte da frase que sai da palavra é fina demais");
assert(folga_lado >= 0, "folga não pode ser negativa");
assert(arredondamento >= 0 && arredondamento <= 0.02 * tamanho_palavra, "arredondamento grande demais para o tamanho da palavra");
assert(floreio_altura >= 1.2 || !floreio, "floreio mais fino que a parede mínima");

// ---------- Formas 2D ----------
module palavra_2d() {
    offset(r = arredondamento) offset(delta = -arredondamento)
        texto_unido_2d(palavra, tamanho_palavra, fonte_palavra, espacamento_palavra);
}

module frase_solta_2d() {                // texto + floreio, sem nenhum fechamento
    texto_unido_2d(frase, tamanho_frase, fonte_frase, espacamento_frase);
    if (floreio)
        hull() {
            translate([2 + floreio_altura / 2, -0.4 + floreio_altura / 2]) circle(d = floreio_altura, $fn = 24);
            translate([largura_frase - floreio_altura / 2, -0.4 + floreio_altura / 2]) circle(d = floreio_altura, $fn = 24);
        }
}

// Fechamento LOCALIZADO: só dentro das regiões [x0, y0, x1, y1] (coordenadas da frase), para colar o acento
// do "é" e o traço do "!", sem empastar o resto das letras (o "#" e o "a" perdiam os vazios com fechamento global).
module frase_2d() {                      // origem: início da frase, linha de base em y = 0
    union() {
        frase_solta_2d();
        intersection() {
            offset(r = -fecha_frase) offset(r = fecha_frase) frase_solta_2d();
            union() for (r = regioes_de_fechamento) translate([r[0], r[1]]) square([r[2] - r[0], r[3] - r[1]]);
        }
    }
}

module frase_colocada_2d() { translate([x_frase, y_frase]) frase_2d(); }

// ---------- Peças 3D (todas na posição de montagem, com a base da palavra em z = 0 e a face da frente em z = altura_palavra) ----------
module palavra_3d() {
    difference() {
        linear_extrude(altura_palavra) palavra_2d();
        translate([0, 0, altura_palavra - profundidade_encaixe])
            linear_extrude(profundidade_encaixe + 0.01) offset(delta = folga_lado) frase_colocada_2d();
    }
}

module frase_3d_montada() {
    translate([0, 0, altura_palavra - profundidade_encaixe]) linear_extrude(altura_frase) frase_colocada_2d();
}

module montado() { palavra_3d(); frase_3d_montada(); }

// ---------- Saída ----------
if (parte == "palavra") palavra_3d();
else if (parte == "frase") linear_extrude(altura_frase) frase_colocada_2d();
else if (parte == "montado") montado();
else rotate([90, 0, 0]) montado();        // em pé: a base da palavra (y = 0) vira a mesa (z = 0)
