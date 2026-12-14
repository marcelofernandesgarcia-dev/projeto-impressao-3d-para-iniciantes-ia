# Projeto `impressao-3d-ia`

Aplicativo de aprendizado, modelagem paramétrica e operação guiada para impressão 3D na **Bambu Lab A1 mini (`180×180×180 mm`)**, usando **OpenSCAD (`--backend=manifold`)**, **Python 3.12** e **Bambu Studio**.

> **Uso pessoal:** Este projeto e seus subprodutos têm cunho exclusivamente pessoal e não possuem vínculo institucional ou governamental. Regras detalhadas em `CLAUDE.md`.

## Mapa de Diretórios
- `modelos/` — Fontes `.scad` parametrizadas e comentadas.
- `lib/` — Biblioteca de módulos e padrões reutilizáveis em OpenSCAD.
- `params/` — Conjuntos de parâmetros (`.json`), medidas esperadas (`.esperado.json`), metadados (`.meta.json`) e requisitos (`.requisitos.json`).
- `scripts/` — Automação do ciclo (`ciclo.py`), pré-voo (`preflight.py`), tradução de erros (`tradutor_erros.py`), diagnóstico (`diagnostico.py`), servidor web (`app_web.py`), estudo 3MF (`estudar_3mf.py`), silhueta SVG (`silhueta_svg.py`) e cofre (`cofre.py`).
- `config/` — Limites físicos, regras e tabela de folgas (`projeto.json`).
- `web/` — Interface web local para iniciantes (`index.html`).
- `ebook/` — Banco SQLite e curadoria de lições/erros (`erros.json`, `medicoes.json`).
- `stl/` — Saídas geradas (`.stl`, `.png`, `manifesto.json`); não versionadas.
- `tests/` — Suíte de testes unitários em `unittest` (biblioteca padrão Python).

## Loop de Verificação Obrigatório
1. Após qualquer alteração em código Python, regras ou parâmetros, executar:
   ```powershell
   python -m unittest discover -s tests
   ```
   O código de saída deve ser `0` (sem passar por filtros que mascarem falhas).
2. Após criar ou alterar modelos `.scad` ou conjuntos em `params/`, executar:
   ```powershell
   python scripts/ciclo.py <modelo> --conjunto <conjunto>
   ```
   O código de saída esperado é `0` (`1` reprovado nas regras, `2` uso/configuração inválida, `3` falha do OpenSCAD).
