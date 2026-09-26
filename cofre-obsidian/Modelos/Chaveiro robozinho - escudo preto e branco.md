---
tags: [impressao-3d, modelo]
criado: 2026-09-26
status: modelado-e-verificado
tipo: modelo
data: 2026-09-26
resumo: Caminho B do chaveiro robozinho: robô em silhueta gráfica sobre escudo, preto e branco por pausa de camada; M2, fatiado, nunca impresso.
---
# Chaveiro robozinho: escudo preto e branco (caminho B)
Índice: [[Impressão 3D com IA - MOC]] · Teste anterior: [[Chaveiro robozinho]] · Estudo: [[Chaveiros em duas cores - análise de duas referências - 26-09-2026]] · Decisões: [[02 Decisões]]

Escolha do usuário em 26/09/2026, entre três caminhos propostos: **B, silhueta gráfica sobre placa**; formato **escudo**, **50 mm** de altura total, **só o robô**, **preto e branco**. Referências: [[Robozinho chatbot com barba (referência de chaveiro)]], [[Chaveiro preto e branco em relevo (modelo SUA LOGO AQUI)]] e [[Chaveiros LÓTUS em duas cores, cores invertidas]].

## Projeto
- **Uma peça só**, deitada, sem suporte. Escudo de 44 x 50 mm (com a aba da argola no topo, 9 mm de diâmetro, furo de 4,5 mm), topo reto com cantos chanfrados e fundo em ponta suave.
- **Preto (base):** 2,4 mm (12 camadas de 0,2 mm). **Branco (relevo):** 1,2 mm (6 camadas) com um **filete** de 1,2 mm a 2 mm da borda e o **robô** de 32 mm de largura (cerca de 27,7 mm de altura).
- No robô branco, a **viseira** e os **pneus** ficam vazados e mostram o preto; olhos e sorriso são relevos brancos sobre a viseira; a barba é branca e liga cabeça e corpo. Sem peças soltas nem encaixe.
- Total 44 x 50 x 3,6 mm, volume de 4825 mm³.

## Como se imprime (a validar)
Imprime-se o preto até a camada 12 (2,4 mm) e **troca-se o filamento para o branco** numa **pausa** inserida na camada 13 (2,60 mm). No Bambu Studio o marcador "Pausar" foi adicionado por clique direito no controle de camadas ("Adicionar pausa"); o menu não ofereceu "trocar cor" com um só filamento no projeto.

## Verificação
- **Ciclo** (`python scripts/ciclo.py chaveiro_robozinho_placa`): aprovado; peça única, sem suporte, cabe na mesa; conjunto sem interferência entre as partes de conferência. M2, C0.
- **Bambu Studio** (perfil "Bambu Lab A1", não A1 mini; estimativa): 4,73 g, 9 min 24 s de impressão, 16 min 8 s no total, 1 filamento, com a pausa na camada 13. **Nada foi enviado à impressora.**
- **OpenSCAD:** modelo aberto e renderizado (F5) no notebook, sem janela por cima.

## Limites
- **Pausa de camada continua não validada** na impressora real: só o fatiador aceitou o marcador. Como a impressora é de um filamento por vez, a troca é manual; o procedimento exato no aparelho não foi verificado.
- Robô reduzido a 32 mm: dedos, antenas com bolinha, gravata, placa CHATBOT e textura da barba não existem. Proporções estimadas sem escala.
- Origem da imagem a confirmar; uso pessoal, sem venda. Espessuras, alturas e folgas provisórias até haver peça impressa.
- Fidelidade não validada pelo usuário; a peça segue em M2.

## Arquivos (repositório `C:\Users\marce\Projetos\impressao-3d`)
`modelos/chaveiro_robozinho_placa.scad`, `params/chaveiro_robozinho_placa.*`, `assets/svg/chaveiro_robozinho_pl_*.svg` (gerados por `scripts/silhueta_svg.py --placa 44 50 32 22 41.4`).

## Prancha comparativa com as três referências (26/09/2026)
`stl/pranchas/chaveiro_escudo_x_tres_referencias.html` e `.png` (fora do Git): as três referências ([[Robozinho chatbot com barba (referência de chaveiro)]], [[Chaveiro preto e branco em relevo (modelo SUA LOGO AQUI)]], [[Chaveiros LÓTUS em duas cores, cores invertidas]]) ao lado do escudo em preto e branco, inclinado e de topo. As cores da vista são só de apresentação (o STL não tem cor).

