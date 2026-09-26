---
tipo: plano
status: ativo
data: 2026-09-26
resumo: Classificação por tema do notebook Fronteiras da Impressão 3D contra o sistema (classes A a F), decisões aprovadas em 26/09/2026 e plano em quatro fases mais o fatiamento junto à Fase 4 do Guia Mestre; as Fases 1 a 4 estão concluídas (o fatiamento segue com a Fase 4 do Guia Mestre, agendada).
fonte: análise de 26/09/2026 da leitura do notebook e dos arquivos do projeto; decisões do usuário na conversa de 26/09/2026
---
# Notebook Fronteiras: classificação e plano de incorporação

Fonte: [[Fonte - Notebook Fronteiras da Impressão 3D (pesquisa do usuário)]]. Plano anterior do mesmo tipo: [[Guia Mestre - classificação e plano de incorporação]]. Relacionadas: [[Técnicas de design - aprendidas no letreiro FAMÍLIA]], [[Licenciamento e venda de modelos 3D]], [[02 Decisões]] e [[03 Pendências]]. A página de apresentação foi publicada como Artifact privado na conversa de 26/09/2026.

**Classes:** A já temos · B incorporar e testar · C estudo e registro · D exige decisão · E não se aplica agora · F diverge do que temos.

## Classificação (resumo)
| Tema do notebook | Classe | Onde entra ou por que fica de fora |
|---|---|---|
| Modelagem paramétrica por código com Claude e OpenSCAD; laço de captura de tela | A | já é o núcleo do projeto; as 4 vistas (`scripts/vistas.py`) cobrem a captura |
| Ciclo físico: relatório de falha e refatoração (funil PET em PETG) | B | relatório de falha física na skill `uso-e-viabilidade-3d`; lição no catálogo de problemas e no ebook (Fase 2) |
| Pesquisa de medida padrão (rosca e bocal PET) | B | permitida com fonte citada e registrada como "informado" (Fase 2) |
| STL contra 3MF | A | convenção: STL do OpenSCAD para geometria, 3MF salvo pelo Bambu Studio para projeto (Fase 2) |
| Projeto multicolorido em 3MF (AMS) | E | impressora de uma cor; depende da pergunta sobre AMS lite |
| Perfil de fatiamento (camadas, infill, paredes, costura, suporte, velocidades) | B | perfil "informado" testado no Bambu Studio; **junta-se à Fase 4 do Guia Mestre, agendada** |
| Duas paredes bastam em peça decorativa | F | não conflita: parede modelada (1,2 mm) e perímetros do fatiador são grandezas diferentes (Fase 2) |
| Modificadores locais e ajuste por objeto | B | Fase 4 do Guia Mestre |
| Miniaturas em FDM | C | fora do escopo; estudo e backlog |
| Servidor MCP da Bambu Lab; skills de terceiros; Meshy e geradores de malha | D | **não instalar e sem fotos da família** (decisões mantidas); rever com plano próprio |
| Comunidade e ética (publicar só impresso e testado) | A | regra de publicação: nada abaixo de M5, com foto real e aviso de apoio de IA (Fase 2) |
| Exercícios de percepção visual | B | passo opcional do checklist de fidelidade e opção `--invertida` na prancha (Fase 3) |
| Projetos para iniciantes e catálogo | C | backlog sem modelar |
| Trilha de aprendizagem guiada | C | nota nova (Fase 4) |
| Página do produto A1 mini Combo (AMS lite) | E | confirmado em 26/09/2026: a impressora do usuário é só de uma cor, sem AMS lite |

## Decisões aprovadas em 26/09/2026
Fases 1 a 4 em sequência, com confirmação do usuário ao fim de cada uma; registrar os números de fatiamento como "informado", sem alterar código e sem tratá-los como confirmados; manter a decisão de não instalar MCP, skills de terceiros nem Meshy; regra de publicação (nada abaixo de M5, foto real, aviso de IA); opção de prancha invertida com teste. **Respondido em 26/09/2026:** a A1 mini do usuário é só de uma cor, sem AMS lite; os itens de cor e de 3MF multicolorido ficam na classe E. A classificação foi tratada como validada ao aprovar a execução.

## Fases
| Fase | Conteúdo | Situação |
|---|---|---|
| 1 | Registro: nota da fonte, esta classificação, decisões, pendências, memória | **concluída em 26/09/2026** |
| 2 | Falha física, lições e regras: relatório de falha física, lições do funil e do PETG (catálogo e ebook), pesquisa de medida com fonte, convenção STL e 3MF, regra de publicação, distinção parede modelada e perímetros | **concluída em 26/09/2026** |
| 3 | Técnicas de percepção no checklist de fidelidade e opção `--invertida` na prancha | **concluída em 26/09/2026** |
| 4 | Trilha de aprendizagem guiada (documentação) | **concluída em 26/09/2026** ([[Trilha de aprendizagem - do parâmetro à peça fatiada]]) |
| (fatiamento) | Perfil de fatiamento nos projetos A1, A2 e A3 | junto à Fase 4 do Guia Mestre, agendada sem data |
