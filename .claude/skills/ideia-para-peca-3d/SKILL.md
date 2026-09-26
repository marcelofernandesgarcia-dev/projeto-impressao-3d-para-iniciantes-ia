---
name: ideia-para-peca-3d
description: Transforma ideias e referências do usuário (rascunho fotografado, imagem gerada por IA, vídeo, descrição) em uma peça 3D fiel à intenção e imprimível, e resolve problemas de design no caminho. Use sempre que o usuário trouxer uma ideia, esboço ou imagem de referência para virar peça (letreiro, chaveiro, arte em camadas, encaixe), pedir ajuste de design de uma peça que "não ficou como esperado", ou pedir alternativas visuais antes de modelar.
---

# Ideia para peça 3D

Objetivo: reduzir a distância entre o que o usuário imagina e o que sai da impressora. O projeto já verifica a parte **física** (peça única, sem suporte, em pé, sem interferência). Esta skill cuida da parte que faltou no letreiro FAMÍLIA: **entender a referência, propor alternativas e comparar com o que o usuário queria**.

> **Regra do projeto: uso e cunho pessoal.** Nada institucional entra aqui (dado, marca, conta, e-mail). Ver `CLAUDE.md`.

## Quando NÃO usar
Ajuste numérico simples de um modelo que o usuário já aprovou (mude o parâmetro e rode o ciclo). Fatiamento e cálculo de custo têm suas próprias etapas.

## Fluxo (não pular etapas)

### 0. Arquivar a referência (na hora, antes de qualquer análise)
Todo rascunho, desenho, ideia ou imagem que o usuário enviar vai para o cofre **agora**; a imagem do chat só existe no registro local da sessão.
1. Ache a imagem: `python scripts/referencias.py listar --sessao <id da sessão do projeto 3D> --ultimas 5` (o id é obrigatório; só essa sessão é lida).
2. Arquive: `python scripts/referencias.py capturar --sessao <id> --linha N --slug nome-curto --titulo "..." --origem obra_do_autor|imagem_de_ia|terceiros --descricao "só o que a imagem mostra"` (ou `registrar --arquivo` para um arquivo em disco).
3. Descreva **só o que se vê** e marque "a confirmar pelo autor". Proporções e medidas tiradas da imagem são **estimativas sem escala**.
4. No `params/<modelo>.meta.json` do modelo, `origem_da_ideia` e `referencias` (nomes das notas). Ideia vinda de `rascunho_do_autor` ou `imagem_de_ia` **sem referência arquivada reprova o ciclo**.
5. Imagens ficam só no cofre local; sincronize com `python scripts/sincronizar_cofre.py` (o espelho do repositório exclui imagens).

### 1. Entender (antes de criar qualquer arquivo)
- **Comece pelo briefing de peça** (`modelos-de-documento/briefing.md`, uma página com os cinco elementos: papel, contexto, dimensões, saída e restrições, já com as restrições do projeto preenchidas). O usuário diz o que sabe; você completa o padrão e **lista as suposições**.
- Descreva a referência **elemento por elemento** e separe o que é **estrutural** (segura a peça) do que é **decorativo** (dá caráter): estilo da letra, volume, acabamento, posição, cor.
- Se houver mais de uma referência (rascunho e imagem de IA, por exemplo), diga qual manda em cada aspecto e onde elas divergem.
- Devolva ao usuário, usando `modelos-de-documento/entendimento.md`: **o que entendi**, **o que assumi** e **no máximo quatro dúvidas**. Espere a resposta. Nunca resolva uma dúvida por suposição em silêncio: se houver dois sentidos possíveis, ou pergunte, ou construa os dois e diga que são as duas leituras.
- Confirme a autoria do rascunho (o usuário ou a filha). Se for da filha, aplique o protocolo de autoria do Bloco 3.

### 2. Classificar
- Peça **funcional** (encaixe, carga) ou **decorativa** (letreiro, arte)? Unidades? Onde fica (mesa, parede, mão)?
- A impressão 3D é o melhor processo para isto? Quantas unidades?
- Envolve dado pessoal? Nomes e dados da família só em `params/<modelo>.local.json` (fora do Git); o repositório usa marcadores.

### 3. Traduzir em restrições físicas
Consulte `referencias/catalogo-problemas.md` e `referencias/cores-e-acabamentos.md`. Confira sempre: cores sem AMS (peças separadas, ou pausa de camada, esta ainda a validar), estabilidade em pé, balanço de 45°, parede e traço mínimos, folga de encaixe, orientação de impressão, cabe em 180 mm.

