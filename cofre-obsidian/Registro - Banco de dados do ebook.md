---
tags: [impressao-3d, registro, ebook, banco-de-dados]
data: 2026-09-24
tipo: registro
status: ativo
resumo: Banco de dados SQLite do ebook do projeto (capítulos, lições, medições, erros); detalhes e comandos em ebook/README.md; atividade pessoal.
---
# Registro: banco de dados do ebook

Detalhes e comandos: `ebook/README.md` no repositório. Vale a [[Regra do projeto - Uso pessoal]]: ebook e banco são atividade pessoal, sem vínculo institucional.

- **Tecnologia:** SQLite (aberto, sem servidor), esquema versionado em `ebook/esquema.sql`. O banco em si é regenerável e fica fora do Git.
- **Importador:** lê as notas deste cofre (cópia em `cofre-obsidian/`) e os `docs/`, divide em seções, atribui cada uma a um dos 9 capítulos e extrai pendências e links. Roda de novo sem duplicar.
- **Curadoria:** medições (16) e erros com correção (7) ficam em JSON revisado à mão. Cada medição tem natureza e o campo verificado; 3 valores provisórios constam como NÃO verificados.
- **Proteções:** bloqueia seção com CPF ou e-mail; exclui a pasta Pessoal; marca conteúdo com apoio de IA e sem revisão humana.
- **Estado em 24/09/2026:** 115 seções importadas, 9 capítulos preenchidos, 25 pendências abertas, 0 lições revisadas por humano. 294 testes passam.
- **Foco assumido:** iniciantes em modelagem por código com OpenSCAD e Bambu Lab, com IA como assistente (as perguntas 2 e 3 do plano ficaram sem resposta explícita; landing page = fase própria).

Próximos passos: revisão humana das lições, preencher trechos de código e figuras, e plano separado da landing page. Ver [[Impressão 3D com IA - MOC]], [[Licenciamento e venda de modelos 3D]].
