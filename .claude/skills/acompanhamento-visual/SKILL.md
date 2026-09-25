---
name: acompanhamento-visual
description: Roteiro fixo para o usuário acompanhar na tela cada etapa de modelagem 3D do projeto impressao-3d (OpenSCAD, Bambu Studio, Inkscape, Obsidian). Use em qualquer etapa que crie ou altere um modelo, gere STL/PNG ou fatie uma peça.
---

# Acompanhamento visual

O usuário quer ver cada ação na tela, com os programas abertos e operados por você. Esta skill só descreve o ritual. Não instala nada.

## Regra de validação (definida pelo usuário em 24/09/2026; vale para todo produto)
**Depois da análise do produto** (ciclo, requisitos e verificação espacial), **pergunte ao usuário se a peça deve ser apresentada nos sistemas (OpenSCAD e Bambu Studio) para ele validar. Só abra, importe ou fatie depois de um "sim" explícito.** Na pergunta, resuma em poucas linhas o resultado da análise (o que passou, o que reprovou, o que está pendente e o nível de maturidade). Sem resposta, não apresente. Se o usuário pedir explicitamente para abrir nos programas na mesma mensagem, esse pedido já é o "sim". Registre a resposta (sim, não, ajustar antes) na nota do modelo no cofre. Não vale como validação da peça: a validação é do usuário, com a peça apresentada, e só ela pode subir a maturidade além do que a análise provou.

## Ritual (repetir em toda etapa)
0. **Só siga para os passos abaixo se a regra de validação acima foi cumprida** (pergunta feita e "sim" recebido, ou pedido explícito).
1. **Anunciar** em uma frase o que será feito e em qual programa.
2. **Pedir acesso** ao programa (`request_access` do conector computer-use) se ainda não houver aprovação na sessão. Programas: OpenSCAD, Bambu Studio, Inkscape, Blender, Obsidian.
3. **Abrir** o programa já com o arquivo da etapa, sem interação manual:
   - OpenSCAD (padrão): `Start-Process "C:\Program Files\OpenSCAD (Nightly)\openscad.exe" -ArgumentList '"C:\Users\marce\Projetos\impressao-3d\modelos\<arquivo>.scad"'`. Na interface, confirmar que *Design > Recarregar e pré-visualizar automaticamente* está ligado; assim cada edição do `.scad` aparece sozinha.
   - Bambu Studio: `Start-Process "C:\Program Files\Bambu Studio\bambu-studio.exe" -ArgumentList '"<caminho do stl>"'`.
   - Inkscape: `Start-Process "C:\Program Files\Inkscape\bin\inkscape.exe" -ArgumentList '"<arquivo>"'`.
4. **Agir** (editar o `.scad`, exportar, fatiar) e **narrar** o que aparece na tela.
5. **Capturar** o resultado na tela ao final e resumir medidas e verificações.
6. **Registrar** a etapa no Obsidian (`Cerebro Pessoal`, `Impressão 3D/`).

## Layout das telas (definido pelo usuário em 24/09/2026; manter, o usuário acompanha sem tocar no PC)
| Monitor (nome no conector) | Conteúdo |
|---|---|
| Notebook (`LEN153WUXGA`, 1536x960) | OpenSCAD e Inkscape. **Nunca deixar outra janela sobreposta.** |
| AOC da direita (`FHD LCD`, 1280x720) | **Uma única** janela do Bambu Studio, maximizada |
| AOC do meio (`24B1W1G5`, 1920x1080) | Janela do Claude do usuário: **não mover, redimensionar nem cobrir** |

Regras:
- **Nunca usar `open_application` para o Bambu Studio**: cada chamada abre uma nova instância (a causa das janelas duplicadas). Abrir o programa no máximo uma vez (`Start-Process`) e, depois, importar arquivos com Ctrl+I na janela existente.
- Antes de abrir qualquer programa, listar as instâncias (`Get-Process bambu-studio,openscad`) e reaproveitar a existente. Conferir posição e monitor por `EnumWindows`/`GetWindowRect`.
- Para dar foco a uma janela sem abrir outra: `(New-Object -ComObject WScript.Shell).AppActivate(<PID>)`.
- O conector só captura um monitor por vez (`switch_display`); confirmar em qual monitor a janela está antes de clicar.
- Fechar janela extra: `CloseMainWindow()` e responder ao aviso de salvar; nunca encerrar à força.

## Limites
- Terminais e editores de código só aceitam clique pelo conector; para comandos use as ferramentas de shell, não digitação na tela.
- Nunca sair, trocar credenciais ou agir na conta do Bambu Studio.
- Não abrir nem capturar programas que o usuário não aprovou.
- Se o usuário mexer no mouse durante a operação, pausar e retomar quando ele liberar.
- Toda instalação de MCP ou skill adicional exige plano prévio aprovado (ver `CLAUDE.md`).
