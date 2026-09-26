# Briefing de peça (uma página)

Formulário de pedido de peça, preenchido no **início** de cada peça nova, antes da etapa "entender". Nasceu dos cinco elementos do prompt para CAD do Guia Mestre do usuário (papel, contexto, dimensões, saída, restrições), com as restrições do nosso projeto já preenchidas. Quem preenche: o usuário diz o que sabe; o assistente completa o que for padrão e **lista as suposições** (modo rápido). Nada é criado antes da confirmação.

**Peça:** ______ **Data:** ______ **Uso:** pessoal (regra do projeto) **Autor da ideia:** usuário / filha / outro: ______

## 1. Papel
O assistente atua como projetista de peças FDM e de código OpenSCAD paramétrico, seguindo as skills do projeto (`openscad-parametrico`, `ideia-para-peca-3d`, `uso-e-viabilidade-3d`, `acompanhamento-visual`).

## 2. Contexto
| Campo | Valor padrão do projeto | Desta peça |
|---|---|---|
| Software | OpenSCAD 2025.09, motor Manifold; fatiador Bambu Studio | |
| Impressora | Bambu Lab A1 mini (cama 180 x 180 x 180 mm), **uma cor**, sem AMS | |
| Bico e camada | 0,4 mm; 0,20 mm | |
| Material | PLA (padrão) | |
| Onde a peça fica e quem usa | | |
| Referência arquivada | nome da nota em `Referências/` (rascunho, desenho ou imagem) | |
| Criticidade e maturidade alvo | C0 a C3; M2 (rascunho) até M5 (validada em uso) | |

## 3. Dimensões e componentes
| Item | Medida | Natureza (medido / informado / estimado / hipótese) | Fonte |
|---|---|---|---|
| | | | |

Componentes reais (celular, cinta, luz, parafuso): medir ou pedir a medida; **nunca inventar**. Medida padrão de norma ou de fabricante (rosca, bocal): só com fonte citada e consultada na sessão, registrada como "informado". Valor não conhecido vira "hipótese" no catálogo de componentes e limita a maturidade.

## 4. Saída desejada
- Arquivo `modelos/<nome>.scad` com parâmetros no topo (unidade em mm), partes selecionáveis por `parte`, `params/<nome>.json`, `.esperado.json`, `.meta.json` e, se houver função de uso, `.requisitos.json`.
- Geometria em **STL** (do OpenSCAD); o projeto do fatiador (cores, filamento, placas) em **3MF salvo pelo Bambu Studio**: um 3MF gerado fora dele abre só com a geometria.
- Nomes reais de pessoas só em `params/*.local.json` (fora do Git).
- Apresentação nos programas (OpenSCAD e Bambu Studio), com narração, a cada criação ou alteração.

## 5. Restrições de fabricação (já valem)
| Regra | Valor | Onde está |
|---|---|---|
| Parede mínima | 1,2 mm | `config/projeto.json` |
| Saliência sem suporte | até 45° | `config/projeto.json` |
| Cabe na cama | 180 mm | `config/projeto.json` |
| Folga por tipo de encaixe (diametral) | press 0,15; close 0,25; slide 0,30; loose 0,40 mm (informada; confirmar com a placa de calibração) | `lib/padroes.scad`, `folga_do_tipo()` |
| Furo horizontal | `furo_gota()` | `lib/furos.scad` |
| Cortes | `extra` de 1 mm além das faces; subtrações por último (abordagem do escultor) | skill `openscad-parametrico` |
| Faces na mesa | chanfro de 45°, não raio | `criterios-de-design.md` |
| Cores | uma cor por impressão; só as cores disponíveis: ______ | `cores-e-acabamentos.md` |
| Estabilidade em pé | tombamento mínimo 15° (provisório) | `config/projeto.json` |

## 6. Suposições do assistente (modo rápido)
Lista do que o assistente assumiu por falta de informação. O usuário confirma, corrige ou responde:
1.

## 7. Dúvidas (no máximo quatro)
1.

## 8. Portões antes de apresentar
Ciclo verde (`python scripts/ciclo.py <modelo>`), requisitos, 4 vistas (`python scripts/vistas.py`), comparação com a referência e critérios de design (etapa 6b), sempre **antes** de dizer que a peça está boa.

**Aguardando a sua confirmação antes de criar qualquer arquivo.**
