---
tags: [impressao-3d, modelo, letreiro]
criado: 2026-09-24
status: modelado-e-verificado-nao-impresso
tipo: modelo
data: 2026-09-24
resumo: Primeiro letreiro do projeto, feito de um rascunho do usuário: PAPAI grande e "é fo#a!" menor, emendada na base à direita. Texto confirmado pelo usuário como PAPAI (a mensagem trazia "PAPSA").
---
# Letreiro "PAPAI é fo#a!"
Índice: [[Impressão 3D com IA - MOC]] · Módulo: [[Texto unido]] · Registro: [[Registro - Fase 4b - Calibração e análise de STL]] · Estudo: [[Vídeos de referência - 24-09-2026]]

Primeiro letreiro do projeto, feito de um rascunho do usuário: **PAPAI** grande e **"é fo#a!"** menor, emendada na base à direita. Texto confirmado pelo usuário como PAPAI (a mensagem trazia "PAPSA").

| Item | Valor |
|---|---|
| Medidas | 166,6 x 33,8 x 10 mm, uma peça, malha fechada |
| Estrutura | Letras de 10 mm sobre fundo em contorno de 3 mm; PAPAI tamanho 32, frase tamanho 16 |
| Bambu Studio (A1 mini, 0.20 mm, PLA Basic, sem suporte) | 6,70 m, 20,31 g, 43 min 43 s de impressão, 50 min 4 s no total |
| Suporte | Não necessário (0 mm2 de balanço além de 45 graus) |

## Decisões e descobertas
- Letras quase encostadas (espaçamento 0,8): com 0,75 fundiam, mas P e A viravam um bloco ilegível.
- Frase a 1,5 mm do "I": sobreposta, formava um "L".
- **Defeito achado pelo ciclo:** o fundo simples deixava 2 peças (o espaço entre "é" e "fo#a!" tem 5,5 mm, maior que 2 x 1,5 mm). Corrigido com fundo por **fechamento** (dilata e encolhe); teste de regressão criado.
- Duas vistas de cima com luz plana enganaram a leitura ("PAPAL"); a decisão veio de uma imagem inclinada com relevo.

## Pendências
- Estilo do traço: a versão usa fonte (Liberation Sans Bold), **não** o traço do rascunho. Reproduzir o traço exige vetorizar o desenho (Bloco 3).
- Licença da fonte a conferir antes de vender.
- Não impresso (sem impressora); estabilidade em pé não validada.
- Linguagem informal: plataformas de venda podem restringir.

**Referência arquivada (25/09/2026):** [[Rascunho PAPAI (autor)]]; índice em [[00 Índice de referências]].
