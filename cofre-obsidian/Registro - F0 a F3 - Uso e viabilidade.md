---
tags: [impressao-3d, registro, verificacao-espacial, maturidade]
data: 2026-09-24
tipo: registro
status: ativo
resumo: Execução das fases F0 a F3 do estudo de uso e viabilidade: maturidade, skill, catálogo de componentes e verificação espacial; o ciclo reprova o suporte v1 em R1.
fatos:
  - tolerância de interseção (mm3) = 0.01 <- config/projeto.json#espacial.tolerancia_interseccao_mm3
  - camada de cor mínima (mm) = 0.8 <- config/projeto.json#regras.camada_cor_min_mm
  - mínimo para produto em C3 = M5 <- config/projeto.json#maturidade.produto_minimo.C3
  - mínimo para produto em C0 = M4 <- config/projeto.json#maturidade.produto_minimo.C0
---
# Registro - F0 a F3 - Uso e viabilidade

Execução das fases F0 a F3 do plano do [[Estudo de uso e viabilidade - 24-09-2026]], aprovadas pelo usuário (decisões 1, 2 e 3). Segue a [[Regra do projeto - Uso pessoal]]. Texto produzido com apoio de IA, aguardando revisão humana.

## O que foi feito
- **F0 Maturidade e criticidade.** Cada modelo tem `params/<modelo>.meta.json` (M0 a M5, C0 a C3, `apresentado_como`). O ciclo mostra o nível e reprova o rótulo `produto` abaixo do mínimo (C0 e C1: M4; C2 e C3: M5, em `config/projeto.json`). Os 11 modelos existentes ficaram em **M2**; o suporte de moto é **C3**. Seis falhas de projeto entraram no catálogo da skill e no banco do ebook (agora 13 erros e correções).
- **F1 Skill `uso-e-viabilidade-3d`.** Portões G0 a G8, categorias e criticidade, maturidade, materiais e ambiente, fixações, ajustes e tolerâncias, ergonomia; modelos de ficha de uso, requisitos, viabilidade, Pugh e FMEA leve. Validador `scripts/requisitos.py` (id, "deve", critério, método, natureza, fonte; termo vago exige número). Ficha de uso e 9 requisitos do suporte, com o que falta como "a confirmar".
- **F2 Catálogo de componentes.** `componentes/*.json` (Galaxy A57 sem capa e com capa robusta, guidão, cinta), com natureza da medida, fonte e data. Faixas plausíveis provisórias em `config/projeto.json`: guidão de 450 mm e cinta de 250 mm são recusados e pedem confirmação. `vinculos.json` obriga o `.scad` a usar o valor do catálogo.
- **F3 Verificação espacial.** `scripts/espacial.py`: retenção por varredura (6 translações e 4 basculamentos), folga mínima, interferência, zonas livres, empilhamento de tolerância, integrados ao ciclo.

## Resultado no suporte de celular (medido)
O ciclo **reprova o suporte atual em R1**: o celular sai livremente por +Z e por levantar o lado -Y. Passam R3 (folga lateral de 1 mm), R4 (sem interferência), R6 e R7 (empilhamento de tolerância: folga de pior caso 1,3 mm). Ficam pendentes R2, R5, R8 e R9, que dependem de teste ou de dados que o usuário ainda não informou. Tempo do ciclo com requisitos: cerca de 9 s.

## Lição aplicada
A primeira versão do teste de varredura devolveu "tudo livre" por erro silencioso (include quebrado). Regra do motor: erro ou aviso do OpenSCAD é **falha**; só a frase "top level object is empty", sozinha, vale como interseção vazia. Comportamento confirmado: interseção vazia sai com código 1; `import` inexistente sai com código 1 e WARNING; `include` inexistente sai com código 0 e só avisa.

## Limites
Geometria apenas: vibração, fadiga, fluência, calor e escorregamento da cinta não são simulados. Medidas do celular, capa e guidão são informadas ou estimadas, **não medidas**. Posição da câmera, USB e botões pendente. Faixas plausíveis e tolerâncias de cálculo são provisórias. Nada foi impresso.

## Estado
429 testes passam (nenhuma falha; sem linter instalado, conferi compilação e imports sem uso nos arquivos novos). Próximas: F4 (cena, vistas e SVG 1:1), F5 (usabilidade), F6 (fatia de teste), F7 (redesenho do suporte com garras e trava), F8 (governança e ebook).

Ver [[Skill uso-e-viabilidade-3d]], [[Skill openscad-parametrico]], [[Skill ideia-para-peca-3d]], [[Impressão 3D com IA - MOC]].
