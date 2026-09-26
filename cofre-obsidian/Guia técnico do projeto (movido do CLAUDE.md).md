---
tipo: guia
status: ativo
data: 2026-09-25
resumo: Referência técnica do projeto 3D movida do CLAUDE.md em 25/09/2026 (fatos verificados, ciclo, biblioteca, arte em camadas, ebook, letreiro FAMÍLIA, skills e verificação espacial); buscar por termo em vez de abrir inteira.
fonte: CLAUDE.md do repositório impressao-3d (versão anterior, no Git) e notas do cofre
---
# Guia técnico do projeto (movido do CLAUDE.md)

Estas seções ficavam no `CLAUDE.md` e eram carregadas a **cada** conversa. Foram movidas para o cofre (extração literal, sem alteração de conteúdo) para diminuir a carga fixa de arranque, conforme o [[Plano - Cofre como memória do projeto]]. O `CLAUDE.md` guarda só as regras, o protocolo de sessão e ponteiros; consulte esta nota por **busca** (`python scripts/cofre.py buscar termo`). A versão anterior do `CLAUDE.md` continua no histórico do Git.

Ver [[00 Estado atual]] e [[Impressão 3D com IA - MOC]].

## Fatos verificados (fonte oficial)
- Volume de impressão do A1 mini: 180 x 180 x 180 mm (páginas oficiais de especificação técnica da Bambu Lab, consultadas em 24/09/2026).
- Temperatura máxima do bico 300 °C e da mesa 80 °C (mesma fonte, via busca).
- Materiais sem câmara fechada: PLA, PETG, TPU. Não recomendados: ABS, ASA, PC, PA (mesma fonte).
- Bambu Studio CLI: `--slice`, `--load-settings`, `--load-filaments`, `--outputdir`, `--export-3mf`, `--arrange` (wiki oficial do BambuStudio no GitHub). Uso real ainda não testado.

## Automação do ciclo (Fase 3, verificado em 24/09/2026)
- Comando padrão: `python scripts/ciclo.py <modelo> [--conjunto <nome>] [--comparar-motores]`. Toda geração de STL passa por ele; ele confere volume (180 mm), medidas esperadas e registra `stl/manifesto.json`. Limites em `config/projeto.json`, nunca no código.
- Testes: `python -m unittest discover -s tests` (44 testes, só biblioteca padrão). Rodar antes de dar qualquer mudança por concluída.
- **Motor:** Manifold é o padrão. Medido em grade de 400 furos: Manifold 371 ms, CGAL 195 s (mesma caixa envolvente). Não usar CGAL para peças com muitos furos.
- **Limite de tempo:** matar `openscad.com` não encerra o `openscad.exe` filho; o código usa `taskkill /T`. Não trocar por `subprocess.run(timeout=...)`.
- **Conjunto de parâmetros inexistente:** o OpenSCAD ignora em silêncio e gera o modelo padrão; o `ciclo.py` valida antes. Manter a validação.
- Fatiamento por linha de comando funciona (ver `docs/fatiamento-cli.md`). Tempo e filamento vêm do `.3mf` **fatiado** (`Metadata/slice_info.config`), lido por `scripts/fatiamento.py`; o `.3mf` de projeto (Ctrl+S) não os contém.
- Bambu Studio: nunca chamar `open_application`; ver skill `acompanhamento-visual`.

