---
tipo: estado
status: ativo
data: 2026-09-25
resumo: Estado atual do projeto 3D em uma página: onde estamos, últimas atividades, próximo passo e mapa de onde está cada coisa. Leia esta nota primeiro ao retomar.
fonte: repositório impressao-3d (params, config, testes) e notas do cofre; atualizada por scripts/cofre.py checkpoint
fatos:
  - maturidade do suporte v2 = M2 <- params/suporte_celular_moto_v2.meta.json#maturidade
  - criticidade do suporte v2 = C3 <- params/suporte_celular_moto_v2.meta.json#criticidade
  - maturidade do letreiro FAMÍLIA = M2 <- params/letreiro_familia.meta.json#maturidade
---
# Estado atual: Impressão 3D com IA

Projeto **pessoal** (uso e cunho pessoal, ver [[Regra do projeto - Uso pessoal]]): aprender e automatizar modelagem 3D por código para uma futura Bambu Lab A1 mini. Índice geral: [[Impressão 3D com IA - MOC]]. Decisões: [[02 Decisões]]. Pendências: [[03 Pendências]].

## Regras vigentes (uma linha cada)
- Nada de dado institucional; dados da família só o mínimo, nomes reais só em arquivo local (`params/*.local.json`).
- **Proibido alucinar:** fato do projeto vem de arquivo verificável ou nota com fonte; sem fonte, diga que não localizou. Ver [[Plano - Cofre como memória do projeto]].
- Depois de analisar um produto, **perguntar** se deve apresentá-lo nos programas ([[Regra - Validar antes de apresentar nos programas]]).
- Referências do usuário (rascunhos, desenhos, imagens) são arquivadas na hora em `Referências/` ([[00 Índice de referências]]); imagens só no cofre local.
- Peça funcional só é "produto" com maturidade M4 (C0 e C1) ou M5 (C2 e C3).

## Onde estamos
- Repositório local `C:\Users\marce\Projetos\impressao-3d`; GitHub privado `marcelofernandesgarcia-dev/projeto-impressao-3d-para-iniciantes-ia`.
- Ciclo `python scripts/ciclo.py <modelo>` verifica fabricação, maturidade, requisitos de uso e retenção espacial.
- Todos os modelos estão em **M2** (rascunho geométrico); **nada foi impresso** e a impressora ainda não foi adquirida. Produtos anteriores (suporte de celular v2, letreiro FAMÍLIA) estão **em arquivo** por decisão do usuário.
- **Chaveiro do robozinho (26/09/2026):** quatro versões, todas M2 e fatiadas só no Bambu Studio: relevo em uma cor, duas etapas preto e branco, escudo v1 e escudo v2 (robô de 35 mm com linhas vazadas); os escudos usam pausa de camada (a validar). Ver [[Chaveiro robozinho]] e [[Chaveiro robozinho - escudo preto e branco]].
- **Acervo de referências:** 220 imagens em 22 temas (MakerWorld e Pinterest), só consulta ([[Referências web - índice]]); ficha e mapa de técnicas em `Estudos/`.
- **Estudo de técnicas e de 6 modelos CC0 lidos em 3MF:** [[Estudo de técnicas nas referências - análise, comparativo e plano de evolução - 26-09-2026]] e [[Estudo de 5 modelos CC0 no Bambu Studio - análise e lições - 26-09-2026]]. Plano de evolução E1 a E8 aprovado pelo usuário.
- Regra de abertura (26/09/2026): ao abrir o projeto, OpenSCAD e Bambu Studio sobem juntos, em uma instância cada.
- Skills do projeto: [[Skill ideia-para-peca-3d]], [[Skill openscad-parametrico]], [[Skill uso-e-viabilidade-3d]] e `acompanhamento-visual` (ritual de telas).

## Últimas atividades

