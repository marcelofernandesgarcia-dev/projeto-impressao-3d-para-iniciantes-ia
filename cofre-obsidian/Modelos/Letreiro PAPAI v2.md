---
tags: [impressao-3d, modelo, letreiro]
data: 2026-09-24
tipo: modelo
status: ativo
resumo: Letreiro PAPAI v2, duas cores: a frase sobreposta à palavra PAPAI; evolução do Letreiro PAPAI, que foi mantido.
---
# Letreiro PAPAI v2 (duas cores, em pé)

Evolução de [[Letreiro PAPAI]] a partir do rascunho e da referência "ORE e confie": a frase "é fo#a!" (Segoe Script, cor 2) sobrepõe a palavra PAPAI (Impact, cor 1). A v1 foi mantida.

- **Duas peças que se encaixam** (sem AMS): palavra 20 mm com bolso na frente; frase 10 mm, 5 mm dentro do bolso e 5 mm para fora. Folga 0,15 mm por lado (provisória, ver [[Calibração de folga]]).
- **Em pé:** apoia na base da palavra; tombamento medido 20,4° (mínimo provisório 15°).
- **Verificado:** cada parte é 1 peça fechada, sem suporte, sem interferência entre frase e bolso. Medidas: palavra 114,9 x 48,3 x 20 mm; frase 103,4 x 37,8 x 10 mm; montado 124,9 x 48,3 x 25 mm.
- **Testes:** 234 passam. Commit 4b72d01 no repositório `impressao-3d`.
- **Correção de método:** `-p/-P` do OpenSCAD ignora variáveis não literais em silêncio; o ciclo passou a usar `-D` por chave.

## Pendências
- Licença das fontes Impact e Segoe Script (Microsoft) antes de vender.
- Estilo é de fonte, não do desenho à mão (vetorização = Bloco 3).
- Não impresso ainda; validar folga e tombamento na peça real.

Ver [[Impressão 3D com IA - MOC]], [[Placa dividida]], [[Registro - Fase 4b - Calibração e análise de STL]].

**Referência arquivada (25/09/2026):** [[Rascunho PAPAI (autor)]].
