# Changelog

## 0.1.0 — 2026-10-14

Primeira versão, extraída do trabalho de otimização do DBZ3-Android.

- `timeline`: linha do tempo por frame de uma captura `.dfc` (passes por configuração de RT,
  resolves com destino/tamanho/origem e leitores, swap), `--draws` para cada draw, etiquetas dos
  padrões, tempo por draw do `.timing.txt` quando existe.
- `analyze`: padrões A (Clear do XDK 4x), B (profundidade restaurada como cor), C (cópia +
  restauro identidade, verificado pelos vértices), D (resolves sem leitor / só com restauros),
  aliasing de EDRAM, custo de resolves, passes de tela cheia pesados, efeitos conhecidos e
  cadeia de brilho; lista "o que tentar" com interruptores; Markdown ou JSON.
- Leitura dos `vfetch`/`tfetch` do ucode Xenos para saber que fetch constants cada shader usa e
  descodificar os vértices de draws pequenos a partir da memória capturada.
- `perf` / `compare`: linhas `perf`, `fins de passe`, `perfil por draw` e `rt_direct` do log;
  avg/p50/p95, filtro por draws/frame.
- `cvars`: bloco de `cvars.txt` sugerido, nomes vindos de um perfil (por omissão DBZ3).
- `shaders`: extrai o ucode e, se houver `xdisasm`, a desmontagem.
- `d3dmap`: cópia incluída do `tools/d3d_map.py` do DBZ3-Android.
- `profile`: imprime o perfil por omissão para adaptar a outro jogo.
