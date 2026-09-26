// Valores comuns da biblioteca. Estes números DEVEM coincidir com config/projeto.json
// (há teste que compara os dois). Folgas: tabela INFORMADA pelo usuário em 26/09/2026 (pesquisa dele); ainda não confirmada
// com a placa calibracao_folga impressa e medida. Os demais valores seguem PROVISÓRIOS até a validação com impressão real.

parede_minima = 1.2;        // mm, parede mínima de qualquer módulo
folga_furo = 0.25;          // mm, acréscimo diametral em furos para parafuso (= folga_close)
folga_encaixe = 0.25;       // mm, acréscimo diametral em soquetes e ranhuras (pino, chapa) (= folga_close)
// Folga DIAMETRAL por tipo de encaixe (config: regras.folgas_encaixe_mm). Use folga_do_tipo("close") para escolher pelo nome.
folga_press = 0.15;         // mm, sob pressão: pinos e travas permanentes
folga_close = 0.25;         // mm, justo, montagem manual: tampas, rolamentos, parafusos de fixação
folga_slide = 0.30;         // mm, deslizante: trilhos, guias, peças móveis
folga_loose = 0.40;         // mm, livre: eixos giratórios, dobradiças print-in-place
camada_cor_minima = 0.8;    // mm, espessura mínima de uma camada de cor (4 camadas de 0,2 mm; provisória, sem impressão real)
angulo_balanco_max = 45;    // graus, inclinação máxima sem suporte
fonte_padrao = "Liberation Sans:style=Bold";
$fn = 64;

// Folga diametral pelo nome do tipo de encaixe; tipo desconhecido interrompe a geração (nunca devolve um valor por engano).
function folga_do_tipo(tipo) =
    tipo == "press" ? folga_press :
    tipo == "close" ? folga_close :
    tipo == "slide" ? folga_slide :
    tipo == "loose" ? folga_loose :
    assert(false, str("tipo de encaixe desconhecido: '", tipo, "' (use press, close, slide ou loose)")) 0;