- 2026-12-14 14:23: Etapas 2A e 2B do MVP web (mesa 180x180, diagramas SVG, perfis de objetivo, calibracao de folgas e galeria de sintomas), estrutura Antigravity (AGENTS.md, .agents/, unofficial-bambu-mcp) e estudo oficial da A1 mini; 670 testes verdes
- 2026-12-14 11:14: Fase 1 MVP web (app_web.py, web/index.html, tradutor_erros.py, preflight.py): interface guiada para iniciantes na A1 mini, presets seguros, traducao de erros em 3 partes, pre-voo com camada de pausa e 665 testes verdes; video demo narrado com Kokoro (F:\kokoro-tts)
- 2026-09-26 16:38: Atualizacao geral: README, Estado atual, Guia tecnico, indice; licoes propostas P1-P8; backup local verificado; push para o GitHub
- 2026-09-26 16:29: 5 modelos CC0 + exemplo estudados por completo: 3MF lidos, fatiados na A1 mini, fichas 00 a 05 e sintese no cofre, ferramenta estudar_3mf com testes; capitulo 16 do ebook atualizado
- 2026-09-26 15:45: Estudo de tecnicas nas referencias: 21 modelos lidos, analise por familia, comparativo antes e agora, plano E1-E8, material do ebook (capitulo 16) e Artifact para revisao
- 2026-09-26 15:26: Acervo de referencias web: 220 imagens em 22 temas (MakerWorld e Pinterest), script referencias_web.py com testes, ficha de estudo e mapa de tecnicas; Printables bloqueado por verificacao anti-robo; classificacao de cor por busca (hipotese)
- 2026-09-26 14:40: Escudo v2 (robo 35 mm, linhas vazadas): ciclo aprovado M2, aberto no OpenSCAD e Bambu, pausa na camada 13, fatiado 4,84 g e 17 min; prancha v1 x v2 enviada
- 2026-09-26 14:23: Caminho B do chaveiro: escudo preto e branco, ciclo aprovado M2, aberto no OpenSCAD (F5) e Bambu Studio, pausa na camada 13, fatiado 4,73 g e 16 min; nada enviado a impressora
- 2026-09-26 14:12: Referencias de chaveiros em 2 cores arquivadas (escudo SUA LOGO AQUI e LOTUS); estudo de tecnicas registrado; aguardando escolha do caminho para o robozinho
- 2026-09-26 13:51: Chaveiro robozinho em duas etapas (preto/branco): 3 partes, ciclo aprovado, fatiado no Bambu (placa 1 preto 2,57 g; placa 2 branco 1,73 g); OpenSCAD com F5; janela travada do Lenovo Vantage cobre o viewport

## Próximo passo
1. **Com o usuário (validação):** plano E1 a E8 e lições candidatas ([[Aprendizados validados - projeto 3D]]); checklist de fidelidade do escudo v2 olhando a prancha; qual etapa começar (E1 fichas restantes ou E2 ferramenta de cores discretas).
2. **Assistente (E1b, parte 2):** refazer a classificação de cor do acervo web com o filtro de cor do MakerWorld (`multiColor=false` ou `true`). A parte 1 foi concluída: [[Ficha 3MF 07 - Anjo com pausa de camada]] confirma a pausa de camada em arquivo real.
3. **Depende da impressora (E7):** medir folgas, linha mínima e validar a pausa de camada em peça impressa.
4. **Pendências antigas com o usuário:** revisão humana das 286 lições do ebook; licença da fonte Segoe Script (só se houver venda); Google Drive para o backup automático e conector do Obsidian ([[Guia - Backup e conector do Obsidian]]).
5. **Agendadas sem data:** Guia Mestre, Fases 4 e 5 ([[Guia Mestre - classificação e plano de incorporação]]).
6. **Abrir conversa nova:** a sessão de 26/09/2026 foi longa; retomar por esta nota e por [[03 Pendências]].

## Onde está cada coisa
- Código e testes: `scripts/`, `lib/`, `modelos/`, `params/`, `componentes/`, `tests/`. Skills: `.claude/skills/`.
- Busca no cofre: `python scripts/cofre.py buscar termo`. Índice das notas: [[01 Índice]].
- Referências arquivadas: `Referências/` e `Referências/Web/` (cofre local). Espelho versionado: `cofre-obsidian/` (sem imagens; `scripts/sincronizar_cofre.py`).
- Acervo de imagens e 3MF de terceiros (fora do Git): `C:\Users\marce\OneDrive\Imagens\IMAGENS REFERENCIAS 3D` (OneDrive pessoal), com `_modelos_3mf\originais`, `estudos` e `projetos_a1mini`.

## Como ler o cofre (para a IA)
Ler esta nota e [[03 Pendências]]; depois **buscar** por termo em vez de abrir notas inteiras; conferir números no arquivo de origem; registrar com `checkpoint` ao terminar cada unidade de trabalho.

## Decisão de 2026-09-26: produtos em arquivo
Nenhum produto iniciado prossegue (suporte de celular v2, letreiro FAMÍLIA v2 e alternativas). O material fica como arquivo e fonte de lições, sem apagar nada ([[02 Decisões]]). No "Próximo passo" acima, ficam sem efeito os itens que dependem de produto: medir LED e luminária, escolher filamento translúcido e fatiar A3, B1, B2 e B3 (ver [[03 Pendências]]). O rumo seguinte é definido pelo usuário.
