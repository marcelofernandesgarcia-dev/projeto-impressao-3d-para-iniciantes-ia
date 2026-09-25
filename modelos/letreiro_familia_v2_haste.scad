// Letreiro FAMÍLIA v2, produto B: luz = luminária USB de 7 cores, cabeça redonda com haste.
// Medidas da cabeça e da haste: HIPÓTESE até medir a luminária (componentes/luz_haste_7cores.json); nenhuma dimensão foi informada.
// Ver lib/letreiro_familia_v2.scad para a estrutura das peças. Uso: python scripts/ciclo.py letreiro_familia_v2_haste
luz_tipo = "haste";
luz_diametro = 25;                // cabeça, hipótese
luz_altura = 20;                   // cabeça, hipótese
canal_largura = 10;               // haste, hipótese (haste_diametro + folga)
haste_diametro = 8;              // hipótese
luz_rebaixo_diametro = luz_diametro + 1;
luz_rebaixo_altura = luz_altura + 0.5;
include <../lib/letreiro_familia_v2_comum.scad>
include <../lib/letreiro_familia_v2.scad>
assert(parte == "base" || parte == "escrita" || parte == "coracao" || parte == "tampa" || parte == "montado"
       || parte == "montagem_sem_luz" || parte == "maquete_luz", str("parte inválida: ", parte));
if (parte == "base") base();
else if (parte == "escrita") escrita();
else if (parte == "coracao") coracao();
else if (parte == "tampa") tampa();
else if (parte == "montagem_sem_luz") montagem_sem_luz();
else if (parte == "maquete_luz") maquete_luz();
else { montagem_sem_luz(); maquete_luz(); }
