# Changelog

## Unreleased

- Docs: the **GPU test** as the model diagnostic for every port (`docs/en/GPU_TEST.md`,
  `docs/pt-BR/TESTE_DE_GPU.md`): player-run from the launcher, one test per process with the crash step on
  disk, the game's own shaders compiled in the game process, automatic pixel checks, 60 s perf scene,
  `summary.json` schema 1, zip layout and privacy rules, analyzer, what each port changes, validation and
  the Zandatsu 1.2.1 reference results.
- XenDroid Plus merge: plan and ledger (`docs/en/SDK_MERGE.md`, `docs/pt-BR/FUSAO_SDK.md`) and the shared
  SDK patch series in `sdk-patches/xendroid-plus/` (0120 first).
- Docs: **port roadmap** (`docs/en/ROADMAP.md`, `docs/pt-BR/ROTEIRO.md`), the new entry point: the
  phases of a port in order (inputs, recompilation, base port, diagnostics, correct image on every
  driver, measuring, optimizing, native renderer, release) with what to read, what to do and the exit
  criterion of each, cross-port rules, and a findings ledger (established / refuted / invalid runs).
- Docs: lessons from the XenDroid and XenDroid Plus emulators (`docs/en/EMULATOR_LESSONS.md`,
  `docs/pt-BR/LICOES_EMULADORES.md`): Turnip/Adreno driver settings and backend fixes, emulation bugs
  that look like driver bugs, GPU optimizations ranked for Adreno 650 / Mali-G57 with their measured
  gains, test tooling (runtime A/B through setprop, log-driven navigation, validity guards, offline
  ir3 shader stats, frame dump), references, and the status in each port.
- Docs: the unattended autotest loop as an optional method (`docs/en/AUTOTEST.md`,
  `docs/pt-BR/AUTOTESTE.md`): pieces, setup, plan syntax (per-device variants, env, driver swap),
  published results, pitfalls, next improvements.
- TURNIP.md section 10: driver fixes from XenDroid.

- Docs: decompiling and recompiling an Xbox 360 game for Android (`docs/en/RECOMPILATION.md`,
  `docs/pt-BR/RECOMPILACAO.md`), from Project SwordMan (MGR): pinned inputs, SDK patch series,
  manifest/overrides, codegen with the data function-pointer scan, the missing-function loop, NDK
  build (symbol visibility, stale `.so`), APK and game files, `build.sh`, crash triage.
- Policy: on Adreno the optimizations target Turnip (`TURNIP.md` section 0, porting guide rule 7). The
  Qualcomm driver stays as an option; no silent driver switch; after 3 boots in a row without frames
  on Turnip the launcher suggests the system driver and asks for the log; the driver in use is logged.
- Docs: Dragon Burst summary for Dragon Fury (`docs/en/BURST_LIMIT_SUMMARY.md`,
  `docs/pt-BR/RESUMO_BURST_LIMIT.md`): generic optimizations first, self-test, logs, shadow,
  resolution below 1x (0089/0091), 120 FPS, Turnip, lessons.
- Documentation reorganized in English (`docs/en/`) and Brazilian Portuguese (`docs/pt-BR/`):
  porting guide (moved here from Dragon Burst / DBZ3-Android), native renderer method, diagnostics,
  tool usage and pattern catalog. `README.md` is now in English, with `README.pt-BR.md`.
- Removed `docs/GUIA_OPTXBOX.md`, `docs/WORKFLOW.md`, `docs/PATTERNS.md` and `docs/RENDER_NATIVO.md`
  (merged into the new documents).

## 0.2.0 — 2026-10-14

- `report`: resumo curto de um ou mais zips do "Exportar logs" (um por aparelho), feito para colar
  numa conversa em vez de anexar os zips: aparelho, GPU/driver, cvars, desempenho separado em
  lutas e menus, categorias de GPU, causas dos fins de passe, erros/avisos únicos agrupados,
  linhas raras do runtime, erros E/F do logcat e os padrões da captura `.dfc` mais recente.
- `report --adb`: puxa por adb o zip mais recente de cada aparelho ligado (para
  `optxbox-logs/<serial>/`) e compara cada um com a rodada anterior guardada na mesma pasta.
- `report --previous <zip>`: compara com um zip anterior escolhido à mão.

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
