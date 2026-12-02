# X360-0029 — Rt direct depth resolve

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0029-rt-direct-depth-resolve.patch](./X360-0029-rt-direct-depth-resolve.patch)

## O que corrige

**CVars definidas:** `dbz3_rt_direct`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (dbz3_rt_direct): render targets com a mesma base que o ultimo
- PrepareHostRenderTargetsResolveClear tambem deve limpar (true = profundidade).
- DBZ3-Android (dbz3_rt_direct): render targets com a mesma base que o ultimo
- PrepareHostRenderTargetsResolveClear tambem deve limpar (true = profundidade).
- Idem para resolves de profundidade (src_select = depth): preenche as texturas

**Arquivos alterados (6):** `include/rex/graphics/pipeline/render_target/cache.h`, `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650), Anbernic RG Cube (Mali-G57); GPUs: Adreno 650, ARM Mali; Drivers: Driver Vulkan do sistema *(evidência: DarkSoulsAndroid/README.md#L297, Dragon-Burst/docs/COMPATIBILIDADE.md#L64, Dragon-Burst/docs/ESTADO.md#L226)*

## Jogos

Dark Souls (DS1), Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DarkSoulsAndroid/README.md#L297, Dragon-Burst/docs/COMPATIBILIDADE.md#L64, Dragon-Burst/docs/ESTADO.md#L226)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0028-rt-direct-depth-resolve.patch` (nº original `0028`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0028-rt-direct-depth-resolve.patch` (nº original `0028`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0028-rt-direct-depth-resolve.patch` (nº original `0028`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0028-rt-direct-depth-resolve.patch` (nº original `0028`, commit `83e3b45`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0028-rt-direct-depth-resolve.patch (22616 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0009, X360-0011, X360-0018 (+3)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:808; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0025` (`rb2-fixes-turnip-switches`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0029-rt-direct-depth-resolve/X360-0029-rt-direct-depth-resolve.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0029-rt-direct-depth-resolve/X360-0029-rt-direct-depth-resolve.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0028`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_direct`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
