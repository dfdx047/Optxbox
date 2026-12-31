# X360-0406 — Shiftglue rth 0005 implicit lod uniform any driver

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0406-shiftglue-rth-0005-implicit-lod-uniform-any-driv.patch](./X360-0406-shiftglue-rth-0005-implicit-lod-uniform-any-driv.patch)

## O que corrige

**CVars definidas:** `spirv_implicit_lod_2d_uniform`

**Notas técnicas presentes no código do patch:**
- Road to Horizons: the same quad-uniform rule on every driver. Mali's explicit-gradient sampling runs at a fraction
- of the rate of implicit LOD (Poco X6 Pro, Mali-G615, 480p race: 21.1 -> 22.2 FPS, 2026-11-15).

**Arquivos alterados (2):** `src/graphics/pipeline/shader/spirv_translator.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6); GPUs: Mali-G615 MC6

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-rth-0005-implicit-lod-uniform-any-driver.patch` (sem numeração, commit `f6719948`, 2026-11-15)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/shader/spirv_translator.cpp:94; erro: src/graphics/pipeline/shader/spirv_translator.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0406-shiftglue-rth-0005-implicit-lod-uniform-any-driv/X360-0406-shiftglue-rth-0005-implicit-lod-uniform-any-driv.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0406-shiftglue-rth-0005-implicit-lod-uniform-any-driv/X360-0406-shiftglue-rth-0005-implicit-lod-uniform-any-driv.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `spirv_implicit_lod_2d_uniform`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
