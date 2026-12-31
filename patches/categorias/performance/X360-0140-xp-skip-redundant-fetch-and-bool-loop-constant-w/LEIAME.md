# X360-0140 — Xp skip redundant fetch and bool loop constant writes

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0140-xp-skip-redundant-fetch-and-bool-loop-constant-w.patch](./X360-0140-xp-skip-redundant-fetch-and-bool-loop-constant-w.patch)

## O que corrige

**CVars definidas:** `vulkan_skip_redundant_fetch_constant_writes`

**Notas técnicas presentes no código do patch:**
- vulkan_skip_redundant_fetch_constant_writes: the state derived from the
- fetch and bool/loop constants (texture bindings, vertex buffer residency,
- the constant buffer contents) is a pure function of the register values,
- and games commonly re-emit identical constants every draw, so a write that
- doesn't change the value doesn't dirty anything. The previous value must

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0140-xp-skip-redundant-fetch-and-bool-loop-constant-writes.patch` (nº original `0140`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0140-xp-skip-redundant-fetch-and-bool-loop-constant-writes.patch` (nº original `0140`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0140-xp-skip-redundant-fetch-and-bool-loop-constant-writes.patch` (nº original `0140`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+55)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:281; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+50 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0140-xp-skip-redundant-fetch-and-bool-loop-constant-w/X360-0140-xp-skip-redundant-fetch-and-bool-loop-constant-w.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0140-xp-skip-redundant-fetch-and-bool-loop-constant-w/X360-0140-xp-skip-redundant-fetch-and-bool-loop-constant-w.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0140`).

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_skip_redundant_fetch_constant_writes`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
