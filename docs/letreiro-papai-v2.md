# Letreiro "PAPAI é fo#a!" — versão 2 (duas cores, em pé)

Modelo: `modelos/letreiro_papai_v2.scad`. A versão 1 (`letreiro_papai.scad`) continua no projeto.
Uso: `python scripts/ciclo.py letreiro_papai_v2 --conjunto padrao`

![Prévia](letreiro-papai-v2.png)

## Como é
- **Palavra** (cor 1): "PAPAI", Impact, 20 mm de espessura, 114,9 x 48,3 mm. Tem um rebaixo (bolso) na face da frente no formato da frase.
- **Frase** (cor 2): "é fo#a!", Segoe Script Bold, 10 mm de espessura. 5 mm entram no bolso e 5 mm ficam para fora, sobrepondo as letras, como no rascunho. Um floreio fino liga as letras.
- **Encaixe:** bolso = frase + folga de 0,15 mm por lado (`folga_encaixe / 2`, valor provisório; ver `docs/calibracao-folga.md`).
- **Em pé:** a base da palavra apoia na mesa. Parte `em_pe` = letreiro montado e girado 90°.

## Impressão (sem AMS: uma cor por vez)
- Palavra com a face da frente para cima (bolso aberto para cima). Frase deitada. Nenhuma das duas precisa de suporte (balanço <= 1 mm²).
- Cole a frase no bolso após imprimir.

## Verificações automáticas
- Cada parte é uma peça fechada (`componentes: 1`, sem arestas abertas).
- Sem interferência: volume do montado = volume da palavra + volume da frase.
- Estabilidade em pé: ângulo de tombamento medido em 20,4° (mínimo 15°, `angulo_tombamento_min_graus`, valor provisório).
- Parâmetros inválidos (fundo do bolso fino, encaixe maior que a frase, folga negativa, floreio fino) são barrados por `assert`.

## Pendências
- Impact e Segoe Script são fontes do Windows (Microsoft): conferir a licença antes de vender peça ou arquivo.
- O estilo é de fonte, não do desenho à mão. Vetorização do traço fica para o Bloco 3.
- Peça ainda não impressa; folga e limite de tombamento a validar na impressão real.

## Conjuntos de parâmetros
Cada chave do conjunto em `params/letreiro_papai_v2.json` vira um `-D chave=valor` no OpenSCAD (também para variáveis calculadas, como `folga_lado`). O `-p/-P` do OpenSCAD ignora em silêncio variáveis que não são literais, por isso não é usado.
