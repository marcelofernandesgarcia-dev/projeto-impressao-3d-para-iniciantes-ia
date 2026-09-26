---
tipo: registro
status: ativo
data: 2026-09-26
resumo: Revisão assistida por IA das lições do banco do ebook (321 antes, 286 depois, contando esta nota): achados, correções feitas nas fontes e no importador, o que ficou de fora do ebook e o que continua dependendo da revisão humana do usuário.
fonte: varredura automatizada do banco ebook/ebook.sqlite em 26/09/2026 e correções nos arquivos de origem; conferência com config/projeto.json
---
# Revisão das lições do ebook (26/09/2026)

Contexto: [[Registro - Banco de dados do ebook]], [[Guia Mestre - classificação e plano de incorporação]] e [[Notebook Fronteiras - classificação e plano de incorporação]]. **Limite importante:** esta é uma **revisão assistida por IA**. Ela **não** marca nenhuma lição como `revisado_por_humano`; a marca continua em 0 nas 286 lições, e o ebook segue com o aviso "aguardando revisão humana antes de publicar". Só o usuário pode dar essa revisão.

## O que foi verificado (por varredura do banco)
Dado pessoal (nome de familiar, CPF, e-mail), termos institucionais, caminho pessoal, segredo ou credencial, números desatualizados (folga), suporte v2 tratado como ativo, hipótese sem marca, lições duplicadas, muito curtas ou muito longas, e marca de IA.

## Achados e o que foi feito
| Achado | Quantidade | Ação |
|---|---|---|
| Nome de familiar, CPF ou e-mail nas lições | 0 | nada a fazer |
| Folga de 0,3 mm citada como valor atual (agora 0,25 mm, tipo close, informada em 26/09/2026) | 8 lições em 7 notas | fontes corrigidas: restrições da A1 mini, placa de teste, encaixe pino e soquete, calibração de folga (nota e doc), guia técnico e `docs/biblioteca.md`; a data da mudança ficou registrada em cada frase |
| Caminho pessoal do Windows (`C:\Users\...`) no texto | 8 lições | o importador passou a mascarar o início do caminho (`<pasta do usuário>`), com teste; o restante do caminho fica |
| Guia de backup e conector com comandos de credencial (`Authorization: Bearer ...`) | 2 lições | a nota saiu do ebook (guia operacional pessoal) |
| Notas operacionais que mudam todo dia (estado atual, índice gerado, decisões, pendências, métricas de sessão) | 5 notas, cerca de 40 lições | saíram do ebook; continuam no cofre |
| Estudos duplicados em `docs/` e no cofre (uso e viabilidade, OpenSCAD, vídeos) | 27 grupos de texto repetido | a cópia de `docs/` saiu; ficou a do cofre |
| Texto integral do Guia Mestre do usuário (compilado de sites de terceiros) | 1 lição de 31 mil caracteres | já excluído na curadoria; regra "sem cópia de terceiros" |
| Termos institucionais | 5 lições | são a própria regra de uso pessoal ("nenhum dado institucional entra"); mantidas, **decisão do usuário** se o ebook publicado deve trazer essa regra |
| Marca de IA | todas as lições têm | ok |
| Lições muito curtas (menos de 80 caracteres) | 5 | só títulos de índice; sem ação |

## Situação depois da revisão
286 lições, todas com capítulo; 15 capítulos; 7 fontes de links; 28 pendências extraídas; 21 medições (3 não verificadas: folga, camada de cor e tombamento). Banco recriado do zero e conferido por teste (`tests/test_ebook_curadoria.py`).

| Capítulo | Lições |
|---|---|
| 1 Por que modelar em 3D por código | 23 |
| 2 Preparando o ambiente | 9 |
| 3 Seu primeiro modelo | 16 |
| 4 Automatizando e verificando | 14 |
| 5 Uma biblioteca de módulos | 21 |
| 6 Encaixes e folgas | 9 |
| 7 Duas cores e arte em camadas | 15 |
| 8 Fatiando no Bambu Studio | 5 |
| 9 Licenças e venda com segurança | 3 |
| 10 Do desenho ao design | 27 |
| 11 Pensar no uso antes de modelar | 37 |
| 12 OpenSCAD com IA: estudos, skills e guia técnico | 28 |
| 13 Letreiros da família | 35 |
| 14 O cofre como memória do projeto | 27 |
| 15 Aprender com fontes externas | 17 |

## O que continua dependendo do usuário
1. **Revisão humana das 286 lições** (marcar cada uma). Sugestão: revisar por capítulo, começando pelos de conteúdo mais estável (1 a 9); os capítulos 10 a 15 refletem decisões recentes.
2. Decidir se o ebook publicado mantém a **regra de uso pessoal** e as menções à família.
3. **Trechos de código e figuras**: tabelas vazias.
4. Os números com natureza "informado" (folgas, valores de fatiamento do notebook) só viram "confirmado" com peça impressa.
5. Licença da fonte Segoe Script antes de qualquer venda, e decisão de venda em geral.

## Como reproduzir
`python scripts/sincronizar_cofre.py`, apagar `ebook/ebook.sqlite`, `python ebook/importar.py`, `python ebook/exportar.py --situacao`. Depois de mudar `ebook/capitulos.json`, sempre recriar o banco.
