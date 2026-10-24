# SDK único dos ports / Single SDK for the ports

**Português (Brasil)** · [English](#english)

Um só ReXGlue SDK para todos os ports: a base fixada em `versions.env` mais a série completa de patches em
`patches/` (0000–0178 em 24/10/2026, testada a aplicar limpa sobre a base). Uma correção feita para um jogo
entra aqui com o número seguinte e vale para todos.

| Faixa | Origem |
|---|---|
| 0000–0098 | Dragon Fury (Budokai 3) e Dragon Burst (Burst Limit): Android, Turnip, render nativo passo a passo |
| 0100–0119, 0164–0172 | Project SwordMan (MGR): resolves, texturas, menus, desenho direto na textura |
| 0120–0163 | Fusão do XenDroid Plus ([FUSAO_SDK.md](../docs/pt-BR/FUSAO_SDK.md)) |
| 0173–0174 | ARMSX2: regras por driver (Mali), trava da cache de pipelines |
| 0175–0178 | mgr-nx-deko: overlay do Renut, read hook do controle, espera das seções críticas, opções do codegen |

- **Usar num port:** `bash <optxbox>/sdk/setup.sh external/rexglue-sdk` (clona a base, submódulos, aplica a série;
  idempotente). O `tools/setup-sdk.sh` de cada port passa a chamar só isto.
- **O que é de um jogo só fica no port** (`patches/game/` ou código da app): endereços, hooks, listas de shaders.
  Os patches daqui ficam desligados por padrão ou atrás de cvars; a launcher de cada jogo escolhe.
- **Regra:** nunca alterar um patch publicado; uma correção é sempre um patch novo, aqui.
- **Jogos novos** (de qualquer XDK): a recompilação e a GPU emulada são genéricas. O que muda por jogo é o código
  do jogo (funções em falta, overrides) e, no caminho Renut, o mapa de hooks do Direct3D
  (`optxbox hookmap`/`d3dmap`, ver [maps/](../maps/README.md)).

## English

One ReXGlue SDK for every port: the base pinned in `versions.env` plus the whole patch series in `patches/`
(0000–0178 on 2026-10-24, tested to apply cleanly on the base). A fix made for one game goes here with the next
number and serves all of them.

- **Use in a port:** `bash <optxbox>/sdk/setup.sh external/rexglue-sdk` (clones the base, submodules, applies the
  series; idempotent). Each port's `tools/setup-sdk.sh` just calls this.
- **Game-specific things stay in the port** (`patches/game/` or app code): addresses, hooks, shader lists. The
  patches here are off by default or behind cvars; each game's launcher picks.
- **Rule:** never edit a published patch; a fix is always a new patch, here.
- **New games** (any XDK): recompilation and the emulated GPU are generic. What changes per game is the game code
  (missing functions, overrides) and, on the Renut path, the Direct3D hook map (`optxbox hookmap`/`d3dmap`, see
  [maps/](../maps/README.md)).
