---
tags: [impressao-3d, estudo, modelo-cc0, 3mf]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: "Estudo do 3MF do modelo Class of 2026 Keychain (CC0), aberto no Bambu Studio e fatiado para a A1 mini."
fonte: "arquivo 3MF baixado do MakerWorld pelo Bambu Studio com autorização do usuário em 26/09/2026; leitura por scripts/estudar_3mf.py; fatiamento no Bambu Studio"
---
# Ficha 3MF 02 - Chaveiro Class of 2026
Índice: [[Impressão 3D com IA - MOC]] · Síntese: [[Estudo de 5 modelos CC0 no Bambu Studio - análise e lições - 26-09-2026]] · Plano: [[Estudo de técnicas nas referências - análise, comparativo e plano de evolução - 26-09-2026]]

**Status: proposta.** **Fato** = está no arquivo, na página ou no fatiador; **hipótese** = inferência a confirmar. Nada foi impresso.

## Identificação
- **Modelo:** Class of 2026 Keychain · **Autor:** Prince Prints · **MakerWorld:** `2502957-class-of-2026-keychain`
- **Licença:** `CC0` no arquivo e "Creative Commons Public Domain" na página (domínio público).
- **Criado:** 2026-03-10 no BambuStudio-02.05.00.66 · **Origem:** original · **Perfil do autor:** 0.16mm layer, 2 walls, 15% infill
- **Tipo de cor:** mais de uma cor por volumes com filamento próprio (3 filamentos).
- **Descrição do autor (resumida):** Celebrate the Class of 2026 with this simple and fun graduation keychain! This design features a graduation cap and tassel, making it a perfect accessory for keys, backpacks, gift bags, or graduation party favors. This model is designed to be easy to print and beginner friendly , and it prints great on most FDM printers. It is a quick print that uses very little filament, making it perfect for pri...

## Arquivos (fora do Git, no OneDrive pessoal)
- Original intacto: `IMAGENS REFERENCIAS 3D\_modelos_3mf\originais\02_class-of-2026-keychain.3mf` (5.13 MB)
- Estudo completo em JSON (537 parâmetros): `_modelos_3mf\estudos\02_class-of-2026.json`
- Projeto fatiado para A1 mini: `_modelos_3mf\projetos_a1mini\02_class-of-2026_a1mini.3mf`
- O arquivo tem 2 foto(s) do autor e **não inclui G-code** nem código de troca ou pausa por camada.

## Estrutura do arquivo
Dois objetos, cada um com **18 volumes** (`Default-...`): 6 no filamento 1 (preto), 1 no filamento 2 (dourado, a borla) e 11 no filamento 3 (branco, o texto). Uma placa por objeto; um deles vem espelhado e girado em 180°. Escalas não uniformes (0,45 em X e Y e 0,588 em Z num deles). Malhas de 75.752 e 92.408 triângulos, altura original de 1,0 e 2,4 mm.

Malhas lidas:
- object_2.model: 75.752 triângulos, caixa 100.0 x 107.172 x 1.0 mm
- object_59.model: 92.408 triângulos, caixa 100.0 x 111.747 x 2.4 mm

## Configurações do autor
| Configuração | Valor no arquivo do autor |
|---|---|
| Impressora (perfil do autor) (`printer_settings_id`) | Bambu Lab H2D 0.4 nozzle |
| Perfil de processo (`print_settings_id`) | 0.16mm Balanced Quality @BBL H2D |
| Filamento (perfil) (`filament_settings_id`) | Bambu PLA Basic @BBL H2D, Bambu PLA Silk+ @BBL H2D |
| Altura de camada (mm) (`layer_height`) | 0.16 |
| Camada inicial (mm) (`initial_layer_print_height`) | 0.2 |
| Paredes (`wall_loops`) | 2 |
| Camadas de topo (`top_shell_layers`) | 6 |
| Camadas de base (`bottom_shell_layers`) | 4 |
| Preenchimento (`sparse_infill_density`) | 15% |
| Padrão de preenchimento (`sparse_infill_pattern`) | gyroid |
| Suporte global (`enable_support`) | 0 |
| Tipo de suporte (`support_type`) | normal(auto) |
| Ângulo limite do suporte (`support_threshold_angle`) | 25 |
| Borda (brim) (`brim_type`) | auto_brim |
| Largura da borda (mm) (`brim_width`) | 5 |
| Passar a ferro (`ironing_type`) | no ironing |
| Posição da costura (`seam_position`) | aligned |
| Gerador de paredes (`wall_generator`) | arachne |
| Material (`filament_type`) | PLA |
| Cores declaradas (`filament_colour`) | #000000, #F4A925, #FFFFFF |
| Temperatura do bico (°C) (`nozzle_temperature`) | 220, 230 |
| Mesa PEI texturizada (°C) (`textured_plate_temp`) | 55 |
| Mesa lisa (°C) (`cool_plate_temp`) | 35 |
| Velocidade parede externa (`outer_wall_speed`) | 60 |
| Velocidade parede interna (`inner_wall_speed`) | 150 |
| Velocidade do preenchimento (`sparse_infill_speed`) | 180 |
| Torre de limpeza (`enable_prime_tower`) | 1 |
| Compensação de pé de elefante (mm) (`elefant_foot_compensation`) | 0.15 |

## Fatiamento
Autor: sem dados de fatiamento no arquivo (a página lista PLA de 9 g, 3 g e 6 g). **Fatiado por mim para A1 mini:** 7,33 g no total, sendo 3,90 g de modelo, 2,36 g de descarga (purga) e 1,08 g de torre; **6 trocas de filamento**; 26 min 21 s de impressão (32 min 45 s no total); 12 camadas, 1,96 mm de altura.

## O que se aprende
- **Fato:** a cor vem de **volumes separados dentro do mesmo objeto**, cada um atribuído a um filamento; o arquivo **não tem** código de troca por camada (nem pausa) e exige AMS ou impressora de dois bicos (foi feito para a **H2D**, perfil `0.16mm Balanced Quality`).
- **Fato:** a peça é um **relevo muito baixo**: cerca de 2 mm de altura na A1 mini, 12 camadas. O texto branco fica sobre a base preta.
- **Fato:** o custo da cor aparece no fatiador: **47% do filamento (3,44 g de 7,33 g) vira descarga e torre**, e são 6 trocas para uma peça de 3,9 g.
- **Fato:** escala Z diferente da escala XY: o autor **ajustou a espessura do relevo separadamente** da largura.
- **Hipótese:** o espelhamento em uma das placas serve para imprimir a face voltada para a mesa com o melhor acabamento. Não confirmado.

## Como serve ao projeto
É o mais próximo do nosso chaveiro de escudo: **arte por cima da base, em volumes de cor**. Na A1 mini sem AMS, este arquivo sozinho não imprime em cores; para o nosso caso a versão equivalente seria a **pausa de camada**, que este modelo **não** exemplifica. O ganho para o projeto: o número real de trocas e a fração de desperdício.

## Limites
- O perfil do autor é de outra impressora quando o modelo não é da A1 mini; os números do fatiador na A1 mini são **estimativas**, não impressão.
- Nada foi impresso; qualidade, folga e resistência reais só com peça impressa.
- A leitura do arquivo não informa a intenção do autor; o que não consta está marcado como hipótese.
