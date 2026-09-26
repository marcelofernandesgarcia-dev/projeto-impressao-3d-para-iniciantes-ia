---
tags: [impressao-3d, estudo, modelo-cc0, 3mf]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: "Estudo do 3MF do modelo Articulating shark keychain (Quick print) (CC0), aberto no Bambu Studio e fatiado para a A1 mini."
fonte: "arquivo 3MF baixado do MakerWorld pelo Bambu Studio com autorização do usuário em 26/09/2026; leitura por scripts/estudar_3mf.py; fatiamento no Bambu Studio"
---
# Ficha 3MF 03 - Tubarão articulado chaveiro
Índice: [[Impressão 3D com IA - MOC]] · Síntese: [[Estudo de 5 modelos CC0 no Bambu Studio - análise e lições - 26-09-2026]] · Plano: [[Estudo de técnicas nas referências - análise, comparativo e plano de evolução - 26-09-2026]]

**Status: proposta.** **Fato** = está no arquivo, na página ou no fatiador; **hipótese** = inferência a confirmar. Nada foi impresso.

## Identificação
- **Modelo:** Articulating shark keychain (Quick print) · **Autor:** jdbjosh · **MakerWorld:** `965393-articulating-shark-keychain-quick-print`
- **Licença:** `CC0` no arquivo e "Creative Commons Public Domain" na página (domínio público).
- **Criado:** 2025-01-26 no BambuStudio-01.10.01.50 · **Origem:** original · **Perfil do autor:** 0.2mm layer, 2 walls, 15% infill
- **Tipo de cor:** uma cor, articulado sem montagem (print-in-place).
- **Descrição do autor (resumida):** Articulating shark keychain. Print in place Boost Me Boosts are appreciated! Thank you.

## Arquivos (fora do Git, no OneDrive pessoal)
- Original intacto: `IMAGENS REFERENCIAS 3D\_modelos_3mf\originais\03_articulating-shark-keychain.3mf` (0.64 MB)
- Estudo completo em JSON (368 parâmetros): `_modelos_3mf\estudos\03_articulating-shark.json`
- Projeto fatiado para A1 mini: `_modelos_3mf\projetos_a1mini\03_articulating-shark_a1mini.3mf`
- O arquivo tem 4 foto(s) do autor e **não inclui G-code** nem código de troca ou pausa por camada.

## Estrutura do arquivo
Um objeto, uma peça (`tiburon articulado.stl`), escala 1,0, deitado (deslocamento em Z de 3,2 mm, metade da altura). **Malha leve: 7.920 triângulos**, 106,4 x 38,9 x 6,4 mm.

Malhas lidas:
- object_1.model: 7.920 triângulos, caixa 106.413 x 38.891 x 6.4 mm

## Configurações do autor
| Configuração | Valor no arquivo do autor |
|---|---|
| Impressora (perfil do autor) (`printer_settings_id`) | Bambu Lab A1 mini 0.4 nozzle |
| Perfil de processo (`print_settings_id`) | 0.20mm Standard @BBL A1M |
| Filamento (perfil) (`filament_settings_id`) | Generic PLA @BBL A1M |
| Altura de camada (mm) (`layer_height`) | 0.2 |
| Camada inicial (mm) (`initial_layer_print_height`) | 0.2 |
| Paredes (`wall_loops`) | 2 |
| Camadas de topo (`top_shell_layers`) | 5 |
| Camadas de base (`bottom_shell_layers`) | 3 |
| Preenchimento (`sparse_infill_density`) | 15% |
| Padrão de preenchimento (`sparse_infill_pattern`) | grid |
| Suporte global (`enable_support`) | 0 |
| Tipo de suporte (`support_type`) | normal(auto) |
| Ângulo limite do suporte (`support_threshold_angle`) | 30 |
| Borda (brim) (`brim_type`) | auto_brim |
| Largura da borda (mm) (`brim_width`) | 5 |
| Passar a ferro (`ironing_type`) | no ironing |
| Posição da costura (`seam_position`) | aligned |
| Gerador de paredes (`wall_generator`) | classic |
| Material (`filament_type`) | PLA |
| Cores declaradas (`filament_colour`) | #FFFFFF |
| Temperatura do bico (°C) (`nozzle_temperature`) | 220 |
| Mesa PEI texturizada (°C) (`textured_plate_temp`) | 65 |
| Mesa lisa (°C) (`cool_plate_temp`) | 35 |
| Velocidade parede externa (`outer_wall_speed`) | 200 |
| Velocidade parede interna (`inner_wall_speed`) | 300 |
| Velocidade do preenchimento (`sparse_infill_speed`) | 270 |
| Torre de limpeza (`enable_prime_tower`) | 1 |
| Compensação de pé de elefante (mm) (`elefant_foot_compensation`) | 0 |

## Fatiamento
Autor (A1 mini, id `N1`): 7,21 g, 2,42 m, 2126 s (35 min 26 s), sem suporte. **Refatiado por mim na A1 mini:** os mesmos 7,21 g e 2,42 m; 28 min 27 s de impressão e 34 min 52 s no total; 32 camadas, 6,40 mm.

## O que se aprende
- **Fato:** o perfil do autor já é da **A1 mini** (`0.20mm Standard @BBL A1M`, filamento Generic PLA) e o fatiamento se **reproduz exatamente** aqui: peso e comprimento iguais.
- **Fato:** sem suporte, borda automática, mesa lisa a 60 a 65 °C, 2 paredes, grid 15%. A página cita um segundo perfil de "Resistência" (4 paredes, 20%).
- **Fato:** a peça articulada é **uma malha só**, sem partes separadas; as juntas existem dentro da geometria.
- **Hipótese:** o vão entre segmentos é a folga de print-in-place; não foi medido. Uma análise da malha poderia medi-lo.

## Como serve ao projeto
Bom exercício futuro de **articulação sem montagem**. Nada de cor. Um chaveiro de 106 mm é grande; serve para estudar folga e chanfro de junta, ligado à lição do suporte de bolso (chanfro no vão).

## Limites
- O perfil do autor é de outra impressora quando o modelo não é da A1 mini; os números do fatiador na A1 mini são **estimativas**, não impressão.
- Nada foi impresso; qualidade, folga e resistência reais só com peça impressa.
- A leitura do arquivo não informa a intenção do autor; o que não consta está marcado como hipótese.
