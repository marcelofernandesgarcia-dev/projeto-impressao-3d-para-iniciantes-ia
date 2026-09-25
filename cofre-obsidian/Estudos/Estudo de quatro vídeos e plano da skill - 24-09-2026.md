---
tipo: estudo
status: ativo
data: 2026-09-24
resumo: Estudo de quatro vídeos de referência e o plano que originou a skill ideia-para-peca-3d.
---
# Estudo de quatro vídeos e plano da skill de design (24/09/2026)

> Regra do projeto: uso e cunho pessoal. Fontes de terceiros: aqui só há resumos próprios e links. O que vem dos vídeos **não foi validado por teste**, salvo onde indicado. Texto produzido com apoio de IA, aguardando revisão humana.
> Versão completa e formatada: artefato privado https://claude.ai/artifact/WZYXMvg2s7YBzcKk9bcaZs

## Vídeos lidos (transcrição completa)
| # | Vídeo | Canal | Ideia central |
|---|---|---|---|
| 1 | https://youtu.be/1f1iztw1lvY | R3lab (2021) | Cinco passos: planejar no papel; prever a função e testar; modelagem paramétrica; modelar já fatiando; aproveitar o que só a impressão 3D faz |
| 2 | https://youtu.be/x-ULKsRkJdI | 3DWillCNC (2021) | Imagem de referência importada e calibrada no CAD, perfil traçado por cima; nada menor que o bico; orientação de impressão; STL binário refinado |
| 3 | https://youtu.be/Rqe_tLIvRcc | 3DWillCNC | CAD paramétrico para peça com encaixe; base com chanfro (não arredondada); tampa como corpo novo; folga de cerca de 0,25 mm nas faces |
| 4 | https://youtu.be/GCQEKc8RA4w | CTRL 3D | Nada flutuando; apoio na mesa; deitada sem suporte, em pé com suporte; pausa de camada para trocar filamento sem AMS; giroide e mínimo de 10% |

## O que muda no projeto
- Já temos: paramétrico, verificação a cada geração, apoio na mesa, parede e camada mínimas.
- Parcial: chanfro em vez de arredondado (hoje só checamos o balanço de 45°).
- Divergente: folga. Usamos 0,15 mm por lado (provisório); o vídeo cita cerca de 0,25. Manter até calibrar com peça impressa.
- Novo, a validar: **pausa de camada** para cor sem AMS (alternativa a colar peças); referência traçada sobre imagem; perguntar se a impressão 3D é o melhor processo.

## Por que o FAMÍLIA não ficou como esperado
Passou nas verificações físicas, mas a leitura da referência foi incompleta (caráter, volume, acabamento); uma dúvida (o sentido de "liga") foi resolvida por suposição; nenhuma checagem comparava com a referência; faltou rodada barata de alternativas visuais.

## Plano da skill `ideia-para-peca-3d`
Fluxo: entender (dizer o que entendeu e confirmar) → classificar → traduzir em restrições físicas → 2 ou 3 alternativas → verificar (ciclo existente) → comparar com a referência (prancha lado a lado e checklist de fidelidade) → registrar e aprender (cofre, GitHub, banco do ebook).
Componentes: `SKILL.md`, catálogo de problemas (sintoma, causa, solução), checklist de fidelidade, modelos de documento e script da prancha comparativa.
Proteções: uso pessoal; imagens de IA e de terceiros só como referência (não guardadas); nomes da família só em arquivo local; nunca inventar norma ou medida; plano antes da ação.
Etapas: rascunho e catálogo com os casos PAPAI, arte em camadas e FAMÍLIA; modelos e checklist; script da prancha; caso-piloto (refazer o FAMÍLIA); teste da pausa de camada; registro.

## Pendências
Nada dos vídeos validado por mim; licença da fonte Segoe Script; conferência das regras antes de vender (**informação normativa não localizada na base de conhecimento atualizada**). Vídeos sugeridos para a próxima rodada (não analisados): letreiro maternidade (7mindlab 3D), baixo-relevo (RichardMax3D), STL colorido com partes separadas (Hugo Lopes 3D).
