# Estudo de uso, análise espacial e viabilidade de peças 3D (24/09/2026)

> Regra do projeto: uso e cunho pessoal. Fontes de terceiros: só resumos próprios e links. Nada das fontes foi validado por impressão nossa; o que foi medido aqui está marcado. Texto produzido com apoio de IA, aguardando revisão humana.
> Versão completa e formatada, com as 12 seções de estudo, tabelas e fontes: https://claude.ai/artifact/PtNfkdzstNVRrvYLrVjjGf

## Diagnóstico
O projeto verifica a **peça** (fabricação) e a **fidelidade à ideia**, mas não o **sistema em uso**: função, espaço, uso, ambiente, risco e maturidade estão ausentes. Causa raiz: ninguém definiu, antes de modelar, o que a peça deve fazer, para quem, onde e por quanto tempo, nem como provar.

## Falhas vividas e técnica que as evita
| Falha | Técnica |
|---|---|
| FAMÍLIA fora do esperado | já tratada na skill ideia-para-peca-3d |
| Bandeja sem retenção do celular | requisito verificável + verificação de retenção |
| Cinta sob o celular | cena espacial com percurso da cinta |
| Parede de 6 mm para capa de 12,9 mm | comparação com catálogo de componentes |
| Guidão 450 mm e cinta 250 mm aceitos | faixas plausíveis e confirmação de unidade |
| "Piloto aprovado" sem função provada | escada de maturidade M0 a M5 |

## Teste medido (retenção por varredura, suporte atual, capa robusta, guidão 22 mm)
Deslocamento da maquete do celular em passos de 1 mm até 30 mm; volume de interseção com o berço via OpenSCAD (tolerância 1 mm³). ±X bloqueado após 1 mm de folga; −Y e −Z bloqueados (bate em 1 mm); **+Z e +Y livres até 30 mm**. 180 execuções em cerca de 24 s. Lições: cena vazia por erro do OpenSCAD (include relativo quebrado) deve ser falha, não "sem colisão"; o teste só cobre translações, não basculamento.

## Temas estudados (resumo; detalhes e fontes no artefato)
1. Processo centrado no uso (ISO 9241-210): contexto, requisitos de uso, soluções, avaliação, iterado.
2. Usabilidade (ISO 9241-11) e requisitos verificáveis (INCOSE): eficácia, eficiência, satisfação em contexto de uso; requisito sem método de verificação é desejo.
3. Projeto para FDM: paredes 1,0 a 1,2 mm (2 a 3 mm sob carga), balanço 45°, orientação (XY 4 a 5 vezes mais resistente que Z).
4. Tolerâncias: ±0,2 mm típico (outra fonte ±0,3 a 0,5), furos 0,1 a 0,3 mm menores, folgas por tipo de ajuste; **fontes divergem**, decisão só com nossa calibração.
5. Montagem e espaço: interferência, folga, empilhamento de tolerâncias.
6. Materiais: Tg do PLA 55 a 60 °C, PETG 80 a 85 °C, ABS/ASA 100 a 110 °C; fluência do PLA sob carga; **conflito: ASA/ABS não recomendados na A1 mini** (sem câmara fechada).
7. Fixações: snap-fit (L/t 8:1 a 10:1 PLA, 5:1 a 8:1 PETG, flexão paralela às camadas), insertos térmicos, vibração exige travamento.
8. Prototipagem em escada (POC, EVT, DVT, PVT) e baixa fidelidade cedo.
9. FMEA de projeto (S, O, D; severidade 9 ou 10 obriga ação).
10. Seleção de conceito (Pugh, DfX).
11. Categorias de processo (ISO/ASTM 52900): só extrusão de material é coberta pelo equipamento; propor perfil de processo parametrizado.
12. Ergonomia: medir o usuário, sem tabela genérica.

## Proposta
Fluxo G0 a G8 (contexto de uso, criticidade C0 a C3, requisitos, viabilidade, conceito com Pugh, risco com FMEA leve, cena e verificação espacial, provas baratas, protótipo e uso) e escada de maturidade M0 (ideia) a M5 (validado em uso). Nenhum modelo é chamado de produto abaixo de M4 (C1) ou M5 (C2 e C3).

## Categorias de peças (13) e criticidade
Decorativas C0; organizadores C1; suportes e fixações C1 a C3; caixas e invólucros C1 a C2; reposição C1 a C2; mecanismos C2; gabaritos C1 a C2; alimentos C3; vestíveis e ortopédicos C3; brinquedos C3; modelos e cosplay C0 a C1; veículos e exterior C2 a C3; eletrônica com calor C2. Para alimentos, pele, crianças, uso de celular em moto e ensaios de veículo: **Informação normativa não localizada na base de conhecimento atualizada.**

## Plano de implementação (a aprovar; plano detalhado antes de cada fase)
F0 registro e maturidade; F1 skill `uso-e-viabilidade-3d`; F2 catálogo de componentes e plausibilidade; F3 verificação espacial (`espacial.py`); F4 cena, vistas e SVG 1:1; F5 usabilidade e ergonomia; F6 provas baratas (fatia de teste); F7 redesenho do suporte e casos por categoria; F8 governança, ebook e perfil de processo. Recomendação: executar F0 a F3 e avaliar.

## Melhorias esperadas (indicadores a medir; sem linha de base numérica hoje)
Peças C1 a C3 com requisito funcional verificado (hoje 0); falhas de função pegas antes da impressão; dados implausíveis aceitos (hoje 2, meta 0); peças com rótulo de maturidade; impressões descartadas por erro de encaixe ou função (registrar desde a primeira); tempo da verificação espacial (24 s medido, 6 direções).

## Limites
Fontes majoritariamente comerciais; normas vistas só por resumo; sem simulação física; dados do celular são estimativas de tabela (posição de câmera, USB e botões não informada); peças C3 não devem ser produzidas só com este método; escolha de material para calor e sol pendente.

## Decisões pendentes do usuário
1. Aprovar fluxo G0 a G8, escada M0 a M5 e criticidade C0 a C3.
2. Aprovar skill `uso-e-viabilidade-3d` e fases F0 a F3.
3. Suporte de celular passa a constar como M2 (rascunho).
4. Fornecer posição de câmera, USB e botões do Galaxy A57, largura real com capa e diâmetro do guidão medido.
5. Material para calor e sol: PETG com teste de exposição ou outra forma de imprimir ASA.

## Execução das fases F0 a F3 (24/09/2026)
Aprovadas as decisões 1, 2 e 3. Executadas F0 (maturidade e criticidade), F1 (skill `uso-e-viabilidade-3d`, requisitos), F2 (catálogo de componentes, plausibilidade) e F3 (`scripts/espacial.py`, integrado ao ciclo). Resultado: o ciclo reprova o suporte atual em R1. Registro em `cofre-obsidian/Registro - F0 a F3 - Uso e viabilidade.md`. Pendentes: F4 a F8 e as decisões 4 e 5 (dados do componente e material).
