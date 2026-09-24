// Texto em relevo com as letras FUNDIDAS em uma peça só (técnica de letreiro multipartes).
// O espaçamento menor que 1 aproxima as letras até se sobreporem. Medido com Liberation Sans Bold,
// tamanho 10: "ORE" e "TESTE" viram uma peça com espaçamento <= 0,85; "amor" com <= 0,8; com 0,9 ou mais
// continuam separadas. O valor depende da fonte e do texto: confira sempre com
// `componentes: 1` no arquivo .esperado.json (o ciclo reprova se as letras não se fundiram).
// Base em z = 0; letras alinhadas pela linha de base (valign = "baseline").
include <padroes.scad>

// Versão 2D (para combinar vários textos antes de extrudar). Origem na linha de base, à esquerda.
module texto_unido_2d(texto = "ORE", tamanho = 10, fonte = fonte_padrao, espacamento = 0.8) {
    assert(len(texto) > 0, "texto vazio");
    assert(tamanho > 0, "tamanho do texto deve ser positivo");
    assert(espacamento >= 0.3 && espacamento <= 1.5,
           str("espaçamento ", espacamento, " fora do intervalo útil (0,3 a 1,5); abaixo de 1 aproxima as letras"));
    text(texto, size = tamanho, font = fonte, spacing = espacamento, halign = "left", valign = "baseline");
}

module texto_unido(texto = "ORE", tamanho = 10, altura = 2, fonte = fonte_padrao, espacamento = 0.8) {
    assert(altura > 0, "altura deve ser positiva");
    linear_extrude(altura) texto_unido_2d(texto, tamanho, fonte, espacamento);
}
