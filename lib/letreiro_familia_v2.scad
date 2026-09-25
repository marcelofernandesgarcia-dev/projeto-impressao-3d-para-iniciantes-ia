// Letreiro "FAMÍLIA" v2 (proporção do rascunho do autor, 25/09/2026): módulos compartilhados pelos dois produtos
//   letreiro_familia_v2_disco.scad  (luz: disco plano, kit de discos para Bambu Lab)
//   letreiro_familia_v2_haste.scad  (luz: luminária USB de 7 cores com cabeça redonda e haste)
// Cada arquivo de modelo define os parâmetros (valores antes do include) e escolhe a peça; este arquivo só traz os módulos.
//
// Quadro "em pé" (montado sobre a mesa): x para a direita, z para cima, y é a profundidade (o observador fica em y < 0).
// Cada peça é modelada na posição de IMPRESSÃO (face para baixo em z = 0), sem suporte; a montagem só as reposiciona.
//   base     preta, disco redondo com fenda para a escrita, sulco para o coração e passagem do cabo ou da haste.
//   escrita  preta, palavra + nomes + faixa da linha de base numa peça só; a faixa desce e encaixa na fenda da base.
//   coracao  vermelho translúcido, bandeja: parede frontal fina que deixa a luz passar, aberta atrás.
//   tampa    preta, fecha a bandeja por trás e segura a luz num rebaixo virado para a frente.
// Impressora de uma cor: cada peça sai numa impressão, com troca de filamento entre as impressões.
// As medidas da luz são HIPÓTESE até o usuário medir o kit (componentes/luz_*.json).
use <texto_unido.scad>
include <padroes.scad>

// ---------- Derivados ----------
folga_lado = folga_encaixe / 2;
parede_frontal_coracao = max(parede_minima, parede_frontal);
prof_tampa = luz_rebaixo_altura + fundo_tampa;                         // tampa = fundo + rebaixo da luz
prof_coracao = parede_frontal_coracao + vao_frontal + prof_tampa;      // bandeja: frente + vão de luz + tampa
z_coracao = prof_palavra;                                              // a bandeja começa atrás da palavra
prof_total = prof_palavra + prof_coracao;
coracao_lado = coracao_largura / 1.707;
coracao_altura_livre = 1.5607 * coracao_lado;                          // altura do coração antes de achatar
coracao_y_escala = coracao_altura_total / coracao_altura_livre;
coracao_ponta_y = coracao_topo_y - coracao_altura_total;               // y da ponta (negativo: abaixo da linha de base)
x_fim = coracao_x + coracao_largura;                                   // extremo direito do conjunto
x_centro = (palavra_x0 + x_fim) / 2;
y_centro = prof_total / 2;
luz_x = coracao_x + coracao_largura / 2;                                // centro da luz no coração
haste_y = z_coracao + prof_coracao - fundo_tampa - luz_rebaixo_altura / 2;   // profundidade do eixo da haste ou do cabo

// ---------- Verificações ----------
assert(parede_frontal >= parede_minima, "parede frontal do coração menor que a parede mínima");
assert(fundo_tampa >= parede_minima, "fundo da tampa menor que a parede mínima");
assert(base_espessura - encaixe_prof - folga_lado >= parede_minima, "restam menos que a parede mínima sob a fenda da base");
assert(diametro_base <= 180, str("base de ", diametro_base, " mm não cabe na mesa de impressão de 180 mm"));
assert(prof_palavra >= 2 * parede_minima, "palavra fina demais");
assert(largura_total_max >= x_fim - palavra_x0, str("conjunto com ", x_fim - palavra_x0, " mm passa da largura máxima de ", largura_total_max, " mm"));

// ---------- 2D ----------
module coracao_livre_2d() {                   // coração achatado inteiro: a ponta fica abaixo da linha de base (y < 0)
    translate([coracao_x + coracao_largura / 2, coracao_ponta_y]) scale([1, coracao_y_escala]) {
        union() {
            rotate(45) square(coracao_lado);
            translate([-0.3536 * coracao_lado, 1.0607 * coracao_lado]) circle(d = coracao_lado, $fn = 96);
            translate([ 0.3536 * coracao_lado, 1.0607 * coracao_lado]) circle(d = coracao_lado, $fn = 96);
        }
    }
}

