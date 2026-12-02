# X360-0060 — Bl clear to 1x

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0060-bl-clear-to-1x.patch](./X360-0060-bl-clear-to-1x.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst: o Burst Limit usa outra versao do XDK, com os mesmos Clear() (retangulo
- em pixeis, 4x MSAA de pitch 640, VTE_CNTL = 0x300) mas outros shaders embutidos:
- VS 0A6D1DD7767FDF27 + PS 2E372EA28CC404B7 (captura de 2026-10-14: 4 por frame em luta).

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L199)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0059-bl-clear-to-1x.patch` (nº original `0059`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0059-bl-clear-to-1x.patch` (nº original `0059`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0059-bl-clear-to-1x.patch` (nº original `0059`, commit `64e3870`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+19)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:4438; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+14 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0060-bl-clear-to-1x/X360-0060-bl-clear-to-1x.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0060-bl-clear-to-1x/X360-0060-bl-clear-to-1x.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0059`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
