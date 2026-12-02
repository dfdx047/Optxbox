# X360-0050 — Vulkan texture replacement

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0050-vulkan-texture-replacement.patch](./X360-0050-vulkan-texture-replacement.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst: imagens de substituicao (packs de texturas e as imagens que o jogo
- da em memoria, como os icones nitidos dos botoes do Burst Limit). A cache comum
- ja criou a textura em RGBA8 ao tamanho da imagem, com a cadeia de mips; aqui so
- se copiam os niveis para ela.
- Dragon Burst: buffers de subida das substituicoes, libertados quando a GPU

**Arquivos alterados (2):** `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/COMPATIBILIDADE.md#L50, Dragon-Burst/docs/ESTADO.md#L175)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0049-vulkan-texture-replacement.patch` (nº original `0049`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0049-vulkan-texture-replacement.patch` (nº original `0049`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0049-vulkan-texture-replacement.patch` (nº original `0049`, commit `cb17b08`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0029, X360-0039, X360-0011, X360-0018 (+5)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/texture_cache.cpp:2088; erro: src/graphics/vulkan/texture_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0044` (`resolve-early-transition`), `X360-0045` (`sample-transition-diagnostic`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0050-vulkan-texture-replacement/X360-0050-vulkan-texture-replacement.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0050-vulkan-texture-replacement/X360-0050-vulkan-texture-replacement.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0049`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
