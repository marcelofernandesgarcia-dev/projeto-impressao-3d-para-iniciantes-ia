---
tags: [impressao-3d, estudo, modelo-cc0, 3mf]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: "Estudo do 3MF do modelo Little Cute Cat, print 30 min, No AMS Multiparts (perfil: Sem AMS, várias partes e otimizado) (CC0), aberto no Bambu Studio e fatiado para a A1 mini."
fonte: "arquivo 3MF baixado do MakerWorld pelo Bambu Studio com autorização do usuário em 26/09/2026; leitura por scripts/estudar_3mf.py; fatiamento no Bambu Studio"
---
# Ficha 3MF 01 - Little Cute Cat sem AMS multipeças
Índice: [[Impressão 3D com IA - MOC]] · Síntese: [[Estudo de 5 modelos CC0 no Bambu Studio - análise e lições - 26-09-2026]] · Plano: [[Estudo de técnicas nas referências - análise, comparativo e plano de evolução - 26-09-2026]]

**Status: proposta.** **Fato** = está no arquivo, na página ou no fatiador; **hipótese** = inferência a confirmar. Nada foi impresso.

## Identificação
- **Modelo:** Little Cute Cat, print 30 min, No AMS Multiparts (perfil: Sem AMS, várias partes e otimizado) · **Autor:** Print3DPro.pl (o arquivo registra o nome GlitchMaker) · **MakerWorld:** `1513907-little-cute-cat-print-30min-no-ams-multiparts`
- **Licença:** `CC0` no arquivo e "Creative Commons Public Domain" na página (domínio público).
- **Criado:** 2026-07-17 no BambuStudio-02.07.01.62 · **Origem:** original · **Perfil do autor:** No AMS multiparts and optimized
- **Tipo de cor:** mais de uma cor sem AMS, por peças separadas.
- **Descrição do autor (resumida):** Boost Me Help me grow my project on MakerWorld—click “Boost” and show your support for innovation! 🚀 Your free boost can make a huge difference. Thank you for every Boost! A cute little cat. Perfect for a keychain, figurine, pendant or simply as decoration :) ✅ Super fast 3D printing – the optimized model allows for lightning-fast printing without losing the quality of details. Included in the 3MF...

## Arquivos (fora do Git, no OneDrive pessoal)
- Original intacto: `IMAGENS REFERENCIAS 3D\_modelos_3mf\originais\01_little-cute-cat_no_ams_multiparts.3mf` (7.82 MB)
- Estudo completo em JSON (569 parâmetros): `_modelos_3mf\estudos\01_little-cute-cat.json`
- Projeto fatiado para A1 mini: `_modelos_3mf\projetos_a1mini\01_little-cute-cat_a1mini.3mf`
- O arquivo tem 7 foto(s) do autor e **não inclui G-code** nem código de troca ou pausa por camada.

## Estrutura do arquivo
Três objetos: o gato (`Little+sleep+Cat`, escala 1,0) e dois objetos pequenos `Extract_001` e `Extract_002` (escala 0,9), na **placa 2**, em outro filamento (preto). Duas placas.

Malhas lidas:
- object_3.model: 6.124 triângulos, caixa 5.348 x 4.101 x 4.743 mm
- object_2.model: 6.546 triângulos, caixa 5.256 x 4.463 x 4.922 mm
- object_4.model: 443.102 triângulos, caixa 42.27 x 57.996 x 25.43 mm

## Configurações do autor
| Configuração | Valor no arquivo do autor |
|---|---|
| Impressora (perfil do autor) (`printer_settings_id`) | Bambu Lab P1S 0.4 nozzle |
| Perfil de processo (`print_settings_id`) | 0.20mm Standard @BBL X1C |
| Filamento (perfil) (`filament_settings_id`) | eSUN PLA+ @BBL X1C |
| Altura de camada (mm) (`layer_height`) | 0.2 |
| Camada inicial (mm) (`initial_layer_print_height`) | 0.2 |
| Paredes (`wall_loops`) | 2 |
| Camadas de topo (`top_shell_layers`) | 5 |
| Camadas de base (`bottom_shell_layers`) | 3 |
| Preenchimento (`sparse_infill_density`) | 15% |
| Padrão de preenchimento (`sparse_infill_pattern`) | grid |
| Suporte global (`enable_support`) | 0 |
| Tipo de suporte (`support_type`) | tree(auto) |
| Ângulo limite do suporte (`support_threshold_angle`) | 30 |
| Borda (brim) (`brim_type`) | auto_brim |
| Largura da borda (mm) (`brim_width`) | 5 |
| Passar a ferro (`ironing_type`) | no ironing |
| Posição da costura (`seam_position`) | aligned |
| Gerador de paredes (`wall_generator`) | classic |
| Material (`filament_type`) | PLA |
| Cores declaradas (`filament_colour`) | #FFFFFF, #161616 |
| Temperatura do bico (°C) (`nozzle_temperature`) | 220 |
| Mesa PEI texturizada (°C) (`textured_plate_temp`) | 55 |
| Mesa lisa (°C) (`cool_plate_temp`) | 35 |
| Velocidade parede externa (`outer_wall_speed`) | 200, 350 |
| Velocidade parede interna (`inner_wall_speed`) | 300, 400 |
| Velocidade do preenchimento (`sparse_infill_speed`) | 270, 370 |
| Torre de limpeza (`enable_prime_tower`) | 1 |
| Compensação de pé de elefante (mm) (`elefant_foot_compensation`) | 0.15 |

## Fatiamento
Autor: sem dados de fatiamento no arquivo. **Fatiado por mim para A1 mini:** placa 1 (gato): 7,57 g de modelo + 0,16 g de suporte = 7,73 g, 23 min 55 s de impressão (31 min 19 s no total), 127 camadas, 25,40 mm; placa 2 (dois olhos): 0,16 g, 1 min 31 s (7 min 42 s no total), 15 camadas, 3,00 mm.

## O que se aprende
- **Fato:** a cor sem AMS aqui é **por peças separadas**: o corpo em uma cor e dois detalhes pequenos (5,3 x 4,1 x 4,7 mm e 5,3 x 4,5 x 4,9 mm, antes da escala) em outra, em placa própria. O perfil se chama "Sem AMS, várias partes e otimizado".
- **Fato:** só o objeto do gato tem sobrescritas: suporte ligado e **apenas sobre a mesa**. Global: sem suporte, borda automática, 0,20 mm, 2 paredes, grid 15%.
- **Fato:** malha do gato com **443.102 triângulos** (42,3 x 58,0 x 25,4 mm); os detalhes têm cerca de 6 mil cada.
- **Fato:** a página lista 5 perfis (uma cor, várias partes sem AMS, AMS 2 cores e outros), e o modelo lista a A1 mini.
- **Hipótese:** os detalhes pequenos (olhos) são colados ou encaixados em cavidades da cabeça; o arquivo não traz a montagem.

## Como serve ao projeto
Confirma o que o mapa de técnicas descrevia como "peças separadas": acento pequeno em outra cor, corpo em uma cor só, sem torre de limpeza. **Contraste com o nosso exercício em duas etapas**: lá a figura branca inteira era separada, com 4 peças e bolso; aqui só o detalhe mínimo é separado.

## Limites
- O perfil do autor é de outra impressora quando o modelo não é da A1 mini; os números do fatiador na A1 mini são **estimativas**, não impressão.
- Nada foi impresso; qualidade, folga e resistência reais só com peça impressa.
- A leitura do arquivo não informa a intenção do autor; o que não consta está marcado como hipótese.
