// Letreiro de exemplo: palavra com as letras fundidas em uma peça só, técnica dos vídeos de letreiro
// multipartes feita por código. Texto genérico e próprio; nenhuma obra de terceiros.
// Uso: python scripts/ciclo.py letreiro_exemplo
use <../lib/texto_unido.scad>
include <../lib/padroes.scad>

parte = "palavra";          // "palavra"
texto = "ORE";
tamanho = 30;               // altura nominal das letras
altura = 8;                 // espessura do letreiro (Z)
espacamento = 0.8;          // < 1 funde as letras; confira componentes = 1 no .esperado.json

assert(parte == "palavra", str("parte inválida: ", parte));

texto_unido(texto, tamanho, altura, fonte_padrao, espacamento);
