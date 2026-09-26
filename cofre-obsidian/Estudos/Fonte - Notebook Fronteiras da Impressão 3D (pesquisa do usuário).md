---
tipo: estudo
status: ativo
data: 2026-09-26
resumo: Registro da pesquisa do usuário no Gemini Notebook "Fronteiras da Impressão 3D: Do Software ao Design Estrutural" (29 fontes), validada por ele; lista das fontes, o que foi lido e o resumo por tema; informação confiável fornecida pelo usuário (natureza informado).
fonte: notebook do usuário no Gemini Notebook (link privado), lido em 26/09/2026 pelo navegador do usuário; conteúdo validado por ele; as 29 fontes originais não foram conferidas pelo assistente
---
# Fonte: Notebook "Fronteiras da Impressão 3D" (pesquisa do usuário)

**Autoria e natureza:** pesquisa feita e **validada pelo usuário** no Gemini Notebook; entra no sistema como informação confiável fornecida por ele (natureza "informado"), como o [[Fonte - Guia Mestre de impressão 3D (pesquisa do usuário, texto integral)]]. Valores que dependem da máquina só ficam "confirmados" com peça impressa e medida. Análise e plano: [[Notebook Fronteiras - classificação e plano de incorporação]]. Relacionadas: [[Guia Mestre - classificação e plano de incorporação]], [[Técnicas de design - aprendidas no letreiro FAMÍLIA]], [[Licenciamento e venda de modelos 3D]], [[Regra - Proibido alucinar]].

## O que foi lido (26/09/2026)
- Lista das **29 fontes** do notebook (uma delas, o endereço da all3dp, aparece com aviso de erro de importação; o painel mostra 28 fontes ativas).
- Títulos das **22 notas salvas** e de 3 infográficos.
- **13 perguntas e respostas** do painel de conversa, quase por inteiro.
- **Não lido:** o conteúdo individual das 22 notas salvas e dos 3 infográficos; trechos finais de algumas respostas longas ficaram cortados na leitura. O texto integral do notebook não foi copiado para o cofre (fica no notebook do usuário).

## Fontes do notebook (títulos como aparecem)
1. 3 Exercícios para melhorar sua percepção visual no desenho (vídeo)
2. 14 melhores softwares gratuitos de modelagem 3D em 2026 (blog Meshy AI)
3. 22 Dicas do Bambu Studio Para Melhorar Suas Impressões 3D (3D Fila)
4. AI CAD Design with OpenSCAD and Anthropic's Claude 3.5 Sonnet (3D Printer Academy)
5. An experiment in SCAD using Claude (r/3Dprinting)
6. Bambu Studio Modifier Operation Guide
7. Página do produto Bambu Lab A1 mini Combo (em espanhol)
8. Curso gratuito de Bambu Studio, aula 1 (vídeo)
9. Claude Code e OpenSCAD formam uma combinação poderosa: classificador de parafusos (r/3Dprinting)
10. Como fazer modelagem de personagem 3D no Blender: 9 etapas
11. Configurações para miniaturas (r/BambuLab)
12. Control Your Bambu Lab 3D Printers with AI: Bambu MCP Server (vídeo)
13. Design for Additive Manufacturing (DfAM): revisão abrangente (Researcher.Life)
14. Développons avec Simon 10: Claude Code com OpenSCAD (vídeo)
15. Essencial (APVM)
16. all3dp: converter arquivos SCAD em STL (com aviso de erro)
17. Impressão 3D, como começar da impressora às skills para Claude Code e Codex
18. Mapeamento UV (Wikipédia)
19. Modelos 3D usando Claude (r/ClaudeAI)
20. Modos de Pensar a Modelagem 3D Aplicada ao Ensino de Design (PUC-Rio)
21. OpenSCAD Claude Code Skill (GitHub)
22. Os elementos da forma de arte
23. Our thoughts on the recent discussion regarding AI generated models (fórum)
24. Parametric design in OpenSCAD (Original Prusa)
25. Peça 3D Perfeita sem Modelar, Claude + OpenSCAD (vídeo)
26. Prompt Engineering for CAD Modeling (SimuTecra)
27. Silhuetas e curvas características (Luiz Velho, IMPA)
28. Subdivisão de superfícies (Wikipédia)
29. Seminário de iniciação científica da UEFS: modelagem 3D e preservação da arquitetura

## Resumo por tema
- **CAD paramétrico com Claude e OpenSCAD:** a IA escreve e refatora o `.scad`; o usuário re-renderiza (F5/F6), envia captura de tela e pede ajustes. Casos citados: funil rosqueável de garrafa PET, classificador de parafusos (cerca de 20 minutos), redutor de duto, recipiente de emergência (cerca de 45 minutos), pódios com rabo de andorinha.
- **Ciclo físico e DfAM:** funil em PETG quebrou na junção ao remover suporte; parede de 1,6 mm com degrau de 90°; correção para 2,0 mm e transição cônica, sem suporte.
- **Fatiamento no Bambu Studio:** camada de 0,20 mm (padrão), 0,08 mm (fina) e 0,28 mm (rápida); gyroid recomendado, lightning frágil; infill de 10 a 15% (decorativo) e 20 a 30% (funcional); 2 paredes (decorativo) e 3 a 5 (funcional); costura alinhada ou atrás; suporte em árvore ou normal; velocidade de parede externa cerca de 170 mm/s e de deslocamento 350 mm/s para impressoras de mesa móvel (A1 e A1 mini).
- **STL contra 3MF:** STL só geometria; 3MF projeto completo (configurações, cores, posição, suportes); no MakerWorld o 3MF traz perfil validado pelo criador.
- **Miniaturas em FDM:** bico de 0,2 mm, camada de 0,06 a 0,08 mm, 4 paredes, até 100 mm/s, suporte em árvore fino.
- **Automação:** servidor MCP da Bambu Lab (comandos por Telegram, várias impressoras).
- **Comunidade e ética:** publicar só depois de imprimir e testar; foto do produto real como capa; renderização de malha não é imagem de IA.
- **Aprendizagem:** exercícios de percepção visual (espaço negativo, desenho cego, ponta-cabeça), experimentação abstrata no Blender, Tinkercad para primitivos, teoria de UV e subdivisão.

## Achado nosso relacionado (26/09/2026)
Um 3MF que não foi salvo pelo Bambu Studio abre **só com a geometria** (sem placas nem cores). Convenção prevista para a Fase 2 do plano (ainda não aplicada): STL do OpenSCAD para geometria; 3MF salvo pelo Bambu Studio para projeto.
