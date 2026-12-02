# X360-0075 — Rit non storage textures

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0075-rit-non-storage-textures.patch](./X360-0075-rit-non-storage-textures.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Vista so de alvo de cor (bgra: B8G8R8A8, senao R8G8B8A8), criada a primeira vez.
- Dragon Burst (passo 4, 0074): as texturas do pos do BL nao sao de STORAGE (a 8888 tem a
- vista com sinal R8G8B8A8_SNORM, formats[1]) e recebem o resolve pelo caminho do buffer; no
- Mali "nao renderizavel" 15402 vezes (16/10 20:30). Tambem podem ser alvo de cor: a imagem
- ja e MUTABLE_FORMAT, falta COLOR_ATTACHMENT e a vista B8G8R8A8 na lista de formatos. So se

**Arquivos alterados (3):** `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: Dragon-Burst/docs/ESTADO.md#L250)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L250)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0074-rit-non-storage-textures.patch` (nº original `0074`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0074-rit-non-storage-textures.patch` (nº original `0074`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0074-rit-non-storage-textures.patch` (nº original `0074`, commit `15dea6d`, 2026-10-16)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0029, X360-0039, X360-0050, X360-0072 (+21)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/texture_cache.h:267; erro: include/rex/graphics/vulkan/texture_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0050` (`vulkan-texture-replacement`), `X360-0072` (`render-into-texture`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`) (+16 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0075-rit-non-storage-textures/X360-0075-rit-non-storage-textures.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0075-rit-non-storage-textures/X360-0075-rit-non-storage-textures.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0074`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
