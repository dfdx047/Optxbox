# X360-0089 — Compute read waits for writes

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0089-compute-read-waits-for-writes.patch](./X360-0089-compute-read-waits-for-writes.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0088: a textura pode ter sido escrita pelo passo 4 (alvo de cor) ou por uma copia/compute ha
- pouco e a ultima transicao so a deixou visivel aos shaders de graficos. O compute do 3b le-a
- logo a seguir: espera por qualquer escrita anterior (no RP5, com o contorno pelo caminho
- normal + passo 4 e a reducao por compute, a imagem saia amarela, 17/10 05:09).

**Arquivos alterados (1):** `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: Dragon-Burst/docs/ESTADO.md#L686)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L686)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0088-compute-read-waits-for-writes.patch` (nº original `0088`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0088-compute-read-waits-for-writes.patch` (nº original `0088`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0088-compute-read-waits-for-writes.patch` (nº original `0088`, commit `4d27a6e`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0011, X360-0018, X360-0019, X360-0020, X360-0021 (+14)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/texture_cache.cpp:2270; erro: src/graphics/vulkan/texture_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0021` (`direct-resolve-to-texture`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0044` (`resolve-early-transition`), `X360-0045` (`sample-transition-diagnostic`) (+9 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0089-compute-read-waits-for-writes/X360-0089-compute-read-waits-for-writes.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0089-compute-read-waits-for-writes/X360-0089-compute-read-waits-for-writes.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0088`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
