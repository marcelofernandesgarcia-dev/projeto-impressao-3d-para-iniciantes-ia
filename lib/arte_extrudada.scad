// Arte em camadas de cor: cada cor é um arquivo SVG com o MESMO enquadramento (mesma origem e escala),
// extrudado numa altura própria. As camadas se empilham de baixo para cima sem se sobrepor em volume.
// Para imprimir sem AMS, gere cada camada como uma parte separada (uma cor por impressão) e cole.
//
// arte_camada(arquivo, altura, z0): uma camada de cor, do SVG, começando na altura z0.
// arte_empilhada(arquivos, alturas, so_camada): empilha todas as camadas; com so_camada = i (1 a n) devolve só a camada i,
//   na posição de montagem; para imprimir, quem chama abaixa a peça em arte_z0(alturas, i).
// Enquadramento: coordenadas do SVG em mm (width/height em mm e viewBox iguais); o eixo Y do SVG é invertido pelo OpenSCAD.

module arte_camada(arquivo, altura, z0 = 0) {
    assert(altura > 0, str("altura da camada deve ser positiva: ", altura));
    translate([0, 0, z0]) linear_extrude(altura) import(arquivo);
}

// Altura em que a camada i (1 a n) começa: soma das alturas das camadas de baixo.
function arte_z0(alturas, i) = i <= 1 ? 0 : alturas[i - 2] + arte_z0(alturas, i - 1);

module arte_empilhada(arquivos, alturas, so_camada = 0) {
    assert(len(arquivos) == len(alturas), "é preciso uma altura por arquivo SVG");
    assert(so_camada >= 0 && so_camada <= len(arquivos), str("camada inexistente: ", so_camada));
    for (i = [1 : len(arquivos)])
        if (so_camada == 0 || so_camada == i)
            arte_camada(arquivos[i - 1], alturas[i - 1], arte_z0(alturas, i));
}
