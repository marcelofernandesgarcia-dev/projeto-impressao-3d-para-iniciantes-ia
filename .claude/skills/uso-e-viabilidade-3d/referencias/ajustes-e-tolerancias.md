# Ajustes e tolerâncias em FDM

**As fontes divergem. Nenhum número abaixo vale para a nossa impressora até a calibração.** Use a placa `modelos/calibracao_folga.scad` e registre o resultado como medição (com método, data e verificado) no banco do ebook.

## O que as fontes dizem
- Precisão típica: cerca de ±0,2 mm em XY e ±0,1 a 0,2 mm em Z numa impressora calibrada; outra fonte cita ±0,3 a 0,5 mm como faixa geral.
- Furos saem menores (0,1 a 0,3 mm) e externas maiores (0,05 a 0,15 mm). Hipótese também vinda de curso de OpenSCAD.
- Folga total entre superfícies: aperto (press) 0,0 a 0,1 mm; posicionamento justo 0,1 a 0,2 mm; deslizante 0,3 a 0,4 mm; solto 0,4 a 0,6 mm.
- Outra regra: folga de 1 a 2 vezes a largura da linha de extrusão.
- Ajuste de transição e de interferência exigem calibração, cupons e ajuste fino; costelas de esmagamento de 0,2 mm servem a peças de aperto.

## Referência do projeto: tabela de folgas por tipo de encaixe (informada pelo usuário, 26/09/2026)
Fonte: pesquisa do usuário em sites que ele julgou confiáveis (texto integral no cofre: "Fonte - Guia Mestre de impressão 3D"); natureza **informado**, não medida na nossa impressora. Decisão do usuário em 26/09/2026: adotar como referência do projeto no lugar dos valores provisórios abaixo. **A config e a `lib/padroes.scad` só mudam na Fase 2**; até lá os valores provisórios continuam valendo nos modelos.

| Tipo de encaixe | Folga radial ou diametral | Aplicação |
|---|---|---|
| Press fit (sob pressão) | 0,15 mm | pinos e travas permanentes |
| Close fit (justo, montagem manual) | 0,25 mm | tampas, rolamentos, parafusos de fixação sem folga tátil |
| Slide fit (deslizante) | 0,30 mm | trilhos, guias e peças móveis |
| Loose fit (livre) | 0,40 mm | eixos giratórios, dobradiças print-in-place, conectores folgados |

Marca de confiança: **informado** até a placa `calibracao_folga` ser impressa e medida; depois, **confirmado** para a nossa impressora, bico e material. O texto de origem diz "radial / diametral" sem distinguir; ao parametrizar na Fase 2, declarar explicitamente o que a folga significa (por lado ou no diâmetro) e testar.

## Valores provisórios do projeto (em `config/projeto.json` e `lib/padroes.scad`)
Folga de furo 0,3 mm; folga de encaixe 0,3 mm; folga por lado adotada nos modelos 0,15 mm (encaixe) e 1 mm (celular no berço). Todos provisórios, sem peça impressa.

## Empilhamento de tolerância (pior caso)
Para uma cota crítica (por exemplo, vão interno = componente + folgas):
`folga mínima = vão nominal - tol. do vão - (componente nominal + incerteza do componente)`.
Se a folga mínima for negativa, o componente pode não entrar; se a folga máxima for grande demais, a retenção depende só de outro elemento (cinta, trava). `scripts/espacial.py` calcula com `empilhamento`.

## Procedimento de calibração (G7)
1. Imprimir a placa de calibração com folgas de 0,1 a 0,5 mm.
2. Testar o encaixe com o componente real.
3. Registrar a menor folga que desliza sem folgar demais, para o material e o bico usados.
4. Atualizar os parâmetros e marcar a medição como verificada.

## Parede modelada e perímetros do fatiador (não confundir)
São duas grandezas. A **parede modelada** é a espessura do sólido no `.scad`; a regra do projeto é de no mínimo 1,2 mm (3 perímetros com bico de 0,4 mm). Os **perímetros (wall loops)** são um ajuste do fatiador: a pesquisa do usuário (notebook Fronteiras, informado) diz que 2 perímetros bastam em peça decorativa e que se usam 3 a 5 em peça funcional ou grande. A regra da parede mínima evita uma parede que o fatiador nem consegue preencher; os perímetros escolhem quanto dela vira extrusão sólida. Ao definir o perfil, escolha os perímetros pela função da peça e confira no fatiador se a parede modelada é preenchida.
