// Parâmetros comuns aos dois produtos do letreiro FAMÍLIA v2 (mm). Proporção estimada do rascunho do autor (foto sem escala):
// largura total 8,9 H; palavra 6,0 H; coração 4,9 H de largura, a partir de 68% da palavra; nomes começam 1,1 H depois da palavra.
// H = altura das letras (aqui 16,8 mm). Largura total de 150 mm: decisão do usuário em 25/09/2026. Nomes reais: params/*.local.json.
parte = "montado";                // "base", "escrita", "coracao", "tampa", "montado" (em pé), "montagem_sem_luz", "maquete_luz"
palavra = "FAMILIA";              // sem acento: o acento do Í é desenhado à parte (acento_x), preso ao I
nomes = ["NOME1", "NOME2", "NOME3", "NOME4"];
fonte_palavra = "Liberation Sans:style=Bold";
fonte_nomes = "Liberation Sans Narrow:style=Bold";
tamanho_palavra = 17.6;           // altura das letras 16,8 mm
espacamento_palavra = 1.05;
tamanho_nomes = 6.0;
espacamento_nomes = 0.95;
sublinhado_altura = 1.6;          // faixa sob cada nome (acima da parede mínima)
entrelinha_nomes = 8.6;
palavra_x0 = 1.64;                // início da palavra (medido com a fonte e o espaçamento acima)
faixa_altura = 2.4;               // faixa da linha de base que une as letras
nomes_x = 113;                    // 9 mm depois da palavra (o rascunho pede 1,1 H = 18 mm, mas o maior nome real não caberia)
largura_barra = 2.4;              // espinha dos nomes
acento_x = 57.57;                 // centro da haste do I (medido); 0 = sem acento
acento_topo_i = 16.82;            // topo do I (medido)
acento_largura = 3.2;
acento_altura = 6;
largura_total_max = 150;          // decisão do usuário em 25/09/2026
coracao_x = 69;                   // início do coração (68% da palavra)
coracao_largura = 82.6;
coracao_altura_total = 49;        // 2,9 H, contando a ponta que fica abaixo da linha de base
coracao_topo_y = 42;              // o coração sobe 1,5 H acima das letras
prof_palavra = 10;                // profundidade da palavra (y): letras
prof_nomes = 6;
encaixe_prof = 3;                 // quanto a espiga da escrita e do coração entra na base
parede_frontal = 1.2;             // parede que a luz atravessa (PROVISÓRIA: precisa de teste de impressão com o filamento translúcido)
vao_frontal = 8;                  // folga entre a parede frontal e a luz
fundo_tampa = 1.6;
luz_y = 20;                       // altura do centro da luz acima da linha de base
diametro_base = 170;              // cabe na mesa de impressão de 180 mm
base_espessura = 5;
