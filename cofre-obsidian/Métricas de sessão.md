---
tipo: registro
status: ativo
data: 2026-09-25
resumo: Medições de sessão do projeto 3D (tokens, maior contexto, compactações, carga fixa de arranque) para comparar antes e depois do plano do cofre; sem promessa de economia.
fonte: scripts/medir_sessao.py, lendo só o registro da sessão informada
---
# Métricas de sessão

Uma linha por medição. Compare com a linha de base marcada. Números do registro local da sessão; a carga fixa é o tamanho dos arquivos lidos a cada início (CLAUDE.md do usuário, CLAUDE.md do projeto e índice da memória).

| Data | Sessão | Respostas | Tokens gerados | Cache lido | Maior contexto | Compactações | Duração (h) | Registro (MB) | Carga fixa (B) | Observação |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-25 09:45 | cc5d1df4 | 2.986 | 4.368.306 | 1.278.621.132 | 965.511 | 4 | 23.0 | 62.9 | 37.007 | LINHA DE BASE, medida antes do plano do cofre (carga fixa: CLAUDE.md do projeto 15.798 B) |
| 2026-09-25 07:12 | cc5d1df4 | 3.113 | 4.860.517 | 1.372.479.087 | 965.511 | 4 | 23.5 | 66.1 | 30.465 | depois de V0 a V7 (CLAUDE.md do projeto 17.302 B para 9.256 B); sessão longa, contexto do pico não caiu |
| 2026-09-25 08:52 | cc5d1df4 | 3.244 | 5.082.380 | 1.484.628.041 | 965.511 | 4 | 25.1 | 68.1 | 30.909 | encerramento da sessão; contexto do pico não caiu (sessão longa) |
| 2026-09-26 02:42 | cc5d1df4 | 3.996 | 5.985.700 | 1.851.715.266 | 965.539 | 6 | 43.0 | 103.0 | 33.088 | Sessao longa de 24 a 26/09/2026 (varias compactacoes): letreiro FAMILIA v2, alternativas, Guia Mestre e notebook Fronteiras, ebook |
