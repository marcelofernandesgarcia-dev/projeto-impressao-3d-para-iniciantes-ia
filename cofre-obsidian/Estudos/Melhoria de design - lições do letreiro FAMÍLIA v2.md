---
tipo: estudo
status: ativo
data: 2026-09-26
resumo: Comparação do letreiro FAMÍLIA v2 com as referências (rascunho do autor e imagens de IA), lista do que faltou no design, causas de processo e técnica, e as regras criadas (critérios de design, portão 6b e bloco fidelidade exigido pelo ciclo).
fonte: comparação feita em 26/09/2026 entre a prancha stl/pranchas/familia_v2_x_referencia.png (render do v2 e imagem de IA) e as notas de referência; parecer do usuário de 25/09/2026
---
# Melhoria de design: lições do letreiro FAMÍLIA v2

Parecer do usuário (25/09/2026): "a criação ficou boa, porém abaixo do que imaginava". Detalhes do modelo em [[Letreiro FAMÍLIA v2 (disco e haste)]]; referências em [[Rascunho FAMÍLIA (autor)]] e [[Referências Gemini FAMÍLIA (IA)]]. Decisão e pendências em [[02 Decisões]] e [[03 Pendências]].

## O que a comparação mostra (observação minha, a confirmar pelo autor)
| Aspecto | Referência | Letreiro v2 | Tipo de causa |
|---|---|---|---|
| Silhueta do coração | coração inteiro, cheio, com ponta | bandeja achatada, cortada na base, com espiga | técnica (achatado para caber em 42 mm de altura e na luz) |
| Volume | letras grossas de bordas suaves, coração bombeado como vidro | extrusões retas de 10 mm, sem chanfro nem arredondamento | técnica (só `linear_extrude`) |
| Composição | nomes dentro do coração; coração sobre e atrás da palavra | nomes num bloco separado à direita, com sublinhado e espinha | processo (não perguntei o estilo; repeti a solução da v1) |
| Estilo dos nomes | cursiva em relevo sobre o coração | letra de forma estreita de 6 mm | técnica (fonte cursiva com licença pendente) |
| Acabamento visível | base de laje com placa; sem marcas de montagem | faixa de ligação e fendas da base visíveis | design (encaixe pensado só para montar) |
| Acento do Í | letra com acento limpo | polígono solto | técnica |

## Causas de processo
1. **Pulei etapas da skill `ideia-para-peca-3d`:** alternativas (etapa 4), prancha comparativa e checklist de fidelidade com o usuário (etapa 6). Só a etapa 5 (ciclo) foi feita.
2. **Ciclo verde foi tratado como sinal de qualidade.** Ele prova medidas, encaixe e estabilidade, não aparência.
3. **Proporções vieram de foto sem escala** e nunca foram postas lado a lado com o resultado antes de apresentar.
4. **Trocas entre fidelidade e impressão não foram declaradas** (coração achatado, nomes fora do coração).

## O que foi criado (26/09/2026)
- `referencias/criterios-de-design.md` na skill: oito perguntas obrigatórias e o modo de comparar (mesma vista da referência, prancha, listar diferenças, mostrar nos programas e narrar).
- Etapa **6b, portão de design**, na skill.
- **Gate no código** (`scripts/regras.py`): ideia de `rascunho_do_autor` ou `imagem_de_ia` só passa de M2 com o bloco `fidelidade` no `meta.json` (alternativas >= 2, prancha, checklist, resultado "aprovada"); 5 testes novos.
- Catálogo de problemas e banco do ebook atualizados.

## Plano para a próxima versão do letreiro (proposta, aguarda decisão do usuário)
1. Preencher o checklist de fidelidade com o usuário olhando a prancha; ele diz o que mais pesa (volume, coração, nomes, base).
2. Gerar 2 ou 3 alternativas de coração e nomes (por exemplo: coração cheio bombeado com nomes em relevo; coração vazado com luz; coração plano com nomes gravados), sempre na mesma vista da referência.
3. Técnicas a estudar e testar: coração 3D por `hull` de esferas ou `rotate_extrude`, chanfro nas letras, fonte cursiva de licença aberta para os nomes (a licença da Segoe Script segue pendente), base com placa e borda.
4. Apresentar nos programas, narrando cada decisão.

Nada disso foi modelado ainda.

## Atualização de 26/09/2026
O usuário pediu que as melhorias sejam adotadas como aprendizado: ver [[Técnicas de design - aprendidas no letreiro FAMÍLIA]]. Alternativas geradas em [[Letreiro FAMÍLIA - alternativas de coração e nomes]].
