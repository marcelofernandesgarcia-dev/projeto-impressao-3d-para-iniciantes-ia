# Materiais e ambiente de uso

**Todos os valores abaixo vêm de fontes de terceiros (guias comerciais) e são hipóteses até o nosso teste.** Fontes no estudo: `docs/estudo-uso-viabilidade-2026-09-24.md`.

## Temperatura de transição vítrea (amolece a partir daqui, sob carga)
| Material | Faixa citada nas fontes |
|---|---|
| PLA | 55 a 60 °C |
| PETG | 80 a 85 °C |
| ABS | 100 a 110 °C |
| ASA | comportamento semelhante ao ABS |

Relatos de fontes comerciais: cabine de carro cerca de 60 °C, superfície de painel 69 a 80 °C em condição comum, mais de 100 °C sob sol direto. **A temperatura numa moto ao sol não foi encontrada: não presuma.** A ficha de uso deve registrar a temperatura máxima esperada, com a fonte.

## Fluência (deformação lenta sob carga constante)
O PLA deforma com o tempo mesmo abaixo do limite de escoamento; o relaxamento é maior em flexão do que em tração. Peças que ficam **carregadas e flexionadas por muito tempo** (garra, presilha, mola) são o pior caso. O requisito deve dizer temperatura e duração de carga.

## Equipamento (Bambu Lab A1 mini, fonte: fabricante e análise de terceiros)
Volume 180 x 180 x 180 mm; bico de até 300 °C; mesa de 80 °C; aceita PLA, PETG, TPU e PVA. **ABS, ASA, PC e PA não são recomendados** (sem câmara fechada). Conflito comum: o material indicado para calor e sol (ASA) é o que a A1 mini imprime mal. O portão G3 exige a decisão registrada: PETG com teste de exposição, ou outro equipamento.

## Outros fatores
- **UV:** PLA e PETG degradam ao sol com o tempo (ASA é o recomendado nas fontes). Sem dado nosso.
- **Umidade:** filamento úmido fica frágil; secar antes de imprimir peça C2 ou C3.
- **Chuva e vibração:** exigem teste; não há simulação aqui.
- **Alimentos:** camadas do FDM retêm resíduo; bico de latão pode conter chumbo (fontes). Regra: **Informação normativa não localizada na base de conhecimento atualizada.**

## Como decidir
1. Escreva a temperatura máxima, o tempo de carga e a exposição (UV, chuva) na ficha de uso.
2. Compare com a tabela. Se o material ficar a menos de uma margem que você defina do limite, escolha outro ou prove com teste.
3. Registre a decisão no G3 com a natureza `hipotese` até haver teste de exposição da própria peça.