## Biblioteca de módulos (Fase 4, verificado em 24/09/2026)
- Módulos em `lib/` (texto, argola, moldura, standee, encaixe), documentados em `docs/biblioteca.md`. Reutilizar antes de escrever geometria nova; todo módulo novo entra com `assert` de parâmetros e testes de medida, volume, borda e erro em `tests/test_biblioteca.py`.
- `lib/padroes.scad` e `config/projeto.json` guardam os mesmos valores; um teste garante a igualdade. Alterar os dois juntos.
- `python scripts/ciclo.py` agora também mede o volume do STL (`volume_mm3`) e a área em balanço (`balanco_mm2`, faces suspensas além de 45°). Toda peça imprimível deve ter 0 mm². O Bambu Studio vem com suporte desligado: o fatiamento sozinho não prova que dispensa suporte.
- `.esperado.json` aceita `{"medidas": [...], "imprimivel": false}` para vistas de conferência (peça montada) e componentes que não vão sozinhos à impressora (texto de cor).
- Peça com encaixe: orientação de impressão é decisão de projeto (`imprimir = true` vira a metade B). Sem virar, a verificação de balanço reprova.
- OpenSCAD: comparação de números decimais em `assert` falha nas bordas por erro de ponto flutuante; testar bordas com margem de 0,01 mm.
- **Folga:** no modelo (geometria) **ou** compensação do fatiador (`xy_hole_compensation`/`xy_contour_compensation`), nunca as duas; a folga dobra. Hoje o projeto usa a geométrica (0,3 mm diametral = 0,15 mm por lado, provisória, coerente com faixas de vídeos, não com fabricante). Calibração preparada em `docs/calibracao-folga.md`, ainda não executada (sem impressora).
- STL de IA ou de terceiros: rodar `python scripts/analisar_stl.py` antes de fatiar; reescalar por medida real (`--medida z=122`), pois a escala do modelo vem errada. Nunca enviar desenho de menor de idade a plano gratuito de serviço externo (o resultado pode ficar público em CC BY 4.0); decisão do usuário em 24/09/2026.
- O ciclo agora confere também malha fechada (toda peça imprimível) e `componentes` (peças separadas) quando declarado no `.esperado.json`; texto que deve ser uma peça só usa `componentes: 1`.
- 160+ testes, só biblioteca padrão.

## Parâmetros provisórios (vêm do roteiro do usuário, sem fonte verificada)
Parede mínima 1,2 mm (ideal 2 mm); folga de furos 0,25 mm (tipo close; antes 0,3 mm); balanços até 45 graus; chanfro em vez de filete nas bordas inferiores. Validar com impressão real após a compra.

## Conjuntos de parâmetros e estabilidade (letreiro v2)
- `ciclo.py` aplica cada conjunto de `params/<modelo>.json` com `-D chave=valor` (nunca `-p/-P`, que ignora variáveis não literais em silêncio).
- `.esperado.json` aceita `"em_pe": true`: o ciclo calcula centro de massa e ângulo de tombamento e reprova abaixo de `angulo_tombamento_min_graus` (15°, provisório).
- Fontes Impact e Segoe Script são da Microsoft: conferir licença antes de comercializar.

## Arte em camadas de cor (Fase 4c)
- Uma cor = um SVG com o mesmo enquadramento; `lib/arte_extrudada.scad` empilha as camadas e o modelo gera uma parte por cor, apoiada em z = 0.
- O Bambu Studio ignora as cores do 3MF do OpenSCAD (só lê a geometria): use um STL por cor e troque o filamento de cada peça no Bambu.
- `.esperado.json` aceita `"camada_de_cor": true` (espessura mínima `camada_cor_min_mm`, provisória) e `"soma_de_partes": [...]` (sem interferência).

## Banco de dados do ebook (`ebook/`)
- SQLite regenerável: `python ebook/importar.py` e `python ebook/exportar.py` (ver `ebook/README.md`). O `.sqlite` e a saída não são versionados.
- Nenhuma medição entra sem unidade, método, data, natureza e `verificado`; valor provisório nunca é "verificado". Seção com CPF ou e-mail é barrada. Todo conteúdo sai marcado como apoio de IA e aguardando revisão humana.

