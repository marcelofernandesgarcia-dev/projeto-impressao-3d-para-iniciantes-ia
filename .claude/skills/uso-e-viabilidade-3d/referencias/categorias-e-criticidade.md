# Categorias de peça e criticidade

A criticidade (C0 a C3) e a tabela de categorias são **proposta do projeto** (estudo de 24/09/2026), não de norma. Servem para calibrar o rigor.

**C0** decorativa · **C1** uso leve doméstico · **C2** função com carga ou uso repetido · **C3** segurança, saúde, alimento, crianças ou veículo em movimento.

| Categoria | Exemplos | Crit. | Requisitos-chave | Falhas típicas | Verificações |
|---|---|---|---|---|---|
| 1 Decorativas e sinalização | letreiros, chaveiros, arte em camadas | C0 | fidelidade visual, estabilidade em pé, cor por peça | parecer diferente da ideia, tombar | ciclo, prancha comparativa |
| 2 Organizadores e utensílios | divisórias, ganchos | C1 | caber o objeto, carga leve | medida errada do objeto, empenar | cena com o objeto, folga mínima |
| 3 Suportes e fixações | celular, câmera, tela | C1 a C3 | retenção, acesso a portas e botões, caminho da cinta, instalar e retirar | soltar, fluir, quebrar entre camadas, cobrir a câmera | retenção por varredura, zonas livres, FMEA |
| 4 Caixas, tampas, invólucros | caixa de eletrônica | C1 a C2 | ajuste da tampa, furos, ventilação, cabos | encaixe apertado, calor preso | fatia de teste, empilhamento de tolerância |
| 5 Reposição e reparo | botão, tampa de bateria | C1 a C2 | cotas do original, esforço, material compatível | medir o original errado | gabarito 1:1 contra o original |
| 6 Mecanismos e articulados | dobradiças, engrenagens, print-in-place | C2 | folga de movimento, curso, atrito | fundir as partes, desgaste | varredura de movimento, fatia de folga |
| 7 Gabaritos e guias | guia de furação | C1 a C2 | repetibilidade, rigidez | deformar, perder a referência | zonas de contato, medição com peça real |
| 8 Contato com alimentos | cortador, medidor | C3 | superfície limpável, material adequado | linhas de camada acumulam resíduo; bico de latão pode ter chumbo (fontes) | **Informação normativa não localizada na base de conhecimento atualizada.** |
| 9 Vestíveis, ortopédicos, pele | pulseira, órtese | C3 | ajuste ao corpo, alergia, arestas | lesão, irritação, quebra | **Informação normativa não localizada na base de conhecimento atualizada.** Exigir orientação profissional |
| 10 Brinquedos e itens infantis | peças pequenas | C3 | sem peça pequena solta, arestas | engasgo, fragmento pontiagudo | **Informação normativa não localizada na base de conhecimento atualizada.** |
| 11 Modelos, miniaturas, cosplay | bustos, adereços | C0 a C1 | divisão em partes, colagem, escala | emenda visível, peça acima de 180 mm | divisão e encaixe de colagem |
| 12 Veículos e exterior | suporte de moto, clipe de carro | C2 a C3 | calor, sol (UV), vibração, chuva, segurança em movimento | amolecer, afrouxar, quebrar em movimento | teste de calor, FMEA, teste parado antes de rodar |
| 13 Eletrônica com calor ou energia | caixas, suportes de placa | C2 | temperatura máxima, isolamento, acesso | deformar por calor, curto | zonas livres, teste térmico |

## Regras
- Em dúvida entre dois níveis, adote o **mais alto**.
- **C3 nunca** vai a uso só com este método: exige revisão humana externa e base normativa. Sem base: `Informação normativa não localizada na base de conhecimento atualizada.` e a peça fica no máximo em M3.
- Uma peça pode mudar de criticidade quando o contexto muda (o mesmo suporte é C1 numa mesa e C3 numa moto em movimento). A criticidade vale para o **uso declarado** na ficha.
