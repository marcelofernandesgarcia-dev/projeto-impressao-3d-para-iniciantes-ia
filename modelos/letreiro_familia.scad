// Letreiro "FAMÍLIA" em duas cores, em pé: a palavra é a base principal (preta) e o coração (vermelho) nasce da linha de base
// dela. Os nomes ficam dentro do coração, à direita, e se ligam ao fim da palavra: toda a escrita preta é UMA peça.
//
// Duas peças que se encaixam (uma cor por impressão, sem AMS):
//   coracao: vermelho, com um rebaixo (bolso) na face da frente no formato da escrita preta.
//   escrita: preta = palavra + barra de ligação + espinha + nomes. Parte do volume entra no bolso e o resto fica para fora.
// Impressão sem suporte: cada peça com a face da frente para cima. Em pé sobre a base da palavra e a ponta do coração.
//
// Variantes (params/letreiro_familia.json):
//   layout A (coração grande atrás da palavra) ou B (coração ao lado); nomes em letra de forma ("bloco") ou cursiva ("cursiva");
//   "uma_linha" (rascunho C: tudo em uma linha) NÃO cabe na mesa de 180 mm e é reprovado de propósito.
// Fontes: Liberation Sans Narrow (licença aberta) na palavra e nos nomes em bloco; Segoe Script (Microsoft) nos nomes cursivos:
// uso pessoal ok, CONFERIR a licença antes de vender.
// Nomes reais ficam em params/letreiro_familia.local.json (fora do Git); aqui só os marcadores NOME1 a NOME4.
// Uso: python scripts/ciclo.py letreiro_familia
use <../lib/texto_unido.scad>
include <../lib/padroes.scad>

// ---------- Parâmetros (mm) ----------
parte = "escrita";               // "coracao", "escrita", "montado" (vista deitada) ou "em_pe" (montado em pé)
palavra = "FAMILIA";             // sem acento: o acento do Í é desenhado à parte (acento_x), preso ao I
nomes = ["NOME1", "NOME2", "NOME3", "NOME4"];
fonte_palavra = "Liberation Sans Narrow:style=Bold";
fonte_nomes = "Liberation Sans Narrow:style=Bold";
tamanho_palavra = 26;
espacamento_palavra = 0.9;       // espaçamento levemente apertado; a faixa da linha de base une as letras
tamanho_nomes = 8.5;
espacamento_nomes = 0.95;
sublinhado_altura = 1.6;         // faixa sob cada nome que une as letras (acima da parede mínima)
entrelinha_nomes = 11.5;         // distância entre as linhas de base dos nomes
nomes_dx = 0;                    // deslocamento em x de cada nome (0 = nomes empilhados; > 0 = nomes em uma linha)
palavra_x0 = 1.97;               // onde a palavra começa e termina (medido com a fonte e o espaçamento abaixo)
largura_palavra = 108;          // x do fim da palavra; a última letra recebe a barra de ligação
base_altura = 2.4;               // faixa na linha de base que une as letras e serve de apoio (acima da parede mínima)
// Coração: ponta de baixo em (coracao_x, 0) = linha de base da palavra
coracao_largura = 116;
coracao_x = 64;
nomes_x = 69;                    // início dos nomes (x) e da linha de base do nome de baixo (y)
nomes_y = 52;
ligacao_altura = 9;              // altura, na última letra da palavra, onde a barra de ligação encosta
largura_barra = 3.2;             // barra e espinha (acima da parede mínima)
profundidade_coracao = 12;       // z do coração
profundidade_escrita = 18;       // z dos nomes, barras e espinha
profundidade_palavra = 44;       // z da palavra (base principal): mais funda para o letreiro parar em pé
profundidade_encaixe = 4;        // quanto da escrita entra no coração
folga_lado = folga_encaixe / 2;  // folga por lado no bolso (0,15 mm; provisória)
arredondamento = 0.5;
acento_x = 60.4;                 // x do centro da haste do I (medido); 0 = sem acento
acento_topo_i = 24.84;           // y do topo do I na fonte e no tamanho acima (medido)
acento_largura = 4.4;            // largura do traço do acento (acima da parede mínima)
acento_altura = 8.5;             // quanto o acento sobe acima do topo do I
angulo_tombamento_min = 15;

assert(parte == "coracao" || parte == "escrita" || parte == "montado" || parte == "em_pe", str("parte inválida: ", parte));
assert(len(nomes) == 4, "são quatro nomes");
assert(profundidade_encaixe > 0 && profundidade_encaixe <= profundidade_escrita, "encaixe maior que a espessura da escrita");
assert(profundidade_coracao - profundidade_encaixe >= parede_minima,
       str("fundo do bolso (", profundidade_coracao - profundidade_encaixe, " mm) menor que a parede mínima (", parede_minima, " mm)"));
