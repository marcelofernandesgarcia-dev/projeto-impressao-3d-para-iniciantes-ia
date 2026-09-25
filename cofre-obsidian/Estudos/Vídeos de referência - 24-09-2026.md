---
tags: [impressao-3d, estudo, videos]
criado: 2026-09-24
atualizado: 2026-09-24
status: para-validacao
tipo: estudo
data: 2026-09-24
resumo: Aprendizados de vídeos de referência sobre letreiros e OpenSCAD; as transcrições são legendas automáticas e os valores citados não foram confirmados por fonte oficial.
---
# Vídeos de referência: aprendizados e integração
Índice: [[Impressão 3D com IA - MOC]] · Plano: [[Plano de Ação - Impressão 3D]] · Licença: [[Licenciamento e venda de modelos 3D]] · Biblioteca: [[Registro - Fase 4 - Biblioteca de módulos]]

## Fontes (transcrição completa lida em 7 dos 8 vídeos; o vídeo 3 foi retirado do estudo por decisão do usuário)
| # | Vídeo | Canal | Duração |
|---|---|---|---|
| 1 | Edite impressões 3D sem saber modelar (Mesh Boolean) | 3D Print Academy | 10:42 |
| 2 | Replicar uma peça com IA, sem scanner | Zoom Digital | 12:54 |
| 3 | Clipe 2D→3D (anúncio) | Anúncio | 0:40 (fora do estudo) |
| 4 | Miniaturas 3D com IA (grátis) | Santu | 12:53 |
| 5 | Miniatura do seu pet | Impressionado3D | 15:13 |
| 6 | Como ganhar dinheiro com impressora 3D | 3D Geek Show | 15:09 (publicado em 2020) |
| 7 | Troféu 3D com IA + fatiador | Unipedia 3D | 28:24 |
| 8 | Letreiros 3D multipartes no fatiador | Unipedia 3D | 22:36 |

Limite: transcrições são legendas automáticas (erros de reconhecimento). Valores numéricos citados foram lidos do texto; nenhum foi confirmado por fonte oficial.

## Aprendizados
1. **Encaixe: compensação do fatiador (vídeos 7 e 8).** "Compensação de furo" cresce o perímetro interno (positivo); "compensação de contorno" encolhe o externo (negativo). Faixa citada: 0,1 a 0,2 mm por lado ("conservador: 0,2"); o vídeo 7 usa 0,15. Aplica-se por objeto, no plano XY, **só na peça que entra**; na peça que recebe, não, para não dobrar a folga. O plástico encolhe, por isso a tolerância. Os perfis do A1 mini têm `xy_hole_compensation` e `xy_contour_compensation` (verificado nos arquivos do programa).
2. **Encaixe: "parte negativa" em vez de booleana (vídeos 7 e 8).** A parte negativa (tipo de alteração do objeto) é preferida porque a Mesh Boolean pode falhar quando as faces coincidem; se usar booleana, o objeto de corte deve sair um pouco para fora. A ferramenta Alinhar (face superior) evita erro de posição. O autor relata que a compensação deixou de funcionar em parte negativa após uma atualização.
3. **Multicor sem AMS (vídeo 7).** Cada cor é uma peça; imprimem-se as cores em mesas separadas, **viradas com a face para a mesa** (acabamento da placa PEI), com alturas diferentes por peça (letras 8 mm, coroa 6 mm, fundo 5 mm) e encaixe na base. Pontes grandes na base exigiriam suporte, então a base não é virada.
4. **Texto como ferramenta (vídeo 8).** Espaçamento negativo funde letras em uma peça só; letras devem ser alinhadas pela base; unir com booleana e tratar como um objeto. Pontes pequenas dispensam suporte. Espessura típica de letreiro: 20 mm; encaixe de 10 mm com 5 mm dentro e 5 fora. Verificado por nós: `text(spacing=...)` do OpenSCAD encurta a largura de forma linear (0,8 → 24,82 mm; 0,6 → 20,65 mm; 1,0 → 28,98 mm).
5. **Imagem para 3D por IA (vídeos 2, 4 e 5).** Entrada com **várias vistas (frente, lado, costas)** melhora o resultado; sombra na imagem vira base indesejada; costas mal geradas viram defeito (patas coladas, mão bugada); corrigir a imagem e gerar de novo. **A escala vem errada:** o Bambu Studio pergunta se converte para milímetros; mede-se uma dimensão real com paquímetro (altura de 122 mm) e reescala-se uniformemente; as demais dimensões conferidas erraram cerca de 1 mm.
6. **Licença e privacidade nos serviços de IA (vídeo 5).** No plano gratuito do gerador citado, a licença fica **CC BY 4.0 e o resultado é público**; privado é pago. O vídeo também sugere criar vários e-mails para ganhar créditos, o que viola termos de uso e não deve ser feito. Consequência para o projeto: **desenhos da filha não vão a plano gratuito de serviço externo.**
7. **Arte 2D imprimível (vídeo 7).** Regras do prompt: cores chapadas (até 6), contornos grossos, alto contraste, sem degradê, sombra, textura ou transparência, todos os elementos conectados, sem detalhes finos, silhueta externa única e contínua, fundo branco.
8. **Silhueta extrudada (vídeo 6, de 2020).** Imagem em preto e branco → SVG (modo monocromático) → extrusão → STL, com 3 mm de espessura. Verificado por nós: `linear_extrude(import("x.svg"))` funciona no OpenSCAD instalado. O vídeo baixa imagens do Google Imagens: risco de direito autoral, não seguir.
9. **Peças grandes (vídeo 6).** Cortar o modelo, montar sobre superfície plana, colar (cola de cano PVC para ABS, cola universal para PLA), massa e lixa (80, 150, 400) e pintura em spray.
10. **Acabamento e configurações (vídeos 4 e 5).** Altura de camada 0,16 mm para miniaturas detalhadas; preenchimento 5% (15% em encomenda, pelo peso percebido); inclinar a figura para trás para captar o rosto, com suporte na parte de baixo; escala uniforme (72 → 100 mm); tempo de 2 h 26 min para cerca de 7 cm; tinta acrílica ou canetinha, primer, verniz, resina UV nos olhos; base colada.
11. **Riscos de propriedade intelectual (vídeos 4, 6 e o anúncio):** celebridades, Simpsons, Dragon Ball e imagens do Google. Incompatível com a regra do projeto.
12. **Recursos no Bambu Studio 2.8.4.57:** `Mesh Boolean`, `Add SVG`, `Emboss`, `Assemble`, `Merge` existem no binário; uso ainda não testado.

## Melhorias e plano de integração
Ver a resposta da sessão (itens 1 a 9) e as decisões do usuário registradas abaixo quando validadas.