# X360-0048 — Effects toggles defaults

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0048-effects-toggles-defaults.patch](./X360-0048-effects-toggles-defaults.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_rt_elide_restores`: DBZ3-Android: com dbz3_rt_direct, ignora os restauros de ecra inteiro e os resolves que so serviam para eles
- `dbz3_skip_depth_restore`: DBZ3-Android: com render targets diretos, salta o restauro da profundidade desenhado como cor na base da profundidade (PS ADCA7FBBCBF53B57)
- `dbz3_clear_to_1x`: DBZ3-Android: Clear do D3D (retangulo 4x MSAA) desenhado direto na imagem 1x
- `dbz3_hoist_uploads`: DBZ3-Android (de RB2-Android): grava os uploads da memoria partilhada antes do passe atual quando ele nao leu essas paginas, em vez de terminar o passe (num tiler cada passe novo recarrega e reescreve o ecra)

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: efeitos de pos-processamento do jogo que podem ser desligados (opcoes do
- launcher, para aparelhos fracos). Com render targets diretos o render target do ecra ja
- tem a cena antes de cada efeito, por isso saltar o draw do efeito deixa a imagem sem ele:
- - profundidade de campo: PS 4DFCBC49057E5721 (desfoque dependente da profundidade, opaco);
- - FXAA: PS F5F4D761A981B87D (opaco);

**Arquivos alterados (3):** `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/shared_memory.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); Drivers: Mesa Turnip *(evidência: Dragon-Burst/docs/ESTADO.md#L376, DragonFury/docs/ESTADO.md#L582, DragonFury/docs/ESTADO.md#L615)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: Dragon-Burst/docs/ESTADO.md#L376, DragonFury/docs/ESTADO.md#L582, DragonFury/docs/ESTADO.md#L615)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0047-effects-toggles-defaults.patch` (nº original `0047`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0047-effects-toggles-defaults.patch` (nº original `0047`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0047-effects-toggles-defaults.patch` (nº original `0047`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0047-effects-toggles-defaults.patch` (nº original `0047`, commit `3251592`, 2026-10-14)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0047-effects-toggles-defaults.patch (5596 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0029, X360-0030, X360-0031, X360-0033, X360-0034 (+18)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/render_target/cache.cpp:54; erro: src/graphics/pipeline/render_target/cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0029` (`rt-direct-depth-resolve`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0031` (`rt-direct-transfer-log`), `X360-0033` (`rt-direct-elide-restores`), `X360-0034` (`hoist-uploads-restore-whitelist`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0047` (`restore-identity-check`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`) (+13 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0048-effects-toggles-defaults/X360-0048-effects-toggles-defaults.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0048-effects-toggles-defaults/X360-0048-effects-toggles-defaults.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0047`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_elide_restores`, `dbz3_fx_dof`, `dbz3_fx_fxaa`, `dbz3_fx_bloom`, `dbz3_skip_depth_restore`, `dbz3_clear_to_1x`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