assert(profundidade_escrita - profundidade_encaixe >= parede_minima, "parte da escrita que sai do coração é fina demais");
assert(profundidade_palavra >= profundidade_escrita, "a palavra (base) não pode ser mais rasa que os nomes");
assert(folga_lado >= 0, "folga não pode ser negativa");
assert(largura_barra >= parede_minima, "barra mais fina que a parede mínima");
assert(sublinhado_altura >= parede_minima || tamanho_nomes == 0, "faixa sob os nomes mais fina que a parede mínima");
assert(arredondamento >= 0 && arredondamento <= 0.02 * tamanho_palavra + 0.4, "arredondamento grande demais");

// ---------- Formas 2D ----------
module coracao_2d(largura) {             // ponta de baixo na origem; largura = 1,707 x lado do quadrado
    lado = largura / 1.707;
    union() {
        rotate(45) square(lado);
        translate([-0.3536 * lado, 1.0607 * lado]) circle(d = lado, $fn = 96);
        translate([ 0.3536 * lado, 1.0607 * lado]) circle(d = lado, $fn = 96);
    }
}

module coracao_colocado_2d() { translate([coracao_x, 0]) coracao_2d(coracao_largura); }

module acento_2d() {                     // acento agudo (sobe para a direita), começando DENTRO do I para ficar preso a ele
    if (acento_x > 0)
        polygon([[acento_x - acento_largura / 2, acento_topo_i - 1],
                 [acento_x + acento_largura / 2, acento_topo_i - 1],
                 [acento_x + acento_largura / 2 + 4.6, acento_topo_i + acento_altura],
                 [acento_x - acento_largura / 2 + 4.6, acento_topo_i + acento_altura]]);
}

module palavra_2d() {
    union() {
        offset(r = arredondamento) offset(delta = -arredondamento)
            texto_unido_2d(palavra, tamanho_palavra, fonte_palavra, espacamento_palavra);
        acento_2d();
        // faixa na linha de base: une as letras entre si e dá apoio à palavra em pé
        translate([palavra_x0, 0]) square([largura_palavra - palavra_x0, base_altura]);
    }
}

// Um nome: o texto + uma faixa na linha de base que só existe sob o nome (recorte com o texto dilatado), para não
// depender da largura de cada nome nem apertar as letras até se sobreporem.
module nome_2d(texto) {
    texto_unido_2d(texto, tamanho_nomes, fonte_nomes, espacamento_nomes);
    intersection() {
        offset(delta = 2 * sublinhado_altura) texto_unido_2d(texto, tamanho_nomes, fonte_nomes, espacamento_nomes);
        translate([-10, 0]) square([200, sublinhado_altura]);
    }
}

module nomes_2d() {                      // primeiro nome em cima; cada nome vira uma peça só
    for (i = [0 : 3])
        translate([nomes_x + i * nomes_dx, nomes_y + (3 - i) * entrelinha_nomes]) nome_2d(nomes[i]);
}

module barra(a, b) {                      // barra arredondada entre dois pontos
    hull() { translate(a) circle(d = largura_barra, $fn = 24); translate(b) circle(d = largura_barra, $fn = 24); }
}

module escrita_2d() {
    xs = nomes_x - 2.6;                                     // espinha vertical à esquerda dos nomes (não cobre a primeira letra)
    xl = largura_palavra - 5;                               // haste que sobe da perna direita da última letra
    yl = nomes_y - 4;                                       // altura do trecho horizontal, logo abaixo dos nomes
    y_topo = nomes_y + 3 * entrelinha_nomes + tamanho_nomes * 0.7;
    union() {
        palavra_2d();
        nomes_2d();
        barra([xl, ligacao_altura], [xl, yl]);              // sobe do fim da palavra
        barra([xl, yl], [xs, yl]);                          // vai até a espinha dos nomes
        barra([xs, yl], [xs, y_topo]);                      // espinha: liga as quatro linhas de nomes
    }
}

// ---------- Peças 3D (montagem: base da escrita em z = profundidade_coracao - encaixe) ----------
z_escrita = profundidade_coracao - profundidade_encaixe;

module coracao_3d() {
    difference() {
        linear_extrude(profundidade_coracao) coracao_colocado_2d();
        translate([0, 0, z_escrita]) linear_extrude(profundidade_encaixe + 0.01) offset(delta = folga_lado) escrita_2d();
    }
}

// A escrita tem dois níveis: nomes e barras com profundidade_escrita; a palavra, mais funda, com profundidade_palavra.
module escrita_3d() {
    union() {
        linear_extrude(profundidade_escrita) escrita_2d();
        linear_extrude(profundidade_palavra) palavra_2d();
    }
}

module escrita_montada() { translate([0, 0, z_escrita]) escrita_3d(); }

module montado() { coracao_3d(); escrita_montada(); }

// ---------- Saída ----------
if (parte == "coracao") coracao_3d();
else if (parte == "escrita") escrita_3d();
else if (parte == "montado") montado();
else rotate([90, 0, 0]) montado();        // em pé: a base (y = 0) vira a mesa (z = 0)
