# X360-0187 — Vulkan async pipelines no longer drained and awaited at every submission.

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0187-vulkan-async-pipelines-no-submission-wait.patch](./X360-0187-vulkan-async-pipelines-no-submission-wait.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan 0187: Vulkan async pipelines no longer drained and awaited at every submission.


> SwordMan 0187: Vulkan async pipelines no longer drained and awaited at every submission.
> 
> Issue #41 (Adreno 710, system driver, Xenia): 308 pipelines compiled on the "GPU Commands" thread in 15 min of play;
> the watchdog caught it inside libllvm-qgl.so while the game thread waited. Draws already bind the placeholder.
> swordman_vulkan_async_wait_submission = true restores the old wait.

**CVars / opções adicionadas pelo patch:**
- `dbz3_spec_texture_signs`: DBZ3-Android: sinais das texturas como specialization constants (o driver elimina os ramos por componente, a amostragem signed e o gamma por pixel)

**Arquivos alterados (1):** `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

GPUs: Adreno; Drivers: Driver Vulkan do sistema *(evidência: ProjectSwordMan/docs/TARDE_2026-11-03.md#L69)*

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/TARDE_2026-11-03.md#L69)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0187-vulkan-async-pipelines-no-submission-wait.patch` (nº original `0187`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0187-vulkan-async-pipelines-no-submission-wait.patch` (nº original `0187`, commit `2314305`, 2026-11-03)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0009, X360-0011, X360-0025, X360-0036, X360-0064 (+8)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/pipeline_cache.cpp:63; erro: src/graphics/vulkan/pipeline_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0064` (`ignore-fetch-lod-bias-diagnostic`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0077` (`keep-depth-to-color-per-driver-cache`), `X360-0090` (`vulkan-below-1x`), `X360-0102` (`mali-empty-fs-depth-only`), `X360-0120` (`xendroid-plus-turnip-fixes`) (+3 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0187-vulkan-async-pipelines-no-submission-wait/X360-0187-vulkan-async-pipelines-no-submission-wait.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0187-vulkan-async-pipelines-no-submission-wait/X360-0187-vulkan-async-pipelines-no-submission-wait.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0187`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_vulkan_async_wait_submission`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