## Letreiro FAMÍLIA e parâmetros locais
- `params/<modelo>.local.json` (fora do Git) guarda dados pessoais, como os nomes de familiares. Um conjunto local pode herdar de um versionado com `"_base"`; nos arquivos versionados só há marcadores (NOME1 a NOME4).
- No `letreiro_familia`, a faixa de linha de base sob a palavra e sob cada nome une as letras; o acento do Í é desenhado à parte, preso ao I. Palavra mais funda (44 mm) que o coração para o letreiro parar em pé (ângulo de tombamento mínimo 15°, provisório).
- Imagens de IA enviadas pelo usuário são só referência (sem redistribuir), mas **são arquivadas no cofre local** em `Impressão 3D/Referências/`, com nota de metadados e sha256; **nunca vão para o Git** (o espelho `cofre-obsidian/` exclui imagens de `Referências`: `scripts/sincronizar_cofre.py`).

## Skill `ideia-para-peca-3d` (`.claude/skills/`)
- Use ao receber ideia, rascunho, imagem de IA ou vídeo de referência para virar peça, ou quando uma peça "não ficou como esperado". Fluxo: entender (dizer o que entendeu e esperar confirmação) → classificar → traduzir em restrições físicas → 2 ou 3 alternativas → verificar com o ciclo → comparar com a referência (prancha e checklist) → registrar e aprender.
- O catálogo `referencias/catalogo-problemas.md` cresce a cada problema novo. Imagens de IA e de terceiros são só referência e ficam **arquivadas só no cofre local** (`Referências/`), nunca no Git. Rascunhos e desenhos do autor ou da família são obra original: **sempre arquivar** no cofre local, na hora em que chegam (regra de 25/09/2026). Pranchas saem em `stl/pranchas/` (fora do Git).

## Skill `openscad-parametrico` (`.claude/skills/`)
- Use ao criar, depurar ou verificar um `.scad`: especificação verificável (`novo_modelo.py` cria modelo, params e `.esperado.json` a partir do esqueleto), ordem de construção, maquete do componente real (`%`, só na parte "conferencia", nunca na peça impressa), `lint_scad.py`, ciclo do projeto.
- Motor padrão: OpenSCAD 2025.09 (Manifold). PythonSCAD é só opção (testado em 24/09/2026, sem ganho comprovado).
- Só entra em `idiomas-testados.md` o que foi executado aqui; o que veio de vídeo fica em `hipoteses-a-validar.md`. Medidas de componente sem fonte são marcadas como provisórias.
- Caso-piloto: `modelos/suporte_celular_moto.scad` (berço + apoio no guidão; Galaxy A57 com capa robusta, guidão 22 mm (teste), cinta 25 mm, informados e não conferidos; sem impressão real).

## Skill `uso-e-viabilidade-3d`, maturidade e verificação espacial (F0 a F3, 24/09/2026)
- Origem: o suporte de celular para moto passou no ciclo de fabricação e não prendia o celular. O ciclo agora também verifica **uso**. Estudo: `docs/estudo-uso-viabilidade-2026-09-24.md`.
- Todo modelo em `modelos/` precisa de `params/<modelo>.meta.json` (`maturidade` M0 a M5, `criticidade` C0 a C3, `apresentado_como`). O ciclo mostra o nível e **reprova** o rótulo `produto` abaixo do mínimo da criticidade (`config/projeto.json`, `maturidade.produto_minimo`). Nenhum modelo atual passou de M2: nada foi impresso nem validado em uso.
- Requisitos verificáveis em `params/<modelo>.requisitos.json` (validados por `scripts/requisitos.py`): ID, "deve", critério, método, natureza e fonte. Termo vago exige critério numérico. Os de método `analise` são medidos pelo ciclo (`scripts/espacial.py`: retenção por varredura, folga, interferência, zona livre, empilhamento); os de `teste` e `demonstracao` ficam `pendente` até haver `estado_manual` e `evidencia`.
- Componentes reais em `componentes/*.json` (dimensão, natureza `medido`, `informado`, `estimado` ou `hipotese`, fonte, data). Faixas plausíveis em `config/projeto.json` são **provisórias** e pedem confirmação, não proíbem. `componentes/vinculos.json` liga variáveis do `.scad` ao catálogo (fonte única de verdade; divergência reprova).
- Maquetes dos componentes entram no modelo como **partes** (`maquete_celular`, `maquete_guidao`), sem `%`, listadas no `.esperado.json` com `"imprimivel": false`. A parte `conferencia` continua só para olhar.
- **Regra de segurança da verificação espacial:** erro ou aviso do OpenSCAD é falha, nunca "sem colisão". Só a frase "top level object is empty", sozinha, vale como interseção vazia.
- Limites: geometria apenas (sem simulação de vibração, fadiga, fluência ou calor); retenção mede translações e basculamentos até o ângulo do requisito. Uso de celular em moto, alimentos, pele e crianças: `Informação normativa não localizada na base de conhecimento atualizada.`
- Estado do piloto: `suporte_celular_moto` é M2, C3, e o ciclo o **reprova em R1** (o celular sai livre por +Z e por levantar o lado -Y). Isso é o comportamento correto até o redesenho (F7).
- **Versão 2 do suporte (24/09/2026):** `modelos/suporte_celular_moto_v2.scad` (garras, trava por parafuso M4, canal da cinta). O ciclo a aprova (R1 retido em todos os modos com o parafuso); M2, C3, nunca impresso. A v1 continua reprovando em R1 de propósito, como registro. A tolerância de interseção é 0,01 mm3: com 1 mm3 um contato fino e longo passava despercebido (teste de regressão).

