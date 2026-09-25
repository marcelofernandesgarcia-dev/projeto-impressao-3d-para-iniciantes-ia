---
tags: [impressao-3d, plano]
criado: 2026-09-24
tipo: plano
status: ativo
data: 2026-09-24
resumo: Plano de ação do projeto Impressão 3D com IA (fases e escopo); regra: só designs genéricos criados por nós.
---
# Plano de Ação - Impressão 3D
Voltar ao [[Impressão 3D com IA - MOC]].

## Bloco 1: aprendizado, automação e testes (foco atual)
Só designs genéricos criados por nós.
0. **Estudo:** OpenSCAD, Inkscape, Blender, regras FDM do A1 mini, formato `.3mf`, com fonte oficial.
1. **Base:** instalar OpenSCAD e Inkscape; criar `C:\Users\marce\Projetos\impressao-3d` (fora do OneDrive) com `git init`; `CLAUDE.md` do projeto.
2. **Primeiros modelos:** placa de teste, caixa com tampa, suporte, encaixe, texto em relevo. Validar no Bambu Studio sem impressora.
3. **Automação do ciclo:** script com OpenSCAD por CLI, exporta STL e PNG, mede o bounding box, falha com mensagem clara se exceder o volume.
4. **Biblioteca própria:** módulos paramétricos com testes de geometria.
5. **Calculadora de precificação (peça física):** material, máquina, energia, trabalho, falhas, embalagem, taxa, margem. Módulo puro com testes, depois interface web de uso próprio. Todos os valores são parâmetros do usuário.
6. **Obsidian:** uma nota por fase e por modelo, com `[[wikilinks]]`.

## Bloco 2: subproduto (opcional, depois do Bloco 1)
7. **Avaliação da assinatura para iniciantes:** validação de demanda, jurídico e tributário, LGPD dos usuários, escopo do MVP.

## Bloco 3: tudo que envolve a filha (última etapa)
8. Protocolo de registro de autoria.
9. Primeiro modelo a partir de desenho dela.
10. Estudo de licença e autoria (ver [[Licenciamento e venda de modelos 3D]]).
11. Calculadora: linha de arquivo digital.
12. Dossiê de comercialização.

## Pontos de atenção
- Verificar normas do órgão sobre atividade privada antes de qualquer venda. Informação normativa não localizada na base de conhecimento atualizada.
- Não usar tempo, equipamento ou cofre institucional neste projeto.
- Desenhos de menor de idade ficam locais; nada vai a serviço externo sem decisão do responsável.