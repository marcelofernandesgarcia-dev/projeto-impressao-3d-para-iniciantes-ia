# Calibração de folga (peça `calibracao_folga`)

**Estado: preparada, NÃO executada.** Depende de a impressora estar adquirida. Nenhum valor de folga do projeto foi validado por peça impressa.

## Regra: folga no modelo OU compensação no fatiador, nunca as duas
A folga de um encaixe pode vir de dois lugares:
1. **Geometria** (nossa biblioteca): o furo do modelo já é maior que o pino (`folga_encaixe` em `lib/padroes.scad`).
2. **Fatiador**: *compensação de furo* (positiva, aumenta o perímetro interno) e *compensação de contorno* (negativa, encolhe o externo), por objeto, no plano XY. Existem nos perfis do Bambu Studio como `xy_hole_compensation` e `xy_contour_compensation` (padrão 0 nos perfis do A1 mini).

Usar os dois ao mesmo tempo aplica a folga em dobro (encaixe frouxo). Também não aplicar a compensação nas duas peças de um par: só na que entra, senão a folga também dobra. Fonte da regra: vídeos de referência (não oficial), estudo em `Impressão 3D/Estudos/Vídeos de referência - 24-09-2026` no Obsidian. Por enquanto o projeto usa a **folga geométrica** e deixa a compensação do fatiador em 0.

## Unidades
`folga_encaixe = 0,25` em `lib/padroes.scad` (tipo close, desde 26/09/2026; antes 0,3) é **diametral** (furo = pino + 0,25 mm), ou seja, **0,125 mm por lado**. A peça de calibração usa folga **por lado**: furo = pino + 2 x folga.

## Peça
`modelos/calibracao_folga.scad`, duas placas de 82 x 26 mm que imprimem deitadas, sem suporte:
- `soquetes`: 6 furos para pino de 5 mm, com folgas por lado de 0,05; 0,10; 0,15; 0,20; 0,25 e 0,30 mm, rótulo em relevo ao lado de cada furo, entrada chanfrada na face de cima.
- `pinos`: 6 pinos de 5 mm de diâmetro e 4 mm de altura, com os mesmos rótulos.

Gerar: `python scripts/ciclo.py calibracao_folga` (as duas placas saem em `stl/`).

## Procedimento (quando houver impressora)
1. Imprimir as duas placas com o perfil e o material que serão usados nas peças reais (PLA/PETG, 0,20 mm).
2. Testar cada pino no furo de mesmo rótulo. Anotar o **menor valor que entra com leve pressão, sem folga visível e sem forçar**.
3. Trocar o valor no projeto, em dois lugares que devem coincidir (há teste que compara): `folga_encaixe` em `lib/padroes.scad` (**diametral = 2 x valor por lado**) e `folga_encaixe_mm` em `config/projeto.json`.
4. Rodar `python -m unittest discover -s tests` e regenerar as peças.
5. Registrar o resultado no Obsidian (nota `Placa de teste` ou nota nova de calibração), com material, temperatura, altura de camada e data.

## Para calibrar a compensação do fatiador em vez da folga geométrica
Gerar com `folga_no_modelo = false` (`-D folga_no_modelo=false`): todos os furos ficam com o diâmetro exato do pino e os rótulos continuam mostrando os valores. Imprimir uma cópia da placa de soquetes para cada valor de compensação de furo a testar (por exemplo +0,10; +0,15; +0,20 mm), aplicando o valor ao objeto no fatiador. Nesse caso, `folga_encaixe` deve ir a 0 nos módulos.

## Limites
- A faixa de 0,05 a 0,30 mm por lado cobre os valores citados em vídeos (0,1 a 0,2 mm por lado); não é dado do fabricante.
- A folga ideal depende do material, do bico, da temperatura, da velocidade e do estado do filamento (um vídeo de referência relata falha com filamento velho e úmido). Recalibrar ao trocar de material.
