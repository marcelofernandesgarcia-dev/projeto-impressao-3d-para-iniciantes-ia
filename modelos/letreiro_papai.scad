// Letreiro "PAPAI é fo#a!" a partir de rascunho do usuário (24/09/2026): PAPAI grande e a frase menor,
// emendada na base à direita. Feito com fonte e código (não calca o traço à mão): uma peça só,
// com as letras fundidas e um fundo em contorno que une o que não se funde sozinho (acento do "é",
// ponto do "!", espaços entre palavras).
// Impressão: como modelada (fundo na mesa), sem suporte. Cabe na A1 mini (medido pelo ciclo).
// Uso: python scripts/ciclo.py letreiro_papai
// Licença da fonte (Liberation Sans): conferir antes de vender o arquivo ou a peça.
use <../lib/texto_unido.scad>
include <../lib/padroes.scad>

// ---------- Parâmetros (mm) ----------
parte = "letreiro";
palavra = "PAPAI";
frase = "é fo#a!";
tamanho_palavra = 32;          // altura nominal das letras de PAPAI (30,6 mm medidos)
tamanho_frase = 16;            // altura nominal da frase
espacamento_palavra = 0.8;     // letras quase encostadas; o fundo em contorno faz a ligação (0,76 funde tudo, mas sobrepõe demais)
espacamento_frase = 0.9;
x_frase = 103.5;               // PAPAI termina em x = 102,9 e a frase começa em 0,9 (medidos): folga de 1,5 mm, ligada pelo fundo
altura = 10;                   // espessura das letras (Z)
usar_fundo = true;             // fundo em contorno que une as partes soltas
altura_fundo = 3;              // espessura do fundo
contorno = 1.5;                // quanto o fundo passa das letras
fecha = 3;                     // raio de fechamento: o fundo preenche vãos menores que 2 x (contorno + fecha) (espaço entre palavras, acento, ponto do "!")
arredondamento = 0.6;          // raio de arredondamento dos cantos das letras
fonte = fonte_padrao;

assert(parte == "letreiro", str("parte inválida: ", parte));
assert(altura >= parede_minima, str("altura de ", altura, " mm menor que o mínimo (", parede_minima, " mm)"));
assert(!usar_fundo || altura_fundo >= parede_minima, "fundo mais fino que a parede mínima");
assert(!usar_fundo || altura_fundo <= altura, "fundo mais alto que as letras");
assert(contorno > 0, "contorno deve ser positivo");
assert(fecha >= 0, "raio de fechamento não pode ser negativo");
assert(arredondamento >= 0 && arredondamento <= 0.045 * min(tamanho_palavra, tamanho_frase),
       "arredondamento grande demais: apagaria os traços finos das letras");

module conjunto_2d() {
    texto_unido_2d(palavra, tamanho_palavra, fonte, espacamento_palavra);
    translate([x_frase, 0]) texto_unido_2d(frase, tamanho_frase, fonte, espacamento_frase);
}

// Abertura morfológica: arredonda os cantos convexos sem alterar as medidas gerais.
module letras_2d() { offset(r = arredondamento) offset(delta = -arredondamento) conjunto_2d(); }

// Fundo: dilata (contorno + fecha) e encolhe (fecha). Sobra o contorno ao redor das letras e os vãos
// menores que 2 x (contorno + fecha) ficam preenchidos, unindo as palavras.
module fundo_2d() { offset(r = -fecha) offset(r = contorno + fecha) letras_2d(); }

linear_extrude(altura) letras_2d();
if (usar_fundo) linear_extrude(altura_fundo) fundo_2d();
