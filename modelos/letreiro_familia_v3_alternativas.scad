// Letreiro FAMÍLIA, alternativas de coração e nomes (26/09/2026), a partir da comparação com as referências.
// CONCEITO (M1/M2): serve para comparar aparência com a referência; ainda não passa pelo ciclo de fabricação.
//
//   alt "A": coração CHEIO e bombeado (vermelho translúcido) + nomes em CURSIVA em relevo sobre o coração (preto)
//   alt "B": coração OCO com luz (casca fina, frente bombeada) + nomes em CURSIVA numa PLACA na base (preto)
//   alt "C": coração PLANO com borda chanfrada + nomes em BLOCO gravados e preenchidos (preto)
// Comum: palavra em letra de forma grossa com chanfro na frente; a ligação das letras fica ESCONDIDA na base (espiga sob z = 0).
// Vista "em pé": x para a direita, z para cima, y é a profundidade (o observador fica em y < 0).
// Nomes reais só em params/*.local.json; aqui só marcadores. Fonte cursiva: Segoe Script (Microsoft), uso pessoal; conferir a licença
// antes de vender (pendência no cofre).
use <../lib/texto_unido.scad>
include <../lib/padroes.scad>

alt = "A";                          // "A", "B" ou "C"
parte = "montado";                  // "montado" (com cores), "base", "palavra", "coracao", "nomes"
palavra = "FAMILIA";
nomes = ["NOME1", "NOME2", "NOME3", "NOME4"];
fonte_palavra = "Liberation Sans:style=Bold";
fonte_bloco = "Liberation Sans Narrow:style=Bold";
fonte_cursiva = "Segoe Script:style=Bold";
tamanho_palavra = 17.6;             // altura das letras 16,8 mm (H)
espacamento_palavra = 1.05;
palavra_x0 = 1.64;                  // início e fim da palavra com a fonte acima (medido em 25/09/2026)
palavra_x1 = 101.1;
prof_palavra = 14;
chanfro = 1.4;
espiga = 3;                         // quanto a palavra desce na base
acento_x = 57.57;                   // centro da haste do I (medido)
acento_topo_i = 16.82;

diametro_base = 170;
base_espessura = 6;

// ---------- medidas por alternativa ----------
coracao_w = alt == "A" ? 80 : alt == "B" ? 82.6 : 76;
coracao_h = alt == "A" ? 72 : alt == "B" ? 52 : 68;
coracao_x = alt == "A" ? 62 : alt == "B" ? 69 : 66;             // borda esquerda do coração
coracao_ponta_y = alt == "A" ? 6 : alt == "B" ? 4 : 5;          // a ponta encosta atrás das letras
coracao_prof = alt == "A" ? 26 : alt == "B" ? 30 : 9;
raio_bombeado = alt == "C" ? 0 : 7;                            // arredondamento da frente
parede = 1.2;
relevo_nomes = 1.6;
gravacao = 1.2;

// ---------- formas 2D ----------
module coracao_2d(w, h) {           // ponta em (0,0); largura w, altura h
    lado = 1;
    sx = w / (1.707 * lado);
    sy = h / (1.5607 * lado);
    scale([sx, sy]) union() {
        rotate(45) square(lado);
        translate([-0.3536 * lado, 1.0607 * lado]) circle(d = lado, $fn = 96);
        translate([ 0.3536 * lado, 1.0607 * lado]) circle(d = lado, $fn = 96);
    }
}

module coracao_colocado_2d() { translate([coracao_x + coracao_w / 2, coracao_ponta_y]) coracao_2d(coracao_w, coracao_h); }

module acento_2d() {                // acento agudo limpo: barra inclinada de pontas redondas, separada do I
    hull() {
        translate([acento_x - 1.2, acento_topo_i + 3.2]) circle(d = 2.6, $fn = 24);
        translate([acento_x + 3.2, acento_topo_i + 7.6]) circle(d = 2.6, $fn = 24);
    }
}

module palavra_2d() { texto_unido_2d(palavra, tamanho_palavra, fonte_palavra, espacamento_palavra); }

// ---------- 3D: extrusão com chanfro na frente (z = 0 é a frente; a profundidade cresce para trás) ----------
module extrude_chanfrado(d, c) {
    n = 3;
    translate([0, 0, c]) linear_extrude(d - c) children();
    for (i = [0 : n - 1])
        translate([0, 0, c * i / n]) linear_extrude(c / n + 0.01) offset(delta = -c * (n - i) / n) children();
}