// cortado em y = -encaixe_prof: o trecho entre esse corte e a linha de base (y = 0) é a espiga que entra na base
module corte_baixo_2d() { translate([-500, -encaixe_prof]) square([1000, 1000]); }

module coracao_2d() { intersection() { coracao_livre_2d(); corte_baixo_2d(); } }
module coracao_interno_2d(recuo) { intersection() { offset(delta = -recuo) coracao_livre_2d(); corte_baixo_2d(); } }

module acento_2d() {
    if (acento_x > 0)
        polygon([[acento_x - acento_largura / 2, acento_topo_i - 1],
                 [acento_x + acento_largura / 2, acento_topo_i - 1],
                 [acento_x + acento_largura / 2 + 3.4, acento_topo_i + acento_altura],
                 [acento_x - acento_largura / 2 + 3.4, acento_topo_i + acento_altura]]);
}

module palavra_2d() {
    texto_unido_2d(palavra, tamanho_palavra, fonte_palavra, espacamento_palavra);
    acento_2d();
}

module nome_2d(texto) {                       // texto + faixa sob o nome (une as letras)
    texto_unido_2d(texto, tamanho_nomes, fonte_nomes, espacamento_nomes);
    intersection() {
        offset(delta = 2 * sublinhado_altura) texto_unido_2d(texto, tamanho_nomes, fonte_nomes, espacamento_nomes);
        translate([-10, 0]) square([300, sublinhado_altura]);
    }
}

module nomes_2d() {
    for (i = [0 : 3])
        translate([nomes_x, faixa_altura + sublinhado_altura + (3 - i) * entrelinha_nomes]) nome_2d(nomes[i]);
}

module faixa_2d() {                           // faixa da linha de base sob a palavra e os nomes, mais a espiga que desce à base
    translate([palavra_x0, -encaixe_prof]) square([x_fim - palavra_x0, encaixe_prof + faixa_altura]);
}

module espinha_2d() {                         // liga os quatro nomes à faixa
    y_topo = faixa_altura + sublinhado_altura + 3 * entrelinha_nomes + tamanho_nomes * 0.75;
    translate([nomes_x - 2.8 - largura_barra / 2, 0]) square([largura_barra, y_topo]);
}

module escrita_2d() { union() { palavra_2d(); nomes_2d(); faixa_2d(); espinha_2d(); } }

// ---------- Peças (posição de impressão) ----------
module escrita() {                            // palavra com prof_palavra, nomes mais rasos; a espiga tem a mesma profundidade da palavra
    union() {
        linear_extrude(prof_palavra) union() { palavra_2d(); faixa_2d(); }
        linear_extrude(prof_nomes) union() { nomes_2d(); espinha_2d(); }
    }
}

module coracao() {                            // parede frontal em z = 0 (para baixo na impressão), aberta atrás (z = prof_coracao)
    difference() {
        linear_extrude(prof_coracao) coracao_2d();
        // cavidade: só as paredes do contorno ficam; o corte embaixo deixa a bandeja aberta para a base
        translate([0, 0, parede_frontal_coracao]) linear_extrude(prof_coracao) {
            coracao_interno_2d(parede_minima);
            // a ponta do coração é fina: abre a passagem da espiga com a largura da corda em y = 0, para o cabo ou a haste passarem
            c = corda_do_coracao();
            translate([luz_x - c / 2 + parede_minima, -encaixe_prof - 1]) square([c - 2 * parede_minima, encaixe_prof + 1 + 4]);
        }
    }
}

