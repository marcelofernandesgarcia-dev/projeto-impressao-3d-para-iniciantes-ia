---
tipo: regra
status: ativo
data: 2026-09-25
resumo: Regra do usuário de 25/09/2026: proibido alucinar; fato do projeto vem de arquivo verificável ou de nota com fonte, número em resposta cita a fonte, e o script confere os fatos declarados nas notas.
fonte: pedido do usuário de 25/09/2026 (conversas longas levam a IA a alucinar); plano do cofre
---
# Regra: proibido alucinar

Definida pelo usuário em 25/09/2026: o cofre existe para gastar menos tokens, buscar rápido e preservar contexto, e **conversas longas levam a IA a possíveis alucinações. Proibido alucinar.** Faz parte do [[Plano - Cofre como memória do projeto]] e vale junto com a [[Regra do projeto - Uso pessoal]].

## 1. Hierarquia de fontes
1. **Arquivo verificável do projeto:** `params/`, `componentes/`, `config/`, testes, código.
2. **Nota do cofre com `fonte`** (e, se houver número crítico, com `fatos:` conferidos).
3. **Fonte externa consultada na sessão** (link ou página lida).
4. **Memória do modelo: não vale como fonte de fato do projeto.**

## 2. Antes de afirmar
- Citar arquivo, função, parâmetro, número ou norma só depois de verificar que existe (busca no repositório ou `python scripts/cofre.py buscar`).
- Número em resposta: citar a fonte ou marcar **estimativa** ou **hipótese**. Estimativa do fatiador é estimativa; medida informada pelo usuário e não conferida é **informada**.
- **Sem fonte:** `Informação não localizada no cofre nem nos arquivos do projeto.` Norma: `Informação normativa não localizada na base de conhecimento atualizada.`

## 3. Fatos verificáveis nas notas
Nota com número crítico declara no frontmatter:
```
fatos:
  - largura do celular = 82.8 <- componentes/galaxy_a57_capa_robusta.json#dimensoes.largura.valor
```
Formato: `rótulo = valor <- arquivo do repositório#chave.subchave` (índice de lista com número). `python scripts/cofre.py verificar` confere o valor no arquivo e **reprova** divergência, arquivo ausente, chave inexistente e caminho fora do repositório. Um teste roda a verificação no cofre real.

## 4. Depois de compactação de contexto
O resumo automático não é fonte. Reler [[00 Estado atual]] e [[03 Pendências]] e conferir no arquivo qualquer número antes de usá-lo.

## 5. Auditoria por amostragem (fim de cada fase)
Escolher ao menos 5 afirmações numéricas do último relatório e conferir cada uma com a fonte; registrar no [[00 Estado atual]] (`checkpoint`) o resultado e corrigir o que divergir.

## 6. Limites
As checagens automáticas cobrem só os fatos declarados. O resto depende da disciplina desta regra e da auditoria.
