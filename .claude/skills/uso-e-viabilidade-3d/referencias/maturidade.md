# Escada de maturidade (M0 a M5)

Proposta do projeto (estudo de 24/09/2026), inspirada em POC, EVT e DVT da literatura de desenvolvimento de produto. O nível fica em `params/<modelo>.meta.json` e no cabeçalho do `.scad`. O ciclo mostra o nível e **reprova** o rótulo `produto` abaixo do mínimo da criticidade (tabela em `config/projeto.json`, `maturidade.produto_minimo`).

| Nível | Rótulo | O que já foi provado | Pode ser chamado de |
|---|---|---|---|
| M0 | Ideia | nada | ideia |
| M1 | Conceito | ficha de uso, criticidade e requisitos escritos | proposta |
| M2 | Rascunho geométrico | ciclo de fabricação aprovado; função **não** provada | rascunho |
| M3 | Conceito verificado | requisitos automáticos verificados na cena espacial; prova 1:1 em papel | conceito verificado |
| M4 | Protótipo testado | impresso; teste com o componente real cumpre os requisitos manuais | protótipo |
| M5 | Validado em uso | usado no contexto real, sem falha nos modos de risco | produto |

## Mínimo para "produto" (configurável)
C0 e C1: M4. C2 e C3: M5.

## Como subir de nível
- **M2 para M3:** todos os requisitos com método `analise` passam no ciclo; ficha de uso e requisitos validados; gabarito 1:1 conferido com o componente real.
- **M3 para M4:** impressão feita; requisitos com método `teste` ou `demonstracao` com `estado_manual: verificado` e `evidencia`.
- **M4 para M5:** uso real, no contexto da ficha, pelo tempo combinado, sem falha; registro no cofre.
- **Nunca suba o nível por confiança.** Suba com evidência registrada.

## Como descer
Se o contexto de uso mudar, a peça for alterada na geometria ou o componente mudar de medida, o nível volta ao último provado para a nova situação.

## Publicação (regra de 26/09/2026, do plano do notebook Fronteiras)
Fonte: pesquisa do usuário (informado): a comunidade de criadores só considera válido um modelo gerado ou renderizado depois de **impresso e testado fisicamente**; renderização de malha é diferente de imagem de IA generativa. Regra do projeto: **nada é publicado abaixo de M5** (validado em uso); use foto do produto real como capa; marque o apoio de IA; confira a licença (nota de licenciamento no cofre).
