---
tipo: estudo
status: ativo
data: 2026-09-26
resumo: Trilha guiada de aprendizagem para o usuário, com as ferramentas do projeto (OpenSCAD, quatro vistas, Bambu Studio) e os exercícios de percepção do notebook Fronteiras; cada etapa diz o que o assistente narra e o que o usuário observa; nenhuma etapa exige impressora.
fonte: plano de incorporação do notebook Fronteiras (pesquisa do usuário, informado) e ferramentas do projeto; pedido do usuário de que o uso dos programas facilite o aprendizado
---
# Trilha de aprendizagem: do parâmetro à peça fatiada

Origem: pedido do usuário de que **usar os programas gere aprendizado** e a pesquisa do notebook ([[Fonte - Notebook Fronteiras da Impressão 3D (pesquisa do usuário)]]). Plano: [[Notebook Fronteiras - classificação e plano de incorporação]]. Ferramentas: [[Técnicas de design - aprendidas no letreiro FAMÍLIA]], [[Guia técnico do projeto (movido do CLAUDE.md)]]. Regra de honestidade: nenhum resultado abaixo foi impresso; a estimativa do fatiador é estimativa.

**Como usar:** cada etapa é feita **nos programas, com o assistente narrando**. O usuário só precisa olhar, dizer o que percebeu e, se quiser, pedir uma variação. O assistente abre o OpenSCAD e o Bambu Studio sem perguntar (regra de 25/09/2026).

## Nível 1: ver o código virar forma (OpenSCAD)
| Etapa | O assistente faz e narra | O usuário observa | Exercício |
|---|---|---|---|
| 1. Parâmetros | Abre `modelos/letreiro_familia_v3_alternativas.scad` e mostra as variáveis do topo (medidas em mm) | Que um número muda a peça inteira | Pedir para trocar `alt = "A"` por `"B"` e `"C"` e apertar F5 |
| 2. Sólido e furos | Mostra a ordem: corpo primeiro, subtrações por último (abordagem do escultor) | Que o furo é um sólido subtraído | Pedir um furo de 4 mm e ver o `furo_gota()` |
| 3. Folgas | Mostra `folga_do_tipo("close")` e a tabela (press, close, slide, loose) | Que a folga é escolhida pelo tipo de encaixe | Comparar 0,15 e 0,40 mm numa peça de teste |
| 4. Quatro vistas | Roda `python scripts/vistas.py` e mostra frente, direita, topo e isométrica | Que cada vista revela algo que as outras escondem | Achar uma coisa que só aparece na vista frontal |

## Nível 2: olhar melhor (percepção, do notebook)
| Etapa | O assistente faz e narra | O usuário observa | Exercício |
|---|---|---|---|
| 5. De ponta-cabeça | Gera a prancha com `--invertida` (referência ao lado do modelo) | Proporção e ângulo, sem o "significado" das formas | Dizer o que está diferente entre os dois |
| 6. Espaço negativo | Aponta os vazios entre letras e entre o coração e a palavra | Que a composição também é feita de vazio | Desenhar só os vazios num papel |
| 7. Contorno cego | Pede para seguir o contorno da referência sem olhar o papel | Onde a curva muda de direção | Repetir com o contorno do modelo |
| 8. Checklist de fidelidade | Preenche `checklist-fidelidade.md` com a resposta literal do usuário | Que "está bom" precisa de comparação | Responder aspecto por aspecto |

## Nível 3: fatiar (Bambu Studio)
| Etapa | O assistente faz e narra | O usuário observa | Exercício |
|---|---|---|---|
| 9. Importar e organizar | Importa os STL por placa e explica STL contra 3MF | Que o 3MF é o projeto e o STL é só a forma | Reabrir um projeto salvo (A1 a A3) |
| 10. Cor por projeto | Mostra o filamento 1 em preto ou vermelho | Que uma cor sai por impressão | Trocar a cor do filamento e ver a prévia |
| 11. Fatiar e ler | Fatia (Ctrl+R) e mostra tempo, peso e camadas na pré-visualização | Que o fatiador estima, não prova | Comparar o tempo de A1 (1h22) e A2 (1h01) |
| 12. Perfil de fatiamento | Junto à Fase 4 do Guia Mestre (agendada): camada, infill, paredes, costura, suporte | Efeito de cada ajuste na estimativa | Mudar uma coisa por vez e anotar |

## Nível 4: quando a impressora chegar
| Etapa | O que fazer |
|---|---|
| 13. Placa de calibração | Imprimir `calibracao_folga` e medir com paquímetro; confirmar a tabela de folgas |
| 14. Primeira peça simples | Escolher do backlog; imprimir; preencher o relatório de falha física se algo der errado |
| 15. Publicação | Só de M5, com foto real e aviso de apoio de IA (ver [[Licenciamento e venda de modelos 3D]]) |

## Exercícios extras do notebook (opcionais, sem relação com as peças)
Desenho de espaço negativo, desenho cego e desenho de ponta-cabeça com objetos do dia a dia; experimentação abstrata (formas livres) para perder o medo da "perfeição". O notebook também cita Tinkercad e Blender como caminhos para iniciantes; não fazem parte do nosso fluxo.
