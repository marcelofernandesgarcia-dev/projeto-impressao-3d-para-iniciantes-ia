---
tags: [impressao-3d, modelo, suporte, moto]
data: 2026-09-24
tipo: modelo
status: ativo
resumo: Suporte de celular para moto v2 (garras, trava por parafuso M4 e canal da cinta): M2, C3, aprovado no ciclo, nunca impresso; validação do usuário pendente.
fatos:
  - largura do celular com capa robusta = 82.8 <- componentes/galaxy_a57_capa_robusta.json#dimensoes.largura.valor
  - altura do celular com capa robusta = 167.5 <- componentes/galaxy_a57_capa_robusta.json#dimensoes.altura.valor
  - espessura do celular com capa robusta = 12.9 <- componentes/galaxy_a57_capa_robusta.json#dimensoes.espessura.valor
  - diâmetro do guidão (valor de teste) = 22 <- componentes/guidao_moto.json#dimensoes.diametro.valor
  - largura da cinta = 25 <- componentes/cinta_velcro.json#dimensoes.largura.valor
  - berço, largura = 89.6 <- params/suporte_celular_moto_v2.esperado.json#berco.medidas.0
  - berço, comprimento = 178.425 <- params/suporte_celular_moto_v2.esperado.json#berco.medidas.1
  - berço, altura = 22.05 <- params/suporte_celular_moto_v2.esperado.json#berco.medidas.2
  - apoio, comprimento = 38.45 <- params/suporte_celular_moto_v2.esperado.json#apoio.medidas.1
  - maturidade = M2 <- params/suporte_celular_moto_v2.meta.json#maturidade
  - criticidade = C3 <- params/suporte_celular_moto_v2.meta.json#criticidade
---
# Suporte de celular para moto v2

Versão 2 do [[Registro - F0 a F3 - Uso e viabilidade]], gerada depois que o ciclo reprovou a v1 em R1 (o celular saía por +Z e por levantar o lado -Y). Segue a [[Regra do projeto - Uso pessoal]]. Texto produzido com apoio de IA, aguardando revisão humana.

**Estado: M2, rascunho geométrico, criticidade C3.** Nunca impresso; nada validado em uso. O ciclo e a verificação espacial aprovam; os requisitos que dependem de teste ou de dados do usuário continuam pendentes.

## Projeto
- **Garras** (cunhas) nas laterais e no batente inferior cobrem 3 mm da face do celular; a parte de baixo é inclinada 41° da vertical para imprimir sem suporte.
- **Trava:** parafuso M4 passante (marcador provisório) na extremidade aberta, em furo em forma de gota (imprime sem suporte). O celular entra com o parafuso retirado.
- **Cinta do guidão:** ranhuras + canal raso de 2 mm na placa (5 mm), para o celular apoiar plano; apoio separado com canal em arco de 23 mm.
- Medidas: berço 89,6 x 178,425 x 22,05 mm (cabe nos 180 mm com folga de 1,575 mm; o comprimento mudou de 178,45 para 178,425 quando a folga de encaixe passou de 0,3 para 0,25 mm em 26/09/2026); apoio 60 x 38,45 x 14 mm.

## Verificação (medida no ciclo)
R1 retido em todos os modos com o parafuso instalado; R3 folga lateral 0,5 mm; R4 sem interferência; R6 e R7 e R8 pelo pior caso de tolerância; R11 folga de 1 mm até o parafuso. Pendentes: R2 (inserção e retirada), R5 (câmera, USB, botões), R9 (calor), R10 (tempo de instalar com luva).

## O que a verificação ensinou
- A tolerância de interseção de 1 mm3 escondia um contato fino: a folga lateral efetiva sob a garra é `folga_z / inclinação`, e com 0,5 mm de folga vertical dava 0,435 mm, abaixo dos 0,5 mm exigidos. A tolerância caiu para 0,01 mm3 (guardada por teste) e a folga vertical subiu para 0,7 mm (folga lateral efetiva cerca de 0,6 mm).
- Sem o parafuso, o celular sai por +Y (é o caminho de inserção): a trava não é decorativa (teste automático).

## Limites
Sem simulação de flexão da capa robusta, encaixe real, vibração, calor, sol ou escorregamento. Parafuso M4 e todas as medidas de celular, capa, guidão e cinta são informadas ou provisórias. Faltam: posição da câmera, USB e botões; espessura da cinta; material (PLA amolece a 55 a 60 °C segundo fontes; decisão pendente). Uso de celular em moto: **Informação normativa não localizada na base de conhecimento atualizada.**

## Nos programas (24/09/2026)
OpenSCAD: aba `suporte_celular_moto_v2.scad`, F5 e vista de conferência (celular, guidão e parafuso em transparência). Bambu Studio (janela existente, projeto novo, não salvo): berço e apoio como dois objetos; estimativa do fatiador 25,63 m e 77,68 g de filamento, 1 h 42 min de impressão (1 h 50 min no total), PLA padrão, bico 0,4. São estimativas do programa.

Ver [[Skill uso-e-viabilidade-3d]], [[Skill openscad-parametrico]], [[Impressão 3D com IA - MOC]].

## Validação pelo usuário (regra de 24/09/2026)
- **Apresentação nos programas:** pedida pelo usuário na própria mensagem ("Gere nos programas a nova versão") e feita em 24/09/2026, no OpenSCAD e no Bambu Studio. Vale como "sim" da [[Regra - Validar antes de apresentar nos programas]].
- **Validação da peça pelo usuário:** **aguardando.** Até o usuário validar olhando a peça, o modelo segue em M2 (rascunho geométrico). Resultado esperado dele: aprovar, pedir ajuste ou reprovar.

