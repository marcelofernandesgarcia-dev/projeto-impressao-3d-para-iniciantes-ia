---
tags: [impressao-3d, estudo, modelo-cc0, 3mf]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: "Estudo do 3MF do modelo Bulldog Francês Chaveiro 2 (CC0), aberto no Bambu Studio e fatiado para a A1 mini."
fonte: "arquivo 3MF baixado do MakerWorld pelo Bambu Studio com autorização do usuário em 26/09/2026; leitura por scripts/estudar_3mf.py; fatiamento no Bambu Studio"
---
# Ficha 3MF 00 - Bulldog francês chaveiro
Índice: [[Impressão 3D com IA - MOC]] · Síntese: [[Estudo de 5 modelos CC0 no Bambu Studio - análise e lições - 26-09-2026]] · Plano: [[Estudo de técnicas nas referências - análise, comparativo e plano de evolução - 26-09-2026]]

**Status: proposta.** **Fato** = está no arquivo, na página ou no fatiador; **hipótese** = inferência a confirmar. Nada foi impresso.

## Identificação
- **Modelo:** Bulldog Francês Chaveiro 2 · **Autor:** Mityu23 · **MakerWorld:** `1213479-french-bulldog-keychain-2`
- **Licença:** `CC0` no arquivo e "Creative Commons Public Domain" na página (domínio público).
- **Criado:** 2025-03-15 no BambuStudio-01.10.01.50 · **Origem:** original · **Perfil do autor:** 0.16mm layer, 2 walls, 15% infill
- **Tipo de cor:** uma cor (peças em cores diferentes impressas separadamente, pela foto da página).
- **Descrição do autor (resumida):** Boost Me Vielen Dank für eure Unterstützung! 🙌🏼🎉 3D-gedruckten Schlüsselanhänger in Form einer Französischen Bulldogge

## Arquivos (fora do Git, no OneDrive pessoal)
- Original intacto: `IMAGENS REFERENCIAS 3D\_modelos_3mf\originais\00_bulldog-frances-chaveiro-2_kutya22.3mf` (4.10 MB)
- Estudo completo em JSON (368 parâmetros): `_modelos_3mf\estudos\00_bulldog-frances.json`
- Projeto fatiado para A1 mini: não fatiado nesta sessão
- O arquivo tem 6 foto(s) do autor e **não inclui G-code** nem código de troca ou pausa por camada.

## Estrutura do arquivo
Um objeto, uma peça (`kutya22.obj`), escala 1,1. Malha escultural muito densa (o modelo veio de um OBJ).

Malhas lidas:
- object_1.model: 177.362 triângulos, caixa 23.428 x 38.766 x 39.197 mm

## Configurações do autor
| Configuração | Valor no arquivo do autor |
|---|---|
| Impressora (perfil do autor) (`printer_settings_id`) | Bambu Lab P1P 0.4 nozzle |
| Perfil de processo (`print_settings_id`) | 0.16mm High Quality @BBL P1P |
| Filamento (perfil) (`filament_settings_id`) | Bambu PLA Basic @BBL P1P |
| Altura de camada (mm) (`layer_height`) | 0.16 |
| Camada inicial (mm) (`initial_layer_print_height`) | 0.2 |
| Paredes (`wall_loops`) | 2 |
| Camadas de topo (`top_shell_layers`) | 6 |
| Camadas de base (`bottom_shell_layers`) | 4 |
| Preenchimento (`sparse_infill_density`) | 15% |
| Padrão de preenchimento (`sparse_infill_pattern`) | gyroid |
| Suporte global (`enable_support`) | 1 |
| Tipo de suporte (`support_type`) | tree(auto) |
| Ângulo limite do suporte (`support_threshold_angle`) | 1 |
| Borda (brim) (`brim_type`) | no_brim |
| Largura da borda (mm) (`brim_width`) | 5 |
| Passar a ferro (`ironing_type`) | top |
| Posição da costura (`seam_position`) | aligned |
| Gerador de paredes (`wall_generator`) | classic |
| Material (`filament_type`) | PLA |
| Cores declaradas (`filament_colour`) | #FFFFFF, #000000 |
| Temperatura do bico (°C) (`nozzle_temperature`) | 220 |
| Mesa PEI texturizada (°C) (`textured_plate_temp`) | 65 |
| Mesa lisa (°C) (`cool_plate_temp`) | 35 |
| Velocidade parede externa (`outer_wall_speed`) | 60 |
| Velocidade parede interna (`inner_wall_speed`) | 150 |
| Velocidade do preenchimento (`sparse_infill_speed`) | 200 |
| Torre de limpeza (`enable_prime_tower`) | 1 |
| Compensação de pé de elefante (mm) (`elefant_foot_compensation`) | 0.15 |

## Fatiamento
Autor: 6,13 g de PLA branco (2,02 m), 3075 s (51 min), suporte usado. Aviso do arquivo: temperatura da mesa acima da recomendada para o filamento. **Não fatiado na A1 mini** (exemplo aberto por você).

## O que se aprende
- **Fato:** o arquivo é para a Bambu **P1P** (id `C11` no fatiamento do autor, perfil `0.16mm High Quality @BBL P1P`); para a A1 mini é preciso trocar a impressora e refatiar.
- **Fato:** suporte em árvore automático ligado, com **ângulo limite de 1°**, e passar a ferro no topo; borda desligada.
- **Fato:** dois filamentos declarados (branco e preto), mas o objeto usa só o 1; a torre de limpeza está ligada sem necessidade.
- **Visto** (foto da página): três exemplares de cores diferentes, o que indica uma impressão por cor, e não uma peça de várias cores.
- **Hipótese:** peças orgânicas com orelhas e patas precisam de suporte fino; por isso o limite tão baixo. Não confirmado.

## Como serve ao projeto
Serve de exemplo de peça esculpida pronta para chaveiro. **Não** é o caminho do nosso OpenSCAD (malha de 177 mil triângulos), mas mostra as configurações típicas de um chaveiro de detalhe: camada de 0,16 mm, 2 paredes, 15% gyroid.

## Limites
- O perfil do autor é de outra impressora quando o modelo não é da A1 mini; os números do fatiador na A1 mini são **estimativas**, não impressão.
- Nada foi impresso; qualidade, folga e resistência reais só com peça impressa.
- A leitura do arquivo não informa a intenção do autor; o que não consta está marcado como hipótese.
