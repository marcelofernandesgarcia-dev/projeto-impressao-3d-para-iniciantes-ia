---
tags: [impressao-3d, estudo, modelo-cc0, 3mf]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: "Estudo do 3MF do modelo Strong Snap Lock Storage Case, No Supports (CC0), aberto no Bambu Studio e fatiado para a A1 mini."
fonte: "arquivo 3MF baixado do MakerWorld pelo Bambu Studio com autorização do usuário em 26/09/2026; leitura por scripts/estudar_3mf.py; fatiamento no Bambu Studio"
---
# Ficha 3MF 04 - Estojo com trava de encaixe
Índice: [[Impressão 3D com IA - MOC]] · Síntese: [[Estudo de 5 modelos CC0 no Bambu Studio - análise e lições - 26-09-2026]] · Plano: [[Estudo de técnicas nas referências - análise, comparativo e plano de evolução - 26-09-2026]]

**Status: proposta.** **Fato** = está no arquivo, na página ou no fatiador; **hipótese** = inferência a confirmar. Nada foi impresso.

## Identificação
- **Modelo:** Strong Snap Lock Storage Case, No Supports · **Autor:** PepaHurka · **MakerWorld:** `2642989-strong-snap-lock-storage-case-no-supports`
- **Licença:** `CC0` no arquivo e "Creative Commons Public Domain" na página (domínio público).
- **Criado:** 2026-04-10 no BambuStudio-02.04.00.70 · **Origem:** original · **Perfil do autor:** 0.2mm layer, 3 walls, 15% infill
- **Tipo de cor:** funcional, duas cores por peças (corpo preto, travas brancas), com parafusos.
- **Descrição do autor (resumida):** 👉 Assembly Requirement: You will need 6 × M3 × 20 mm screws to complete the build. 🔒 Strong and durable 3D printable storage case with snap-lock mechanism. Designed for easy printing and everyday use. Perfect for storing small tools, electronics, or accessories. ✅ No supports needed ⚡ Fast and easy print 🔧 Snap lock design 💪 Durable construction If you like the model, feel free to like and share!

## Arquivos (fora do Git, no OneDrive pessoal)
- Original intacto: `IMAGENS REFERENCIAS 3D\_modelos_3mf\originais\04_strong-snap-lock-storage-case.3mf` (1.13 MB)
- Estudo completo em JSON (502 parâmetros): `_modelos_3mf\estudos\04_snap-lock-case.json`
- Projeto fatiado para A1 mini: `_modelos_3mf\projetos_a1mini\04_snap-lock-case_a1mini.3mf`
- O arquivo tem 3 foto(s) do autor e **não inclui G-code** nem código de troca ou pausa por camada.

## Estrutura do arquivo
Quatro objetos (`krabicka.stl`, palavra tcheca para caixa): base de 143,4 x 107,0 x 40,15 mm (3.318 triângulos), tampa de 143,4 x 106,8 x 18,0 mm (3.844 triângulos) e **duas travas idênticas** de 14,0 x 6,8 x 24,7 mm (236 triângulos cada), no filamento 2. Três placas. **Malhas muito leves**, de projeto CAD, escala 1,0.

Malhas lidas:
- 3dmodel.model#objeto 1: 3.844 triângulos, caixa 143.4 x 106.826 x 17.999 mm
- 3dmodel.model#objeto 3: 236 triângulos, caixa 14.0 x 6.779 x 24.722 mm
- 3dmodel.model#objeto 5: 3.318 triângulos, caixa 143.4 x 107.0 x 40.15 mm
- 3dmodel.model#objeto 7: 236 triângulos, caixa 14.0 x 6.779 x 24.722 mm

## Configurações do autor
| Configuração | Valor no arquivo do autor |
|---|---|
| Impressora (perfil do autor) (`printer_settings_id`) | Bambu Lab P1S 0.4 nozzle |
| Perfil de processo (`print_settings_id`) | 0.20mm Standard @BBL X1C |
| Filamento (perfil) (`filament_settings_id`) | Generic PLA |
| Altura de camada (mm) (`layer_height`) | 0.2 |
| Camada inicial (mm) (`initial_layer_print_height`) | 0.2 |
| Paredes (`wall_loops`) | 3 |
| Camadas de topo (`top_shell_layers`) | 5 |
| Camadas de base (`bottom_shell_layers`) | 3 |
| Preenchimento (`sparse_infill_density`) | 15% |
| Padrão de preenchimento (`sparse_infill_pattern`) | gyroid |
| Suporte global (`enable_support`) | 0 |
| Tipo de suporte (`support_type`) | tree(auto) |
| Ângulo limite do suporte (`support_threshold_angle`) | 30 |
| Borda (brim) (`brim_type`) | auto_brim |
| Largura da borda (mm) (`brim_width`) | 5 |
| Passar a ferro (`ironing_type`) | no ironing |
| Posição da costura (`seam_position`) | aligned |
| Gerador de paredes (`wall_generator`) | classic |
| Material (`filament_type`) | PLA |
| Cores declaradas (`filament_colour`) | #000000, #FFFFFF |
| Temperatura do bico (°C) (`nozzle_temperature`) | 220 |
| Mesa PEI texturizada (°C) (`textured_plate_temp`) | 55 |
| Mesa lisa (°C) (`cool_plate_temp`) | 35 |
| Velocidade parede externa (`outer_wall_speed`) | 200, 350 |
| Velocidade parede interna (`inner_wall_speed`) | 300, 400 |
| Velocidade do preenchimento (`sparse_infill_speed`) | 270, 370 |
| Torre de limpeza (`enable_prime_tower`) | 0 |
| Compensação de pé de elefante (mm) (`elefant_foot_compensation`) | 0.15 |

## Fatiamento
Autor: sem dados de fatiamento no arquivo. **Fatiado por mim para A1 mini** (3 placas): base 63,17 g e 1 h 59 min de impressão (2 h 07 min no total, 201 camadas, 40,20 mm); duas travas 1,84 g e 11 min 17 s (18 min 08 s no total); tampa 39,84 g e 1 h 10 min (1 h 18 min no total). **Total: 104,85 g** e cerca de 3 h 20 min de impressão.

## O que se aprende
- **Fato** (descrição do autor): a montagem exige **6 parafusos M3 x 20 mm**; "sem suportes" e "trava por encaixe".
- **Fato:** 3 paredes, gyroid 15%, 0,20 mm; torre de limpeza **desligada** (as peças de cores diferentes vão em placas separadas).
- **Fato:** perfil e placas mostram que a cor entra só nas travas: **corpo em uma cor, acento em outra, cada um na sua placa**.
- **Fato:** modelo com poucos triângulos e formas prismáticas: o tipo de peça que o **OpenSCAD produz bem**.
- **Hipótese:** as travas giram em pinos de parafuso; o desenho da trava não foi analisado.

## Como serve ao projeto
Referência direta para **encaixe funcional, folgas e paredes** em peça grande, sem suporte. Também mostra o custo em filamento (105 g) e tempo (mais de 3 h) de uma peça funcional na A1 mini. Uma peça CAD tem ordens de grandeza menos triângulos que uma escultura.

## Limites
- O perfil do autor é de outra impressora quando o modelo não é da A1 mini; os números do fatiador na A1 mini são **estimativas**, não impressão.
- Nada foi impresso; qualidade, folga e resistência reais só com peça impressa.
- A leitura do arquivo não informa a intenção do autor; o que não consta está marcado como hipótese.