module tampa() {                              // fundo em z = 0, rebaixo da luz virado para cima na impressão
    difference() {
        linear_extrude(prof_tampa) coracao_interno_2d(parede_minima + folga_lado);
        // rebaixo da luz: círculo (disco ou cabeça)
        translate([luz_x, luz_y, fundo_tampa]) cylinder(d = luz_rebaixo_diametro, h = luz_rebaixo_altura + 0.01, $fn = 64);
        // canal do cabo (disco) ou da haste (haste) do rebaixo até a borda de baixo
        translate([luz_x - canal_largura / 2, -encaixe_prof - 1, fundo_tampa]) cube([canal_largura, luz_y + encaixe_prof + 1, luz_rebaixo_altura + 0.01]);
    }
}

module base() {
    difference() {
        translate([x_centro, y_centro, 0]) cylinder(d = diametro_base, h = base_espessura);
        // fenda da escrita: a espiga (y de 0 a prof_palavra) entra encaixe_prof
        translate([palavra_x0 - folga_lado, -folga_lado, base_espessura - encaixe_prof - folga_lado])
            cube([x_fim - palavra_x0 + 2 * folga_lado, prof_palavra + 2 * folga_lado, encaixe_prof + folga_lado + 0.01]);
        // sulco do coração: a parte de baixo do coração e da tampa (a corda em y = 0)
        translate([0, z_coracao - folga_lado, base_espessura - encaixe_prof - folga_lado]) linear_extrude(encaixe_prof + folga_lado + 0.01)
            base_sulco_2d();
        // passagem do cabo (disco: sulco até a borda de trás) ou da haste (furo vertical)
        if (luz_tipo == "haste")
            translate([luz_x, haste_y, -1]) cylinder(d = haste_diametro + 1, h = base_espessura + 2, $fn = 48);
        else
            translate([luz_x - canal_largura / 2, haste_y, base_espessura - 2])
                cube([canal_largura, diametro_base, 3]);
    }
}

// corda do coração em y = 0, vista de cima: (x, profundidade) — planta da parede frontal e das duas paredes laterais + tampa
module base_sulco_2d() {
    // a base do coração cortada em y = 0 tem largura c; obtida do próprio 2D do coração
    c = corda_do_coracao();
    translate([luz_x - c / 2 - folga_lado, 0]) square([c + 2 * folga_lado, prof_coracao + 2 * folga_lado]);
}

function corda_do_coracao() =                 // largura do coração em y = 0: as bordas da ponta sobem a 45 graus antes de achatar
    2 * (0 - coracao_ponta_y) / coracao_y_escala;

// ---------- Montagem em pé (referência visual e verificação espacial); x, y, z do quadro em pé ----------
// mapeamento: profundidade local (z) vira y; o 2D (x, y) vira (x, z) com o topo para cima.
module para_em_pe(dy = 0) { translate([0, dy, 0]) multmatrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]]) children(); }

module base_em_pe() { translate([0, 0, -base_espessura]) base(); }   // topo da base em z = 0 (linha de base)

module escrita_em_pe() { para_em_pe() escrita(); }

module coracao_em_pe() { para_em_pe(z_coracao) coracao(); }

module tampa_em_pe() {                        // a tampa encosta atrás, com o rebaixo virado para a frente: inverte a profundidade
    para_em_pe(z_coracao + prof_coracao) mirror([0, 0, 1]) tampa();
}

module montagem_sem_luz() { base_em_pe(); escrita_em_pe(); coracao_em_pe(); tampa_em_pe(); }

module maquete_luz() {                        // o objeto real dentro do rebaixo (medidas do catálogo de componentes)
    zc = z_coracao + prof_coracao - fundo_tampa;                             // face do fundo do rebaixo (profundidade)
    if (luz_tipo == "haste") {
        translate([luz_x, zc - luz_altura, luz_y]) rotate([-90, 0, 0]) cylinder(d = luz_diametro, h = luz_altura, $fn = 64);
        translate([luz_x, haste_y, -base_espessura]) cylinder(d = haste_diametro, h = luz_y + base_espessura, $fn = 32);
    } else {
        translate([luz_x, zc - luz_altura, luz_y]) rotate([-90, 0, 0]) cylinder(d = luz_diametro, h = luz_altura, $fn = 64);
    }
}
