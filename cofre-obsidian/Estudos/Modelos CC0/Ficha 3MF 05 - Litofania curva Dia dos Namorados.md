---
tags: [impressao-3d, estudo, modelo-cc0, 3mf]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: "Estudo do 3MF do modelo Valentines Day curved lithophane (CC0), aberto no Bambu Studio e fatiado para a A1 mini."
fonte: "arquivo 3MF baixado do MakerWorld pelo Bambu Studio com autorização do usuário em 26/09/2026; leitura por scripts/estudar_3mf.py; fatiamento no Bambu Studio"
---
# Ficha 3MF 05 - Litofania curva Dia dos Namorados
Índice: [[Impressão 3D com IA - MOC]] · Síntese: [[Estudo de 5 modelos CC0 no Bambu Studio - análise e lições - 26-09-2026]] · Plano: [[Estudo de técnicas nas referências - análise, comparativo e plano de evolução - 26-09-2026]]

**Status: proposta.** **Fato** = está no arquivo, na página ou no fatiador; **hipótese** = inferência a confirmar. Nada foi impresso.

## Identificação
- **Modelo:** Valentines Day curved lithophane · **Autor:** Rich C · **MakerWorld:** `937091-valentines-day-curved-lithophane`
- **Licença:** `CC0` no arquivo e "Creative Commons Public Domain" na página (domínio público).
- **Criado:** 2025-03-20 no BambuStudio-01.10.02.73 · **Origem:** original · **Perfil do autor:** 0.16mm layer, 2 walls, 100% infill
- **Tipo de cor:** uma cor (relevo como imagem, luz por trás).
- **Descrição do autor (resumida):** Valentines Day curved Lithophane. Makes a great decoration sitting in a window or with a light behind it. Boost Me Thank you for looking. Rich

## Arquivos (fora do Git, no OneDrive pessoal)
- Original intacto: `IMAGENS REFERENCIAS 3D\_modelos_3mf\originais\05_valentines-day-curved-lithophane.3mf` (3.78 MB)
- Estudo completo em JSON (368 parâmetros): `_modelos_3mf\estudos\05_curved-lithophane.json`
- Projeto fatiado para A1 mini: `_modelos_3mf\projetos_a1mini\05_curved-lithophane_a1mini.3mf`
- O arquivo tem 2 foto(s) do autor e **não inclui G-code** nem código de troca ou pausa por camada.

## Estrutura do arquivo
Um objeto, uma peça (`curved-valentines-day.stl`), escala 1,0. **Malha de 322.518 triângulos**, 154,3 x 42,4 x 125,0 mm, em pé.

Malhas lidas:
- object_1.model: 322.518 triângulos, caixa 154.28 x 42.399 x 125.0 mm

## Configurações do autor
| Configuração | Valor no arquivo do autor |
|---|---|
| Impressora (perfil do autor) (`printer_settings_id`) | Bambu Lab P1S 0.4 nozzle |
| Perfil de processo (`print_settings_id`) | 0.16mm Optimal @BBL X1C |
| Filamento (perfil) (`filament_settings_id`) | Bambu PLA Basic @BBL X1C |
| Altura de camada (mm) (`layer_height`) | 0.16 |
| Camada inicial (mm) (`initial_layer_print_height`) | 0.2 |
| Paredes (`wall_loops`) | 2 |
| Camadas de topo (`top_shell_layers`) | 6 |
| Camadas de base (`bottom_shell_layers`) | 4 |
| Preenchimento (`sparse_infill_density`) | 100% |
| Padrão de preenchimento (`sparse_infill_pattern`) | zig-zag |
| Suporte global (`enable_support`) | 0 |
| Tipo de suporte (`support_type`) | normal(auto) |
| Ângulo limite do suporte (`support_threshold_angle`) | 25 |
| Borda (brim) (`brim_type`) | outer_only |
| Largura da borda (mm) (`brim_width`) | 5 |
| Passar a ferro (`ironing_type`) | no ironing |
| Posição da costura (`seam_position`) | aligned |
| Gerador de paredes (`wall_generator`) | classic |
| Material (`filament_type`) | PLA |
| Cores declaradas (`filament_colour`) | #FFFFFF, #222222 |
| Temperatura do bico (°C) (`nozzle_temperature`) | 220 |
| Mesa PEI texturizada (°C) (`textured_plate_temp`) | 55 |
| Mesa lisa (°C) (`cool_plate_temp`) | 35 |
| Velocidade parede externa (`outer_wall_speed`) | 200 |
| Velocidade parede interna (`inner_wall_speed`) | 300 |
| Velocidade do preenchimento (`sparse_infill_speed`) | 330 |
| Torre de limpeza (`enable_prime_tower`) | 1 |
| Compensação de pé de elefante (mm) (`elefant_foot_compensation`) | 0.15 |

## Fatiamento
Autor (id `C12`, P1S): 88,77 g, 29,29 m, 13.260 s (3 h 41 min); aviso de temperatura da mesa. **Refatiado por mim na A1 mini:** os mesmos 88,77 g e 29,29 m; **4 h 13 min** de impressão (4 h 27 min no total); 781 camadas, 125,00 mm.

## O que se aprende
- **Fato:** camada de **0,16 mm**, 2 paredes, **preenchimento de 100% em zig-zag**, borda só externa, PLA branco; o perfil se chama `0.16mm Optimal`.
- **Fato:** uma peça de 88,77 g leva 4 h 13 min na A1 mini contra 3 h 41 min da P1S do autor: o tempo muda, o peso não.
- **Fato:** 781 camadas e 125 mm de altura: peça alta e fina impressa em pé.
- **Hipótese:** o preenchimento de 100% garante espessura sólida e transmissão de luz uniforme; o autor não explica.
- **Hipótese:** a imagem em relevo foi gerada por programa de litofania a partir de foto; o processo não consta no arquivo.

## Como serve ao projeto
Exemplo de **relevo por imagem** (mapa de altura). A malha densa não sai de um `.scad` simples; para o nosso projeto a litofania pede um conversor de imagem em altura (a estudar). Boa referência de **configuração para relevo fino**: 0,16 mm, 100%.

## Limites
- O perfil do autor é de outra impressora quando o modelo não é da A1 mini; os números do fatiador na A1 mini são **estimativas**, não impressão.
- Nada foi impresso; qualidade, folga e resistência reais só com peça impressa.
- A leitura do arquivo não informa a intenção do autor; o que não consta está marcado como hipótese.