**Leitura do assistente, a confirmar pelo usuário no checklist de fidelidade:**
- **Bate com o escudo "SUA LOGO AQUI":** base preta, filete branco acompanhando o contorno, arte branca em relevo, cantos superiores chanfrados, aba com furo.
- **Diferenças para o escudo:** a referência tem formas grandes e grossas e o contorno com entalhes; o robô tem partes finas (braços, antenas) e sobra bastante área preta em volta; as bordas da referência parecem chanfradas/arredondadas, as nossas são retas (não verificado se é chanfro real).
- **Diferenças para o LÓTUS:** a referência usa arte de linha (traços); o robô é uma silhueta cheia, sem linhas internas, e perdeu o detalhe.
- **Diferenças para a imagem do robô:** rosto, barba e corpo reconhecíveis; faltam dedos, bolinhas das antenas, gravata, placa e fones.
- **Ideias a testar (não feitas):** ampliar o robô dentro do escudo; acrescentar **linhas pretas vazadas** dentro do branco (contorno do capacete, braços, rodas) para recuperar detalhe, ao estilo do LÓTUS; chanfrar as bordas do filete e da moldura; aproximar o filete da borda.

## Observação do usuário sobre o fatiamento (26/09/2026)
O usuário enviou uma captura do Bambu Studio e disse que "ficou bem diferente" das imagens da prancha. **Verificado no aplicativo:** a captura mostrava a **camada 13** (2,60 mm, a primeira do branco) com o controle de camadas parado ali; o Bambu destaca a camada atual, que mostra só as paredes do robô e um enchimento esparso em cruz no corpo (as camadas seguintes cobrem esse enchimento). Na **camada 18** (3,60 mm) o topo está inteiro e liso. Como o projeto tem **um só filamento** (preto), a pré-visualização pinta **tudo de preto**; a pausa de camada aparece só como marcador laranja, sem trocar a cor na tela. Ou seja, o fatiador **não mostra o resultado em preto e branco**; as cores só aparecem no render do OpenSCAD usado na prancha (cores de apresentação) e na peça impressa.
- **Se o usuário quiser ver as duas cores no Bambu:** acrescentar um segundo filamento (branco) e uma troca de cor na camada 13. Cuidado: com dois filamentos o fatiador pode planejar torre de limpeza e desperdício, e os números de tempo e peso mudam; não foi feito.
- **Lição proposta (a validar):** com filamento único, a pré-visualização do Bambu não serve para conferir arte em duas cores; use o render colorido do OpenSCAD e diga explicitamente qual camada está na tela.

## Versão 2: robô maior com linhas pretas vazadas (26/09/2026)
Pedido do usuário: "Robô maior com linhas pretas vazadas". Modelo novo, mantendo o anterior: `modelos/chaveiro_robozinho_placa_v2.scad` (parâmetros `params/chaveiro_robozinho_placa_v2.*`, arte `assets/svg/chaveiro_robozinho_pl2_*.svg`, gerada por `scripts/silhueta_svg.py --placa 44 50 35 22 42 --linhas`).
- **Robô:** 35 mm de largura (antes 32), cerca de 30 mm de altura; folga de cerca de 1,3 mm até o filete.
- **Linhas vazadas** (largura de 0,8 mm, provisória; mostram o preto): gravata-borboleta, anel do fone direito, painel do peito (aberto em cima), punhos e anel de cada roda. A viseira continua vazada, com olhos e sorriso brancos.
- **Como as linhas foram feitas:** marcadas à mão sobre a imagem. **Duas tentativas de extração automática dos contornos escuros da ilustração foram descartadas** (a primeira deixou manchas grossas e estilhaçou o branco em 21 peças; a segunda, por esqueleto, deixou ruído no peito e restos do texto CHATBOT). O aro da viseira foi testado e retirado: encostava na viseira e deixava uma tira branca fina e quebrada.
- **Ciclo** (`python scripts/ciclo.py chaveiro_robozinho_placa_v2`): aprovado, 44 x 50 x 3,6 mm, uma peça, sem suporte. M2.
- **Bambu Studio** (perfil "Bambu Lab A1"; estimativa): 4,84 g, 10 min 34 s de impressão, 17 min 18 s no total, com a pausa na camada 13. Nada enviado à impressora.
- **Limites:** dedos, antenas com bolinha e a textura da barba continuam ausentes; linhas de 0,8 mm e as tiras brancas entre elas são o ponto mais frágil de impressão (não testado); fidelidade não validada; origem da imagem a confirmar.
- **Prancha:** `stl/pranchas/chaveiro_escudo_v1_v2_x_referencias.html` e `.png` (fora do Git).
- **Lições do dia (a validar pelo usuário):** (1) contorno de ilustração fotográfica não vira arte de linha imprimível por extração automática; para poucos traços legíveis, marcar à mão; (2) uma notificação do Chrome pode tirar o foco do aplicativo e bloquear as teclas; foi preciso fechá-la.
