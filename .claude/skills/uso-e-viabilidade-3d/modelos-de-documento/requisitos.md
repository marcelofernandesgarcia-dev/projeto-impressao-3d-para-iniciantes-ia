# Requisitos verificáveis

Arquivo: `params/<modelo>.requisitos.json`, validado por `scripts/requisitos.py` (`python -c "import sys; sys.path.insert(0,'scripts'); import requisitos, json; requisitos.validar_requisitos(json.load(open('params/<modelo>.requisitos.json', encoding='utf-8')))"`).

## Regras de escrita (INCOSE, adaptadas)
- Um requisito, uma ideia (singular). Texto com **"deve"**.
- Diga *o que*, não *como* (independente da solução).
- **Critério com número** quando o texto usar termo vago (fácil, seguro, firme, leve...). O validador barra.
- **Método** definido ao escrever: `inspecao`, `analise` (automática, `verificacao` obrigatória), `demonstracao` ou `teste`.
- **Natureza e fonte** do critério: `medido`, `informado`, `decisao_do_usuario`, `hipotese` ou `norma`.
- Requisito de `norma` só com a norma identificada por você e lida; caso contrário: `Informação normativa não localizada na base de conhecimento atualizada.`

## Modelo
```json
{
  "modelo": "nome_do_modelo",
  "requisitos": [
    {
      "id": "R1",
      "texto": "O objeto deve ficar preso em todas as direções, exceto a de inserção.",
      "tipo": "espacial",
      "metodo": "analise",
      "criterio": "bloqueado em 5 das 6 translações; +Y livre só como caminho de inserção",
      "natureza_criterio": "decisao_do_usuario",
      "fonte": "decisão de projeto de <data>",
      "verificacao": {"tipo": "retencao", "peca": "berco", "componente": "maquete_celular",
                      "limite_mm": 30, "passo_mm": 1, "modos_livres_permitidos": ["+Y"]}
    },
    {
      "id": "R2",
      "texto": "A peça deve suportar 60 graus C por 1 hora sem deformar.",
      "tipo": "ambiente",
      "metodo": "teste",
      "criterio": "após 1 h a 60 graus C, variação de medida menor que 0,3 mm",
      "natureza_criterio": "hipotese",
      "fonte": "faixa de amolecimento do PLA citada em fontes de terceiros",
      "estado_manual": "pendente"
    }
  ]
}
```

## Tipos de verificação automática (`metodo: analise`)
| tipo | Campos | O que confere |
|---|---|---|
| `retencao` | peca, componente, limite_mm, passo_mm, modos_livres_permitidos | o componente não sai por nenhuma translação nem basculamento, exceto os modos permitidos |
| `folga_minima` | peca, componente, direcao, minimo_mm | distância livre na direção antes de tocar a peça |
| `interferencia` | a, b, maximo_mm3 | volume de interseção entre duas partes |
| `zona_livre` | peca, referencia, zonas | a peça não invade as zonas (tela, câmera, porta...) |
| `empilhamento` | cadeia, folga_minima_mm | folga de pior caso de uma cota crítica |

Requisitos com `teste`, `demonstracao` ou `inspecao` ficam `pendente` até você registrar `estado_manual` e `evidencia`.
