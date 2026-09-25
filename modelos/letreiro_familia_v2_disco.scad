// Letreiro FAMÍLIA v2, produto A: luz = DISCO plano (kit de discos LED para Bambu Lab, USB 5 V).
// Medidas do disco: HIPÓTESE até medir o kit (componentes/luz_disco_bambu.json); o anúncio não informa dimensões.
// Ver lib/letreiro_familia_v2.scad para a estrutura das peças. Uso: python scripts/ciclo.py letreiro_familia_v2_disco
luz_tipo = "disco";
luz_diametro = 30;                // hipótese
luz_altura = 6;                   // hipótese
canal_largura = 5;                // cabo do disco (hipótese)
haste_diametro = 0;               // não usado neste produto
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
