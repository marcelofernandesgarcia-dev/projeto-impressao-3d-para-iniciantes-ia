# Ficha de uso: suporte de celular para moto

Data: 24/09/2026 · Versão da peça: rascunho M2 · Autor da ideia: usuário · Apoio de IA: sim
Regra do projeto: uso e cunho pessoal. Rascunho preenchido só com o que o usuário informou; o resto está como **a confirmar**.

## 1. Objetivo
Prender um celular Samsung Galaxy A57 com capa robusta ao guidão de uma moto, ao lado da manopla, por cinta de velcro de 25 mm.

## 2. Usuário
Quem usa: o usuário (motociclista). Restrições (luva, uma mão): **a confirmar** (usa luva? opera com uma mão?).

## 3. Tarefas
| Tarefa | Frequência | Tempo aceitável | Como é feita |
|---|---|---|---|
| Instalar o celular | a confirmar | a confirmar | inserir pela extremidade superior e travar |
| Usar | durante a condução? só parado? **a confirmar** | | tela visível? **a confirmar** |
| Retirar | a confirmar | a confirmar | soltar a trava e puxar |
| Instalar o suporte no guidão | rara | | cinta de 25 mm em torno do guidão |

## 4. Componentes reais e zonas livres
| Componente | Medidas (fonte e natureza) | Zonas que devem ficar livres |
|---|---|---|
| Galaxy A57 sem capa | 161,5 x 76,8 x 6,9 mm, informado pelo usuário em 24/09/2026, não medido | câmera, USB, botões: **posições não informadas** |
| Capa robusta | cerca de 167,5 x 82,8 x 12,9 mm, estimativa de tabela informada pelo usuário; a câmera pode somar 1,5 a 2,5 mm | mesmas |
| Guidão | 22 mm de diâmetro, ajustado pelo usuário em teste (antes 45 mm); não medido | |
| Cinta de velcro | 25 mm de largura, informado; espessura **a confirmar** | |

## 5. Ambiente
Temperatura máxima e mínima: **a confirmar (com fonte)**. Sol/UV: moto ao ar livre, portanto sim; intensidade a confirmar. Chuva: a confirmar. Vibração: sim (moto), amplitude desconhecida.

## 6. Forças e cargas
Peso do celular com capa: **a confirmar**. Vibração e frenagem: sem dado. Vento: sem dado.

## 7. Criticidade
**C3**: veículo em movimento; a queda ou o movimento do celular pode distrair ou causar acidente. Em uso parado numa mesa seria C1.
Regras de trânsito sobre uso de celular em motocicleta: **Informação normativa não localizada na base de conhecimento atualizada.**

## 8. Processo e material previstos
Bambu Lab A1 mini. Material: **a decidir** (PLA amolece a 55 a 60 °C segundo fontes; PETG a 80 a 85 °C; ASA é o indicado para calor e sol mas a A1 mini não é recomendada para ele). Decisão pendente do usuário.

## 9. Aceite
Ver `params/suporte_celular_moto.requisitos.json` (R1 a R9). Verificação espacial (R1, R3, R4, R6, R7) pelo ciclo; R2, R5, R8, R9 pendentes de dados ou de teste.

## 10. Pendências
1. Posição da câmera, da porta USB e dos botões do Galaxy A57 (medida ou foto).
2. Largura real com a capa; diâmetro real do guidão medido com paquímetro; espessura da cinta.
3. Temperatura máxima esperada e tempo aceitável para instalar e retirar (com luva?).
4. Material (PETG com teste de exposição, ou outra forma de imprimir ASA).
5. Desenho da trava do caminho de inserção e das garras (o berço atual não prende o celular).

## Atualização: versão 2 (24/09/2026)
Garras, trava por parafuso M4 e canal da cinta; ver `modelos/suporte_celular_moto_v2.scad`, `params/suporte_celular_moto_v2.requisitos.json` e a nota do cofre `Modelos/Suporte de celular para moto v2.md`. A v1 permanece como registro do rascunho reprovado. Pendências 1 a 4 acima continuam; a pendência 5 (trava e garras) foi atendida no desenho, sem impressão.
