// Arte em duas cores a partir de SVGs (exemplo da Fase 4c): estrela (cor 1, base) + círculo (cor 2, por cima).
// Desenhos geométricos próprios do projeto (assets/svg/), sem autoria de terceiros.
// Partes: "cor_1", "cor_2" (cada uma vai para a mesa em sua própria impressão) e "montado" (vista de conferência).
// Uso: python scripts/ciclo.py arte_exemplo
use <../lib/arte_extrudada.scad>
include <../lib/padroes.scad>

parte = "cor_1";                                   // "cor_1", "cor_2" ou "montado"
svg_cor_1 = "../assets/svg/exemplo_estrela.svg";
svg_cor_2 = "../assets/svg/exemplo_circulo.svg";
altura_cor_1 = 3;                                  // mm
altura_cor_2 = 2;                                  // mm

assert(parte == "cor_1" || parte == "cor_2" || parte == "montado", str("parte inválida: ", parte));
assert(altura_cor_1 >= camada_cor_minima, str("camada de cor 1 (", altura_cor_1, " mm) menor que o mínimo (", camada_cor_minima, " mm)"));
assert(altura_cor_2 >= camada_cor_minima, str("camada de cor 2 (", altura_cor_2, " mm) menor que o mínimo (", camada_cor_minima, " mm)"));

arquivos = [svg_cor_1, svg_cor_2];
alturas = [altura_cor_1, altura_cor_2];

// Cada cor sai apoiada na mesa (z = 0) para imprimir sem suporte; só o "montado" fica empilhado.
module na_mesa(i) { translate([0, 0, -arte_z0(alturas, i)]) arte_empilhada(arquivos, alturas, i); }

if (parte == "cor_1") na_mesa(1);
else if (parte == "cor_2") na_mesa(2);
else arte_empilhada(arquivos, alturas);
