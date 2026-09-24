---
name: acompanhamento-visual
description: Roteiro fixo para o usuário acompanhar na tela cada etapa de modelagem 3D do projeto impressao-3d (OpenSCAD, Bambu Studio, Inkscape, Obsidian). Use em qualquer etapa que crie ou altere um modelo, gere STL/PNG ou fatie uma peça.
---

# Acompanhamento visual

O usuário quer ver cada ação na tela, com os programas abertos e operados por você. Esta skill só descreve o ritual. Não instala nada.

## Ritual (repetir em toda etapa)
1. **Anunciar** em uma frase o que será feito e em qual programa.
2. **Pedir acesso** ao programa (`request_access` do conector computer-use) se ainda não houver aprovação na sessão. Programas: OpenSCAD, Bambu Studio, Inkscape, Blender, Obsidian.
3. **Abrir** o programa já com o arquivo da etapa, sem interação manual:
   - OpenSCAD (padrão): `Start-Process "C:\Program Files\OpenSCAD (Nightly)\openscad.exe" -ArgumentList '"C:\Users\marce\Projetos\impressao-3d\modelos\<arquivo>.scad"'`. Na interface, confirmar que *Design > Recarregar e pré-visualizar automaticamente* está ligado; assim cada edição do `.scad` aparece sozinha.
   - Bambu Studio: `Start-Process "C:\Program Files\Bambu Studio\bambu-studio.exe" -ArgumentList '"<caminho do stl>"'`.
   - Inkscape: `Start-Process "C:\Program Files\Inkscape\bin\inkscape.exe" -ArgumentList '"<arquivo>"'`.
4. **Agir** (editar o `.scad`, exportar, fatiar) e **narrar** o que aparece na tela.
5. **Capturar** o resultado na tela ao final e resumir medidas e verificações.
6. **Registrar** a etapa no Obsidian (`Cerebro Pessoal`, `Impressão 3D/`).

## Limites
- Terminais e editores de código só aceitam clique pelo conector; para comandos use as ferramentas de shell, não digitação na tela.
- Nunca sair, trocar credenciais ou agir na conta do Bambu Studio.
- Não abrir nem capturar programas que o usuário não aprovou.
- Se o usuário mexer no mouse durante a operação, pausar e retomar quando ele liberar.
- Toda instalação de MCP ou skill adicional exige plano prévio aprovado (ver `CLAUDE.md`).
