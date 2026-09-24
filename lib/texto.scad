// Texto em relevo. A base do texto fica em z = 0; o chamador o posiciona sobre a peça.
include <padroes.scad>

module texto_relevo(texto = "TESTE", tamanho = 18, altura = 1, fonte = fonte_padrao,
                    halign = "center", valign = "center") {
    assert(len(texto) > 0, "texto vazio");
    assert(tamanho > 0, "tamanho do texto deve ser positivo");
    assert(altura > 0, "altura do relevo deve ser positiva");
    linear_extrude(altura)
        text(texto, size = tamanho, font = fonte, halign = halign, valign = valign);
}
