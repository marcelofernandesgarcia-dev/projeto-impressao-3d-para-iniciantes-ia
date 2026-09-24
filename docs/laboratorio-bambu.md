# Laboratório do Bambu Studio 02.08.04.57 (24/09/2026)

Arquivos em `stl/lab_bambu/` (ignorados pelo Git: `*.3mf`; os `.stl` e o `.svg` de entrada ficam no repositório).
Interface em português. Só foram usados modelos geométricos próprios; nenhum desenho de terceiros.

| # | Exercício | Resultado medido |
|---|---|---|
| 1 | Malha booleana | Bloco 40x40x10 + cilindro d20 x 20 (metade fora do bloco). Após "Mesclar" o objeto soma 22.273 mm³ (só junta). "Malha booleana" no menu do botão direito aplica **união** direto, sem janela: 19.136,5 mm³ (esperado 16.000 + 3.136 do trecho de fora do bloco = 19.136). Diferença e interseção **não** foram achadas no menu. |
| 2 | Parte negativa | Trocar o cilindro para "Parte negativa" (botão direito na peça > Tipo de alteração) fez o fatiamento cortar um furo passante: altura fatiada caiu de 20 para 10 mm. Só afeta o fatiamento; a malha não muda. |
| 3 | Adicionar SVG | Botão direito na placa vazia > Adicionar primitivo > SVG. Estrela de 36x34 mm virou objeto com **10 mm** de extrusão (padrão) e 4.358,3 mm³, igual ao cálculo da área do polígono (435,83 mm²) x 10. |
| 4 | Texto | Ferramenta Texto (tecla T): fonte padrão Courier New, 10 mm, espessura 2 mm, modos Parte/Cortar/Modificador. Sobre a estrela o modo "Superfície envolvente" acompanha a face inclinada (altura Z 7,77 mm, não 2). Fontes vêm do sistema: conferir licença antes de vender. |
| 5 | Alinhar/Distribuir | Menu com alinhar esquerda/centro/direita (X), frente/centro/trás (Y), parte inferior/centro/topo (Z). Centro X + centro Y deixaram o cilindro concêntrico ao bloco (conferido só visualmente; não li as coordenadas). |
| 6 | Compensação XY | Ver abaixo. |

## Exercício 6: compensação XY (placa 40x40x4 com furo d10, perfil 0.20mm Standard @BBL A1M)
Medida no G-code fatiado (`plate_1.gcode`, camada z = 2,0 mm, caminho do centro do filete; largura de linha aproximada 0,42 mm).

| Ajuste | Raio do furo (média dos pontos) | Largura do bloco |
|---|---|---|
| Nenhum | 5,295 (mín. 5,206) | 39,58 |
| Compensação de furo XY = 0,2 (global) | 5,495 (mín. 5,406) | 39,58 |
| Global 0,2 + contorno XY = 0,3 **só no objeto** | 5,495 (mín. 5,406) | 40,18 |

- Valor positivo de furo **aumenta** o raio em exatamente o valor (+0,2 mm no raio, +0,4 mm no diâmetro).
- Contorno positivo **aumenta** o bloco: +0,3 mm por lado (+0,6 mm na largura).
- Por objeto: só aparece com o interruptor **Avançado** ligado e o modo **Objetos** ativo; o campo fica com cadeado laranja quando sobrepõe o valor global. O painel do Bambu é pequeno: use a busca (lupa) no modo Global ou role a aba Qualidade.
- Pontos por camada são poucos (18); a medida é do caminho da ferramenta, não da peça impressa. Não substitui a calibração real.

## Regra do projeto (não mudou)
Folga no modelo OU compensação no fatiador, nunca as duas (a folga dobra). O `letreiro_papai_v2` usa folga no modelo (0,15 mm por lado); mantenha a compensação em 0.

## Como repetir a medição
Fatiar pela linha de comando (ver `fatiamento-cli.md`) e ler as linhas `G1 X.. Y.. E..` das seções `; FEATURE: Inner wall` / `Outer wall` na camada `; Z_HEIGHT: 2`.