### 4. Alternativas (2 ou 3, baratas)
Gere variantes paramétricas com rótulo e diga **a diferença de cada uma em uma frase**, usando `modelos-de-documento/variantes.md`. Renderize em **vistas comparáveis** (mesma câmera, projeção ortográfica frontal, mais uma inclinada e iluminada). Decisões de leitura de texto nunca só pela vista de cima.

### 5. Verificar (o que o projeto já faz)
`python scripts/ciclo.py <modelo> --conjunto <variante>` para cada alternativa: peça única e fechada, sem suporte, sem interferência, em pé, cabe na mesa. Não declare pronto sem isso.

### 6. Comparar com a referência
- Monte a prancha: `python .claude/skills/ideia-para-peca-3d/scripts/prancha_comparativa.py --ref <imagem> --modelo <render> --legenda-ref "..." --legenda-modelo "..." --titulo "..."`. A saída vai para `stl/pranchas/` (fora do Git).
- Preencha `referencias/checklist-fidelidade.md` **com o usuário**: ele aponta o que difere. Registre a resposta literal.
- Se a distância for de estilo (letra, acabamento) e o modelo não alcançar, diga isso: proponha vetorização do traço (Bloco 3) ou outro processo, em vez de fingir que resolveu.

### 6b. Portão de design (obrigatório antes de apresentar e antes de M3)
Responda por escrito, na nota do modelo, às perguntas de `referencias/criterios-de-design.md` (silhueta, volume, composição, estilo da letra, acabamento visível, base, detalhes, cor e material, face voltada para a mesa), olhando a prancha. Só depois apresente a peça nos programas e narre as decisões. Para ideias de `rascunho_do_autor` ou `imagem_de_ia`, o `params/<modelo>.meta.json` só aceita maturidade M3 ou acima com o bloco `fidelidade` (`alternativas` >= 2, `prancha`, `checklist`, `resultado: "aprovada"`); o ciclo reprova sem ele. Ciclo verde **não** é sinal de que o design está bom.

### 7. Registrar e aprender
- Nota no cofre `Impressão 3D/` e cópia para `cofre-obsidian/` no repositório; commit e push.
- Todo problema novo entra em `referencias/catalogo-problemas.md` com sintoma, causa e solução, e no banco do ebook (`ebook/erros.json`).
- Medições só entram no banco com unidade, método, data e "verificado".

## Regras de honestidade e proteção
- **Imagens de IA e de terceiros são só referência** (sem redistribuir). **Arquive toda referência no cofre local, na hora**, em `Cerebro Pessoal/Impressão 3D/Referências/<data>_<nome>/` com nota de metadados e sha256; **nunca no Git**. **Rascunhos e desenhos do autor ou da família são obra original: sempre arquivar.** A imagem colada no chat só existe no registro local da sessão do projeto 3D: recupere de lá (só dessa sessão).
- **Fontes:** prefira fontes de licença aberta; Impact e Segoe Script (Microsoft) exigem conferir a licença antes de vender.
- **Nunca invente** norma, número, prazo, medida ou resultado. Sem fonte: "não verificado". Norma não localizada: escreva `Informação normativa não localizada na base de conhecimento atualizada.`
- **Marque o que teve apoio de IA** e o que ainda não foi impresso. Estimativas do fatiador são estimativas.
- **Plano antes da ação:** para criar ou alterar arquivos, apresente o plano e espere a validação. Leitura e inspeção são livres.
- Valores provisórios (folga 0,15 mm por lado, tombamento mínimo 15°, camada de cor 0,8 mm) ficam marcados como provisórios até haver peça impressa.

## Arquivos desta skill
- `referencias/catalogo-problemas.md`: sintoma, causa, solução (todos vividos neste projeto).
- `referencias/checklist-fidelidade.md`: perguntas para comparar peça e referência (com o usuário).
- `referencias/tecnicas-de-design.md`: como fazer no OpenSCAD (chanfro, superfície bombeada, espiga escondida, forma inteira, comparação na mesma vista).
- `referencias/criterios-de-design.md`: critérios de aparência, volume e fidelidade que o ciclo não verifica (portão 6b).
- `referencias/cores-e-acabamentos.md`: como traduzir "bronze", "vidro", "madeira" em decisões reais.
- `modelos-de-documento/briefing.md`, `entendimento.md` e `variantes.md`: gabaritos do pedido de peça, da etapa 1 e da etapa 4.
- `scripts/prancha_comparativa.py`: gera a página lado a lado (só biblioteca padrão do Python).

## Origem
Nascida do estudo de quatro vídeos (`docs/estudo-videos-2026-09-24.md`) e do teste do letreiro FAMÍLIA (`docs/letreiro-familia.md`). O que veio dos vídeos é hipótese até ser testado.
