# Portões G0 a G8

Cada portão tem **entrada**, **saída** e **critério de passagem**. Não passe ao seguinte sem cumprir. O rigor varia com a criticidade (tabela no fim).

## G0 Contexto de uso
- **Entrada:** a ideia do usuário e a referência (skill ideia-para-peca-3d).
- **Saída:** ficha de uso preenchida (`modelos-de-documento/ficha-de-uso.md`).
- **Passa quando:** cada campo está respondido pelo usuário ou marcado `a confirmar` com o que falta. Nenhum campo é preenchido por suposição em silêncio.

## G1 Criticidade
- **Saída:** `params/<modelo>.meta.json` com `criticidade` (C0 a C3) e `maturidade` atual.
- **Passa quando:** a criticidade foi justificada em uma frase (o que acontece se a peça falhar, e com quem).

## G2 Requisitos
- **Saída:** `params/<modelo>.requisitos.json`, validado por `scripts/requisitos.py`.
- **Passa quando:** todo requisito tem ID, texto com "deve", critério (com número se o texto usar termo vago), método (inspeção, análise, demonstração ou teste), natureza e fonte do critério. Requisitos de função (reter, apoiar, vedar, girar) existem. Requisitos de acesso (o que precisa ficar livre) existem.

## G3 Viabilidade
- **Saída:** `modelos-de-documento/viabilidade.md` preenchido.
- **Passa quando:** cabe em 180 mm (ou divide), o material resiste ao ambiente de uso, a máquina imprime esse material, o tempo e o filamento estimados estão registrados como estimativa. Conflito material x máquina está declarado com a decisão do usuário.

## G4 Conceito
- **Saída:** 2 a 3 alternativas e a matriz de Pugh (`pugh.md`) com critérios vindos dos requisitos.
- **Passa quando:** o usuário escolheu, ou a decisão foi registrada com o motivo.

## G5 Risco (C2 e C3)
- **Saída:** FMEA leve (`fmea-leve.md`).
- **Passa quando:** todo modo de falha com severidade 9 ou 10 tem ação, independentemente do valor de S x O x D.

## G6 Cena e verificação espacial
- **Saída:** modelo com partes de maquete (`maquete_<componente>`), `.esperado.json` com as maquetes como partes não imprimíveis, requisitos automáticos executados pelo ciclo.
- **Passa quando:** o ciclo não reprova nenhum requisito automático e os pendentes (teste, demonstração) estão listados. Maturidade sobe a M3.

## G6b Apresentação para validação (regra do usuário, 24/09/2026)
- **Entrada:** análise concluída (ciclo, requisitos automáticos, pendências listadas, maturidade).
- **Saída:** a pergunta ao usuário: "Deseja que eu apresente a peça no OpenSCAD e no Bambu Studio para você validar?", com o resumo do resultado. A resposta (sim, não, ajustar antes) vai para a nota do modelo no cofre.
- **Passa quando:** há resposta do usuário. **Sem "sim" explícito, nada é aberto, importado ou fatiado nos programas.** Um pedido explícito de abrir nos programas, feito na própria mensagem do usuário, conta como "sim".
- A apresentação não substitui a validação: quem valida é o usuário, olhando a peça. Só depois da resposta dele o nível de maturidade pode avançar além do que a análise provou.

## G7 Provas baratas
- **Saída:** gabarito 1:1 em papel conferido com o componente real; fatia de teste do encaixe impressa; cupom de folga medido.
- **Passa quando:** as medições entram no catálogo de componentes ou nos parâmetros, com data e método.

## G8 Protótipo e uso
- **Saída:** peça impressa, teste de uso (eficácia, eficiência, satisfação) registrado, requisitos manuais com `estado_manual` e `evidencia`.
- **Passa quando:** requisitos de teste e demonstração estão `verificado`. Maturidade M4; M5 só após uso real no contexto, sem falha nos modos de risco.

## Rigor por criticidade
| Criticidade | Portões obrigatórios |
|---|---|
| C0 decorativa | G0 curto, G1, ciclo de fabricação; G4 se houver alternativas |
| C1 uso leve | G0 a G4, G6 simples (interferência e folga com o componente) |
| C2 função com carga ou uso repetido | G0 a G7 completos, G8 com teste |
| C3 segurança, saúde, alimento, crianças, veículo em movimento | todos, mais revisão humana externa e base normativa antes de imprimir para uso |
