# X360-0039 — Resolve imagestore all cases

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0039-resolve-imagestore-all-cases.patch](./X360-0039-resolve-imagestore-all-cases.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: render target ja criado com esta chave (ou nullptr).
- DBZ3-Android: resolve escrito diretamente na imagem da textura (imageStore), sem
- buffer intermedio. So texturas 2D tiled sem mips em k_8_8_8_8 (RGBA8) ou k_24_8
- (R32F) sao criadas com VK_IMAGE_USAGE_STORAGE_BIT (dbz3_direct_resolve_texture != 0).
- Dbz3FindResolveTextures procura as texturas desse destino com a largura dada e

**Arquivos alterados (5):** `include/rex/graphics/pipeline/render_target/cache.h`, `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: DragonFury/docs/ESTADO.md#L687)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/ESTADO.md#L687)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0038-resolve-imagestore-all-cases.patch` (nº original `0038`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0038-resolve-imagestore-all-cases.patch` (nº original `0038`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0038-resolve-imagestore-all-cases.patch` (nº original `0038`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0038-resolve-imagestore-all-cases.patch` (nº original `0038`, commit `b86c4d1`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0038-resolve-imagestore-all-cases.patch (40619 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0029, X360-0030, X360-0033, X360-0034, X360-0021 (+10)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/render_target/cache.h:336; erro: include/rex/graphics/pipeline/render_target/cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0029` (`rt-direct-depth-resolve`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0033` (`rt-direct-elide-restores`), `X360-0034` (`hoist-uploads-restore-whitelist`), `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`) (+5 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0039-resolve-imagestore-all-cases/X360-0039-resolve-imagestore-all-cases.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0039-resolve-imagestore-all-cases/X360-0039-resolve-imagestore-all-cases.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0038`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
