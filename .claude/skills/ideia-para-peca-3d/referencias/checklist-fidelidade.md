# Checklist de fidelidade

Preencher **com o usuário**, olhando a prancha comparativa. Pergunte, não decida por ele. Registre a resposta literal.

| Aspecto | Pergunta | Resposta do usuário |
|---|---|---|
| Composição | Os elementos estão onde você imaginou (posição, ordem)? | |
| Proporção | O tamanho relativo entre palavra, figura e nomes está certo? | |
| Estilo da letra | A letra tem o caráter que você queria (forma, traço, personalidade)? | |
| Volume | A espessura e a profundidade dão a impressão que você esperava? | |
| Acabamento | Cor, brilho, transparência: é isto ou faltou algo (base, argola, textura)? | |
| Leitura | Todo o texto se lê bem de longe e de perto? | |
| Uso | Fica onde deve (mesa, parede) e para em pé? | |
| Intenção | Isto ainda carrega o sentido da ideia original? | |

## Antes de responder: olhar de outro jeito (passo opcional, do notebook Fronteiras, pesquisa do usuário)
Três exercícios de percepção visual ajudam a ver a diferença real entre a peça e a referência:
- **De ponta-cabeça:** gere a prancha com `--invertida` (`python .claude/skills/ideia-para-peca-3d/scripts/prancha_comparativa.py ... --invertida`). Invertida, a imagem deixa de ser "um coração com nomes" e vira forma, proporção e ângulo.
- **Espaço negativo:** olhe só para os vazios (entre as letras, entre o coração e a palavra, o contorno do lado de fora). Se os vazios são diferentes, a composição é diferente.
- **Contorno cego:** siga com o olhar o contorno da referência sem olhar para o modelo, depois o contorno do modelo; anote onde a curva muda de direção.
Registre no campo de resposta o que apareceu que não se via antes.

Resultado: **aprovada / ajustar (o quê) / voltar ao entendimento**. Se o ajuste for de estilo e a fonte pronta não alcança, registre e proponha vetorização do traço (Bloco 3) ou outra técnica.
