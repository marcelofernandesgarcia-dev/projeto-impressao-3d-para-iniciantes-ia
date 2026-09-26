---
name: acompanhamento-visual
description: Roteiro fixo para o usuário acompanhar na tela cada etapa de modelagem 3D do projeto impressao-3d (OpenSCAD, Bambu Studio, Inkscape, Obsidian). Use em qualquer etapa que crie ou altere um modelo, gere STL/PNG ou fatie uma peça.
---

# Acompanhamento visual

O usuário quer ver cada ação na tela, com os programas abertos e operados por você. Esta skill só descreve o ritual. Não instala nada.

## Regra de apresentação (definida pelo usuário; a de 25/09/2026 substitui a de 24/09/2026)
**Use sempre os sistemas.** A cada criação ou alteração de um modelo, abra ou atualize o modelo no OpenSCAD e importe o resultado no Bambu Studio, para o usuário acompanhar. **Não pergunte antes**: o pedido de 25/09/2026 ("Utilize sempre os sistemas, quero acompanhar a criação e alterações") vale como "sim" permanente. Depois do ciclo, resuma o resultado da análise (o que passou, o que reprovou, o que está pendente e a maturidade). A validação da peça continua sendo do usuário e só ela sobe a maturidade além do que a análise provou. Registre na nota do modelo no cofre o que foi apresentado.

## Ao abrir o projeto (usuário, 26/09/2026)
Toda vez que o projeto for aberto, os dois programas sobem **juntos** e ficam **disponíveis para os testes**, sem perguntar e sem esperar um modelo:
1. `Get-Process bambu-studio,openscad -ErrorAction SilentlyContinue`: se já houver instância, reaproveitar (foco por `AppActivate(<PID>)`); nunca abrir segunda.
2. Só o que faltar: `Start-Process` do OpenSCAD (`C:\Program Files\OpenSCAD (Nightly)\openscad.exe`, sem arquivo ou com o modelo em uso) e do Bambu Studio (`C:\Program Files\Bambu Studio\bambu-studio.exe`), uma vez cada.
3. Conferir por título de janela ou captura: OpenSCAD no notebook, Bambu Studio numa única janela no AOC da direita, janela do Claude intacta.
4. Informar em uma frase o que abriu ou reaproveitou. Não fechar os programas ao fim da etapa; ficam abertos para os testes.

## Ritual (repetir em toda etapa)
0. Aplicar a regra de apresentação acima (sempre usar os sistemas, sem perguntar).
1. **Anunciar** em uma frase o que será feito e em qual programa.
2. **Pedir acesso** ao programa (`request_access` do conector computer-use) se ainda não houver aprovação na sessão. Programas: OpenSCAD, Bambu Studio, Inkscape, Blender, Obsidian.
3. **Abrir** o programa já com o arquivo da etapa, sem interação manual:
   - OpenSCAD (padrão): `Start-Process "C:\Program Files\OpenSCAD (Nightly)\openscad.exe" -ArgumentList '"C:\Users\marce\Projetos\impressao-3d\modelos\<arquivo>.scad"'`. Na interface, confirmar que *Design > Recarregar e pré-visualizar automaticamente* está ligado; assim cada edição do `.scad` aparece sozinha.
   - Bambu Studio: `Start-Process "C:\Program Files\Bambu Studio\bambu-studio.exe" -ArgumentList '"<caminho do stl>"'`.
   - Inkscape: `Start-Process "C:\Program Files\Inkscape\bin\inkscape.exe" -ArgumentList '"<arquivo>"'`.
3b. **OpenSCAD: abrir não basta.** Depois de abrir o arquivo, pressione F5 (pré-visualizar) e confirme por captura que o modelo aparece na janela, sem outra janela por cima (lista de janelas sem ler títulos: `EnumWindows` + `GetWindowRect`; `GetWindowText` trava em janela sem resposta). Sem isso, o usuário não vê nada (ocorrido em 26/09/2026).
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
