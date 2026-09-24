// Placa quadrada com grade de furos. Serve de peça de carga para comparar os motores do OpenSCAD.
// Uso: python scripts/ciclo.py grade_furos --comparar-motores

// ---------- Parâmetros (mm) ----------
parte = "tudo";               // "tudo" (única parte; existe para manter o mesmo contrato do ciclo)
lado = 120;                   // lado da placa quadrada
espessura = 5;                // altura da placa
raio_canto = 6;               // raio dos cantos arredondados
furos_por_lado = 20;          // furos em cada direção (total = furos_por_lado ao quadrado)
diam_furo = 3;                // diâmetro de cada furo
passo = 5.5;                  // distância entre centros de furos vizinhos
margem_minima = 5;            // distância mínima entre um furo e a borda da placa
$fn = 32;

// ---------- Derivados e verificações ----------
vao = (furos_por_lado - 1) * passo + diam_furo;       // largura ocupada pela grade
assert(parte == "tudo", str("parte inválida: ", parte));
assert(lado <= 180, "Peça excede o volume do A1 mini (180 mm)");
assert(vao <= lado - 2 * margem_minima, str("Grade (", vao, " mm) não cabe com a margem mínima na placa de ", lado, " mm"));
assert(passo > diam_furo, "Passo deve ser maior que o diâmetro do furo");

module corpo() {
    linear_extrude(espessura)
        offset(r = raio_canto)
            translate([raio_canto, raio_canto])
                square([lado - 2 * raio_canto, lado - 2 * raio_canto]);
}

difference() {
    corpo();
    inicio = (lado - vao) / 2 + diam_furo / 2;
    for (i = [0 : furos_por_lado - 1], j = [0 : furos_por_lado - 1])
        translate([inicio + i * passo, inicio + j * passo, -0.01])
            cylinder(d = diam_furo, h = espessura + 0.02);
}
