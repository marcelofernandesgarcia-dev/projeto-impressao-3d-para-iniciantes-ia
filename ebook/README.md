# Banco de dados do ebook

Banco SQLite (formato aberto, sem servidor) que reúne o que foi aprendido no projeto para virar um ebook para iniciantes em modelagem 3D por código (OpenSCAD e Bambu Lab), com a IA como assistente.

> **Regra do projeto: uso e cunho pessoal.** Este banco e o ebook são atividade pessoal, para ajudar minha filha, e não têm vínculo com o órgão nem com o cargo público. Sem dado, marca ou conta institucional. Venda é decisão à parte. Informação normativa não localizada na base de conhecimento atualizada.

## Como usar
```bash
python ebook/importar.py            # lê cofre-obsidian/ e docs/, mais medicoes.json e erros.json
python ebook/exportar.py            # gera ebook/saida/ (Markdown por capítulo, CSV e JSON)
python ebook/exportar.py --situacao # só mostra o que ainda falta
python -m unittest tests.test_ebook
```
Para ler direto do cofre Obsidian: `python ebook/importar.py --cofre "C:\Users\marce\Cerebro Pessoal\Impressão 3D"`.
O banco (`ebook/ebook.sqlite`) e a saída (`ebook/saida/`) não são versionados: regeneram-se com os comandos acima.
**Depois de mudar `capitulos.json` (padrões ou exclusões), apague `ebook/ebook.sqlite` e importe de novo:** a importação é idempotente mas não remove lições que deixaram de valer (uma lição excluída ou reclassificada ficaria no banco).

## O que tem no banco
| Tabela | Conteúdo |
|---|---|
| `capitulo` | ordem, título, público, status (definidos em `capitulos.json`) |
| `licao` | seções das notas, com fase, fonte, marca de IA e de revisão humana |
| `medicao` | valor, unidade, **natureza**, método, data e **verificado** (curadas em `medicoes.json`) |
| `erro_e_correcao` | o que deu errado, causa e correção (curados em `erros.json`) |
| `trecho_de_codigo`, `figura` | reservadas: figura exige texto alternativo |
| `fonte` | links de referência (só o link; licença "nao_avaliada" até alguém conferir) |
| `pendencia` | itens abertos, extraídos das seções "Pendências", "Limites", "Lacunas" e "Riscos" |

## Regras que o código faz cumprir
- **Nada de dado pessoal:** seção com CPF ou e-mail não entra no banco (o importador avisa). A pasta `Pessoal` do cofre é excluída.
- **Nenhum valor sem contexto:** medição sem unidade, método, data, natureza ou `verificado` é recusada. Valor provisório nunca pode constar como verificado.
- **IA sinalizada:** toda lição sai com o aviso de apoio de IA e, até haver revisão humana, com o aviso "Aguardando revisão humana antes de publicar".
- **Sem cópia de terceiros:** só links e resumos próprios; transcrições e textos alheios não entram.
- **Importação idempotente e em uma transação:** rodar de novo atualiza sem duplicar; se falhar, nada fica pela metade.

## Ainda não feito
- Revisão humana das lições (todas em `revisado_por_humano = 0`).
- Trechos de código e figuras: as tabelas existem, mas não foram preenchidas.
- Landing page e venda: fase própria, com plano separado.