## STL e 3MF (convenção de 26/09/2026)
Geometria em **STL** (do OpenSCAD e do ciclo). O projeto do fatiador (cores, filamento, placas) em **3MF salvo pelo Bambu Studio**: um 3MF montado por script abriu só com a geometria e sem as placas. Para montar projetos por placa, `scripts/placas_3mf.py --stl-por-placa` gera um STL por placa. Ver [[Fonte - Notebook Fronteiras da Impressão 3D (pesquisa do usuário)]].

## Parede modelada e perímetros do fatiador
Parede modelada (no `.scad`): mínimo de 1,2 mm. Perímetros (wall loops, no fatiador): 2 bastam em peça decorativa e 3 a 5 em peça funcional ou grande (pesquisa do usuário, informado). São grandezas diferentes; ver `ajustes-e-tolerancias.md`.


## Ferramentas de referência e estudo (26/09/2026)
- `scripts/silhueta_svg.py`: gera camadas SVG em mm a partir de uma imagem (recorte GrabCut, regiões e linhas marcadas à mão). O modo `--placa` posiciona o robô num enquadramento de escudo; `--linhas` recorta linhas vazadas. **Extração automática de contorno de ilustração fotográfica não serviu** (manchas, branco estilhaçado); as linhas são marcadas à mão.
- `scripts/referencias_web.py`: baixa, valida (Pillow) e registra imagens de referência por tema, gera notas `tipo: referencia` com SHA-256 (compatíveis com `referencias.verificar_integridade`) e o índice. 22 temas definidos. A classificação de cor vem do termo de busca (hipótese).
- `scripts/estudar_3mf.py`: leitura somente leitura de um 3MF do Bambu Studio (licença, autor, objetos, volumes, placas, escalas, filamentos, código por camada, malhas embutidas ou em `3D/Objects/`, parâmetros). O 3MF de projeto **não contém G-code**; a estimativa vem do fatiamento no aplicativo. O código de troca ou pausa por camada fica em `Metadata/custom_gcode_per_layer.xml` (nenhum dos 6 modelos estudados o tem).
- MakerWorld: filtros por URL `licenses=CC0` (domínio público) e `multiColor=false` ou `true`; o Bambu Studio baixa e abre pelo botão "Baixar e abrir" e grava o 3MF em Downloads. O Printables fica atrás de verificação anti-robô (não contornar).
- Identificação de impressora no 3MF: `printer_model_id` `N1` = A1 mini, `C11` = P1P, `C12` = P1S (lidos dos arquivos estudados).
