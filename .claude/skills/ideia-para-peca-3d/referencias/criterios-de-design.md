# Critérios de design (o que o ciclo NÃO verifica)

Nascidos da comparação do letreiro FAMÍLIA v2 com as referências (25/09/2026). O ciclo aprova medidas, encaixe e estabilidade;
isto aqui cuida de **aparência, volume e fidelidade**. Aplicar antes de apresentar a peça e antes de subir de M2 para M3
(o ciclo exige o bloco `fidelidade` no `meta.json` para ideias de rascunho ou imagem).

## Perguntas obrigatórias, nove (responder por escrito, olhando a prancha comparativa)
1. **Silhueta:** a forma principal (ex.: o coração) é reconhecível à primeira vista, inteira, com a ponta e as duas curvas? Corte, achatamento ou tampa que descaracterizam a forma reprovam.
2. **Volume:** a referência tem peso visual (letras grossas, bordas suaves, superfície bombeada)? Extrusão reta de 2D com laterais retas lê como "recorte", não como objeto. Preveja chanfro ou arredondamento (`offset`, `minkowski` pequeno, `hull` de esferas) e profundidade coerente com a altura.
3. **Composição:** os elementos se sobrepõem e se ligam como na referência (nomes dentro do coração, coração atrás das letras)? Separar em blocos lado a lado por facilidade de impressão é decisão a declarar ao usuário, não a esconder.
4. **Estilo da letra:** a fonte tem o caráter pedido (cursiva para nomes, letra de forma grossa para a palavra)? Fonte substituta só com aviso e alternativa.
5. **Acabamento visível:** marcas de montagem (fendas, faixas de ligação, espigas) ficam escondidas ou parecem parte do desenho? Faixa de ligação que aparece como degrau ou base "de fábrica" precisa ser desenhada como elemento (placa, plinto) ou removida.
6. **Base e entorno:** existe elemento de fechamento visual (base, placa, moldura) como na referência, com bordas e proporção pensadas?
7. **Detalhes pequenos:** acento, pontos e serifas têm forma limpa (não um polígono solto)? Traço abaixo de 1,2 mm reprova.
8. **Cor e material:** a decisão "translúcido", "brilhante" ou "metal" foi traduzida em técnica (espessura da parede, acabamento, cor por peça), sem prometer o que a impressão de uma cor não entrega?
9. **Face voltada para a mesa (orientação de impressão):** qual face fica na mesa? Arestas e superfícies que ficam voltadas para a mesa levam **chanfro de 45°, não raio** (raio na mesa gera pé de elefante e balanço nas primeiras camadas). Superfície bombeada ou arredondada vai para cima ou para o lado, nunca para a mesa (Guia Mestre do usuário; ver `tecnicas-de-design.md`). Se a peça precisa ficar com a curva na mesa, diga ao usuário e proponha outra orientação ou suporte.

## Como comparar (sempre nesta ordem)
- Renderize o modelo **da mesma vista da referência** (frontal e 3/4, iluminada), não só a vista padrão do OpenSCAD.
- Gere a prancha: `python .claude/skills/ideia-para-peca-3d/scripts/prancha_comparativa.py --ref ... --modelo ... --titulo ...`.
- Liste **as diferenças que você vê** antes de mostrar ao usuário e diga quais são escolha de impressão e quais são falha de design.
- **Mostre nos programas** (OpenSCAD, Bambu Studio) e narre: o usuário aprende vendo cada decisão.

## Sinais de alerta
- Todas as verificações verdes e a peça "não parece com a referência".
- Só uma alternativa foi modelada (mínimo: duas, com a diferença em uma frase cada).
- Dimensões vieram só de estimativa de foto sem escala e o resultado nunca foi posto ao lado da foto.
