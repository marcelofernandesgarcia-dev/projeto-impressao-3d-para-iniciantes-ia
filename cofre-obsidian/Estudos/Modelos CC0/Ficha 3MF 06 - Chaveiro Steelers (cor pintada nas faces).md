---
tags: [impressao-3d, estudo, modelo-cc0, 3mf]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: "Estudo do 3MF do Chaveiro Steelers (CC0): as 'duas mudanças de cor' vêm de cor pintada nas faces, não de pausa de camada."
fonte: "arquivo 3MF baixado do MakerWorld pelo Bambu Studio em 26/09/2026 (E1b); leitura por scripts/estudar_3mf.py; fatiamento no Bambu Studio"
---
# Ficha 3MF 06 - Chaveiro Steelers (cor pintada nas faces)
Índice: [[Impressão 3D com IA - MOC]] · Síntese: [[Estudo de 5 modelos CC0 no Bambu Studio - análise e lições - 26-09-2026]] · Par: [[Ficha 3MF 07 - Anjo com pausa de camada]]

**Status: proposta.** **Fato** = está no arquivo, na página ou no fatiador; **hipótese** = inferência a confirmar. Nada foi impresso.

## Identificação
- **Modelo:** Pittsburgh Steelers Keychain, 2 color changes, 25 min · **Autor:** 2093DPrinting · **MakerWorld:** `954912-pittsburgh-steelers-keychain-2-color-changes-25min`
- **Licença:** `CC0` no arquivo e "Creative Commons Public Domain" na página. O logotipo de time é marca de terceiro: só serve de estudo, sem uso comercial.
- **Criado:** 2025-03-21 no BambuStudio-01.10.02.73 · **Perfil do autor:** 0.2mm layer, 2 walls, 15% infill · impressora do autor: A1 (`N2S`).
- **Tipo de cor:** duas cores (preto e amarelo) em uma placa, 25 min, 5,56 g (fatiamento do autor).

## Arquivos (fora do Git, no OneDrive pessoal)
- Original intacto: `_modelos_3mf\originais\06_steelers-key-chainbasic.3mf` · estudo em JSON: `_modelos_3mf\estudos\06_steelers.json`
- Não fatiado para A1 mini nesta sessão (fatiado na A1 do próprio arquivo, só para leitura).

## O que o arquivo mostra (fato)
- **Não há `custom_gcode_per_layer.xml`**: nenhuma pausa nem troca por camada gravada. A régua de camadas do Bambu Studio não mostra marcador.
- Um objeto, uma peça (`steelers-key-chain.stl`, extrusora 2 = preto), malha de 13.186 triângulos, caixa 62,1 x 21,4 x 4,0 mm.
- **A cor está pintada nos triângulos** (`paint_color`): 886 triângulos com valor `4` (amarelo), todos no plano z = 2,0 mm, ou seja, só a **face de cima das letras**; 12.300 com valor `8` (preto). O fatiador leva a cor da face pintada para as camadas de topo.
- Fatiado no Bambu Studio: **2 trocas de filamento**, 15 min 53 s de impressão, 22 min 44 s no total (com preparo). Há torre de limpeza (`enable_prime_tower` = 1, largura 35) e consumo total de 1,39 m de preto e 0,33 m de amarelo (com torre e descarte).
- `machine_pause_gcode` da A1 = `M400 U1`.

## Lição da ficha
- "2 mudanças de cor" no título **não** quer dizer pausa de camada: aqui é pintura por face. Para conferir a técnica, olhar o 3MF (`paint_color` versus `custom_gcode_per_layer.xml`).
- Pintar só a face de cima de um relevo de dois níveis dá letra amarela sobre base preta com pouco material da cor de destaque (0,35 m de 1,86 m no fatiamento do autor).
- **Hipótese:** sem AMS, a troca de filamento pintada por face pediria troca manual a cada mudança; não foi testado.
