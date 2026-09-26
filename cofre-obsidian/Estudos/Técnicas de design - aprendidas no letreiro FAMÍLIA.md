---
tipo: estudo
status: ativo
data: 2026-09-26
resumo: Técnicas de modelagem e de processo de design adotadas como aprendizado a partir do letreiro FAMÍLIA (chanfro por degraus, superfície bombeada, espiga escondida, forma inteira, comparação na mesma vista, uma cor por peça); adoção pedida pelo usuário em 26/09/2026.
fonte: skill ideia-para-peca-3d (referencias/tecnicas-de-design.md e criterios-de-design.md) e modelos/letreiro_familia_v3_alternativas.scad
---
# Técnicas de design adotadas

Decisão do usuário (26/09/2026): as melhorias de design do plano devem ser **adotadas como aprendizado e ampliação do conhecimento**. Origem: [[Melhoria de design - lições do letreiro FAMÍLIA v2]]; aplicação em [[Letreiro FAMÍLIA - alternativas de coração e nomes]].

## Técnicas de modelagem (detalhe e código na skill)
- **Chanfro por degraus** em vez de `minkowski`: letras com acabamento e peso, custo baixo.
- **Superfície bombeada por fatias** (perfil de quarto de círculo): coração com volume, como a referência.
- **Espiga escondida** sob a linha de base: as letras se unem por baixo, sem faixa visível.
- **Forma inteira e escalada** (coração de dois círculos e um quadrado a 45°): nunca cortar a ponta; declarar qual proporção seguiu (rascunho ou imagem).
- **Inserto que começa antes da face**: evita faces coplanares.
- **Uma cor por peça, só preto e vermelho**: texto claro sobre placa escura usa a outra cor.
- **Acento como peça limpa e separada**.

## Técnicas de processo
1. Comparar com a referência **na mesma vista** (câmera fixa) e por prancha comparativa (HTML), antes de apresentar.
2. Gerar 2 ou 3 alternativas paramétricas (`alt`) e escolher com o usuário pelo checklist de fidelidade.
3. Mostrar e narrar nos programas: o uso dos programas ensina o usuário.
4. Portão de design no código: ideia de rascunho ou imagem só passa de M2 com bloco `fidelidade` no meta.

## Onde está o quê
`.claude/skills/ideia-para-peca-3d/referencias/`: `tecnicas-de-design.md` (como), `criterios-de-design.md` (o que perguntar), `checklist-fidelidade.md` (com o usuário). Regra no código: `scripts/regras.py`. Capítulo 10 do ebook: "Do desenho ao design".
