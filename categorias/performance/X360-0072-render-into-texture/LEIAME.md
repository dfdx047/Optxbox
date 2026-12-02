# X360-0072 — Render into texture

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0072-render-into-texture.patch](./X360-0072-render-into-texture.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_async_skip_incomplete_frames`: When async shader compilation is enabled, skip presenting frames that used placeholder pipelines to avoid visible flashing

**Notas técnicas presentes no código do patch:**
- Dragon Burst: render nativo, passo 4 (dbz3_render_into_texture) - um passe que acaba num
- resolve de cor para uma textura desenha direto nessa textura (sem o resolve).
- Devolve a vista da textura para o alvo de cor (e poe-na em COLOR_ATTACHMENT_OPTIMAL) ou
- VK_NULL_HANDLE. framebuffer identifica o passe.
- Um passe normal vai abrir neste framebuffer: se o render target ficou sem a imagem (ela

**Arquivos alterados (5):** `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: Dragon-Burst/docs/ESTADO.md#L218)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L218)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0071-render-into-texture.patch` (nº original `0071`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0071-render-into-texture.patch` (nº original `0071`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0071-render-into-texture.patch` (nº original `0071`, commit `25d4735`, 2026-10-16)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+41)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:169; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0050` (`vulkan-texture-replacement`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`) (+36 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0072-render-into-texture/X360-0072-render-into-texture.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0072-render-into-texture/X360-0072-render-into-texture.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0071`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_render_into_texture`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
