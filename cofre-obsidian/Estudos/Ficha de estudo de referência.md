---
tags: [impressao-3d, estudo, modelo-de-documento]
criado: 2026-09-26
status: ativo
tipo: guia
data: 2026-09-26
resumo: Ficha padrão para estudar uma referência visual (imagem, modelo ou vídeo) antes de modelar: o que se vê, técnica provável, o que aplicar e o que não se sabe.
---
# Ficha de estudo de referência
Índice: [[Impressão 3D com IA - MOC]] · Acervo: [[Referências web - índice]] · Síntese: [[Mapa de técnicas de cor e relevo]]

Motivo (decisão do usuário em 26/09/2026): o teste do robozinho mostrou que faltavam referências e estudo antes de modelar. Preencha uma ficha por referência **antes** de criar o modelo. Regra do projeto: nada de medida, norma ou resultado sem fonte; o que for inferência entra como **hipótese**.

## Campos (copie e preencha)
```
### <nome curto da referência>
- Nota/arquivo: [[nota da referência]] (tema, fonte, link, direitos)
- Tipo da imagem: gráfica (poucas formas, alto contraste, traços uniformes) | ilustração com gradientes e detalhes | foto de peça real | render
- O que se vê (só o visível): formas, cores, relevo, borda, texto, argola/aba, acabamento
- Cores (contagem visível): 1 | 2 | 3 ou mais; onde cada cor aparece (base, relevo, linha, texto, peças separadas)
- Técnica provável: relevo por altura | peças separadas coladas ou encaixadas | linha/filete em relevo | inlay | litofania | filamento multicolor | uma cor com textura/forma
- Evidência da técnica: título ou descrição da fonte (cite) | visto na imagem | inferência (hipótese)
- Precisa de: AMS | pausa de camada | peças separadas | nada além de uma cor  (para a A1 mini de uma cor)
- Parâmetros observáveis: só o que a fonte informa (com unidade); senão, "não informado"
- O que o projeto pode aplicar: técnica, critério, moldura, espessura mínima (provisória)
- Riscos: parede fina, peça solta, balanço, lascas, cor que não sai em uma cor
- Direitos: de terceiros; só referência, uso pessoal, sem redistribuir
- Decisão do usuário: (aplicar | descartar | testar) e data
```

## Perguntas de portão (antes de modelar a partir de uma imagem)
1. A imagem é **gráfica** ou uma ilustração cheia de detalhes? Ilustração precisa ser simplificada à mão; extração automática de contornos não serviu (26/09/2026).
2. Quantas cores a técnica exige e a impressora do usuário (uma cor, sem AMS) consegue? Se precisar de mais cores, é pausa de camada (ainda **a validar**) ou peças separadas.
3. Há traço ou peça mais fina que 1,2 mm (parede mínima do projeto)? Engrosse, funda ou retire.
4. Há peça solta? Prefira arte por cima de uma base a encaixes com muitas peças pequenas.
5. O que a referência tem que o modelo não terá? Diga ao usuário antes de mostrar.