// coração bombeado: a frente é arredondada com raio r (perfil de quarto de círculo por fatias)
module bombeado(d, r) {
    n = 10;
    translate([0, 0, r]) linear_extrude(d - r) children();
    for (i = [0 : n - 1]) {
        z0 = r * i / n;
        recuo = r - sqrt(max(r * r - (r - z0) * (r - z0), 0));
        translate([0, 0, z0]) linear_extrude(r / n + 0.01) offset(delta = -recuo) children();
    }
}

// mapeia (x, y, z) 2D+extrusão -> (x, z, y): o 2D fica em pé e a profundidade vai para trás (y)
module em_pe(dy = 0) {
    translate([0, dy, 0]) multmatrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]]) children();
}

// ---------- peças ----------
module base() {
    y_centro = (prof_palavra + coracao_prof) / 2 + (alt == "B" ? -6 : 0);
    difference() {
        translate([(palavra_x0 + coracao_x + coracao_w) / 2, y_centro, -base_espessura])
            cylinder(d1 = diametro_base - 6, d2 = diametro_base, h = base_espessura, $fn = 128);
        // fenda da espiga da palavra (fica escondida sob as letras)
        translate([palavra_x0 - 0.2, -0.2, -espiga - 0.2]) cube([palavra_x1 - palavra_x0 + 0.4, prof_palavra + 0.4, espiga + 0.21]);
    }
}

module palavra_peca() {
    em_pe() {
        extrude_chanfrado(prof_palavra, chanfro) palavra_2d();
        translate([0, 0, 0]) linear_extrude(prof_palavra) translate([palavra_x0, -espiga]) square([palavra_x1 - palavra_x0, espiga + 0.5]);
    }
    em_pe() translate([0, 0, 2]) linear_extrude(prof_palavra - 4) acento_2d();     // acento separado, colado
}

module coracao_peca() {
    em_pe(prof_palavra) {
        if (alt == "A") bombeado(coracao_prof, raio_bombeado) coracao_colocado_2d();
        else if (alt == "B") difference() {
            bombeado(coracao_prof, raio_bombeado) coracao_colocado_2d();
            translate([0, 0, parede + 0.01]) linear_extrude(coracao_prof) offset(delta = -parede) coracao_colocado_2d();
        }
        else extrude_chanfrado(coracao_prof, 1.6) coracao_colocado_2d();
    }
}

// centro do coração e da área dos nomes
cx = coracao_x + coracao_w / 2;
cy = coracao_ponta_y + coracao_h * 0.56;

module nomes_cursiva_2d(tam) {
    for (i = [0 : 3]) translate([0, (3 - i) * tam * 1.35 - 1.5 * tam * 1.35])
        text(nomes[i], size = tam, font = fonte_cursiva, halign = "center", valign = "center");
}

module nomes_peca() {
    if (alt == "A")             // relevo sobre a frente do coração (z = 0 é o ponto mais alto da cúpula)
        em_pe(prof_palavra - relevo_nomes + 0.2) translate([cx, cy]) linear_extrude(relevo_nomes + 0.2) nomes_cursiva_2d(6.4);
    else if (alt == "B")        // placa preta na base, à frente da palavra; nomes em relevo VERMELHO (só há preto e vermelho)
        translate([10, -24, 0]) {
            color([0.06, 0.06, 0.07]) linear_extrude(2) offset(r = 2) square([140, 12], center = false);
            color([0.86, 0.10, 0.12]) translate([0, 0, 1.9]) linear_extrude(relevo_nomes)
                translate([70, 6]) text(str(nomes[0], "  ", nomes[1], "  ", nomes[2], "  ", nomes[3]), size = 4.2, font = fonte_cursiva,
                                        halign = "center", valign = "center");
        }
    else                        // gravados no coração plano e preenchidos em preto
        em_pe(prof_palavra) translate([0, 0, 0.0]) {
            translate([cx, cy]) for (i = [0 : 3])
                translate([0, (3 - i) * 9.2 - 13.8, -0.05]) linear_extrude(gravacao + 0.05)
                    text(nomes[i], size = 6.2, font = fonte_bloco, halign = "center", valign = "center");
        }
}

// ---------- saída ----------
if (parte == "base") base();
else if (parte == "palavra") palavra_peca();
else if (parte == "coracao") coracao_peca();
else if (parte == "nomes") nomes_peca();
else {
    color([0.62, 0.62, 0.66]) base();
    color([0.06, 0.06, 0.07]) palavra_peca();
    color([0.86, 0.10, 0.12, 0.62]) coracao_peca();
    color([0.06, 0.06, 0.07]) nomes_peca();
}
