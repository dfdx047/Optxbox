# X360-0074 — Rit bgra rt direct switches

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0074-rit-bgra-rt-direct-switches.patch](./X360-0074-rit-bgra-rt-direct-switches.patch)

## O que corrige

**CVars definidas:** `dbz3_rt_direct_drop_transfers`, `dbz3_rt_direct_clear_siblings`

**Notas técnicas presentes no código do patch:**
- Dragon Burst (render nativo, passo 4): a cor 0 e uma vista B8G8R8A8 de uma textura
- (desenho direto com a troca R/B do resolve). So com dynamic rendering.
- Desiste sem banir a assinatura (o pipeline BGRA ainda nao estava pronto).
- O passe em curso desenha numa vista B8G8R8A8 (os draws precisam do pipeline com esse
- formato de cor 0).

**Arquivos alterados (7):** `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: Dragon-Burst/docs/ESTADO.md#L237, Dragon-Burst/docs/ESTADO.md#L241)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L237, Dragon-Burst/docs/ESTADO.md#L241)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0073-rit-bgra-rt-direct-switches.patch` (nº original `0073`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0073-rit-bgra-rt-direct-switches.patch` (nº original `0073`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0073-rit-bgra-rt-direct-switches.patch` (nº original `0073`, commit `205381b`, 2026-10-16)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+46)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:186; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0050` (`vulkan-texture-replacement`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0031` (`rt-direct-transfer-log`) (+41 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0074-rit-bgra-rt-direct-switches/X360-0074-rit-bgra-rt-direct-switches.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0074-rit-bgra-rt-direct-switches/X360-0074-rit-bgra-rt-direct-switches.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0073`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_direct_drop_transfers`, `dbz3_rt_direct_clear_siblings`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
