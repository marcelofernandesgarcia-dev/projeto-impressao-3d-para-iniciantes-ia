---
tags: [impressao-3d, estudo, modelo-cc0, 3mf]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: "Estudo do 3MF da Figura de anjo em 2 cores sem AMS (CC0): pausa de camada real em 2,4 mm (M400 U1), fatiada para a A1 mini."
fonte: "arquivo 3MF baixado do MakerWorld pelo Bambu Studio em 26/09/2026 (E1b); leitura por scripts/estudar_3mf.py; fatiamento no Bambu Studio"
---
# Ficha 3MF 07 - Anjo com pausa de camada
Índice: [[Impressão 3D com IA - MOC]] · Síntese: [[Estudo de 5 modelos CC0 no Bambu Studio - análise e lições - 26-09-2026]] · Par: [[Ficha 3MF 06 - Chaveiro Steelers (cor pintada nas faces)]]

**Status: proposta.** **Fato** = está no arquivo, na página ou no fatiador; **hipótese** = inferência a confirmar. Nada foi impresso.

## Identificação
- **Modelo:** Angel figurine, 2 colors, no need for AMS · **Autor:** Dragos · **MakerWorld:** `469205-angel-figurine-2-colors-no-need-for-ams`
- **Licença:** `CC0` no arquivo e "Creative Commons Public Domain" na página.
- **Criado:** 2025-03-08 no BambuStudio-01.10.02.73 · **Perfil do autor:** 0.2mm layer, 2 walls, 15% infill · impressora do autor: **A1 mini** (`N1`) com um filamento (Bambu PLA Basic).
- **Descrição do autor:** 2 cores sem AMS nem AMS lite; o G-code tem uma parada para trocar o filamento, e dá para imprimir em uma cor só. Silhueta de anjo com coração, fixação por ímãs (2 furos atrás). Duas peças (base e rosto) que se encaixam sem cola; a segunda peça é impressa de cabeça para baixo para ter textura.

## Arquivos (fora do Git, no OneDrive pessoal)
- Original intacto: `_modelos_3mf\originais\07_angel-figurine-with-magnet.3mf` (10,03 MB) · estudo em JSON: `_modelos_3mf\estudos\07_angel.json`
- **Projeto fatiado para A1 mini:** `_modelos_3mf\projetos_a1mini\07_angel-pausa_a1mini.3mf`

## O que o arquivo mostra (fato)
- **Existe `Metadata/custom_gcode_per_layer.xml`** com uma única entrada: `top_z="2.4"`, `type="1"` (pausa), extrusora 1, `gcode="M400 U1"`, modo `SingleExtruder`. É a **primeira confirmação, em arquivo real, da pausa de camada** que só conhecíamos por descrição de terceiros.
- 2,4 mm com camadas de 0,2 mm = camada 12; a peça inteira tem 5,0 mm (25 camadas).
- No Bambu Studio, a régua de camadas mostra o marcador laranja **"Pausar"** na camada 12 e o fatiamento termina sem erro. Um filamento só; nenhuma troca de filamento contada.
- Uma peça no arquivo (`Angel figurine with magnet 1st part.stl`), malha muito densa: **945.232 triângulos**, caixa 124,7 x 180,0 x 5,0 mm, arquivo de 78 MB descompactado.
- Configurações do autor: suporte ligado (`normal(auto)`, 30 graus), borda `auto_brim` 5 mm, passar a ferro (`ironing`) na camada mais alta, torre de limpeza ligada (largura 35), 22,19 g e 3546 s (59 min) no fatiamento do autor, 7,32 m de filamento.

## Como a técnica funciona (fato do arquivo; interpretação marcada)
- A base sobe até 2,4 mm em uma cor; a impressora **para** (`M400 U1`); o usuário troca o filamento e retoma; as camadas seguintes saem na segunda cor.
- **Interpretação:** a cor nova só aparece acima da camada da pausa, então o desenho deve ter o detalhe em relevo acima de 2,4 mm e a cor de baixo como fundo. É o que o escudo do robozinho tenta fazer.

## Lição da ficha
- Pausa por camada fica no 3MF em `custom_gcode_per_layer.xml`; sem esse arquivo, "2 cores" não implica pausa (ficha 06).
- Serve de modelo para o escudo v2 do chaveiro: uma pausa só, sem AMS, na A1 mini.
- **Ainda não confirmado:** o que o aparelho faz na pausa (mensagem, retomada) e a qualidade da transição; só a impressão real responde.
