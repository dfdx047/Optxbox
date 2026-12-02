# X360-0255 — Native vertex fetch off by default

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0255-native-vertex-fetch-off-by-default.patch](./X360-0255-native-vertex-fetch-off-by-default.patch)

## O que corrige

**CVars definidas:** `gpu_native_vertex_fetch`

**Notas técnicas presentes no código do patch:**
- Native vertex fetch: which vertex fetches may read their words from Vulkan vertex attributes
- (fetched by the fixed-function vertex input from the shared memory buffer bound at the fetch
- constant's address) instead of loading them from the shared memory storage buffer. A fetch
- qualifies when its index is the untouched vertex index (r0.x as set up by the shader prologue,
- not written before - or never written at all if the shader has jumps, calls or loops), its

**Arquivos alterados (11):** `include/rex/graphics/pipeline/shader/shader.h`, `include/rex/graphics/pipeline/shader/spirv_translator.h`, `include/rex/graphics/primitive_processor.h`, `include/rex/graphics/vulkan/command_processor.h`, `src/graphics/pipeline/shader/spirv_translator.cpp`, `src/graphics/pipeline/shader/spirv_translator_fetch.cpp`, `src/graphics/pipeline/shader/translator.cpp`, `src/graphics/primitive_processor.cpp` (+3 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0017-native-vertex-fetch-off-by-default.patch` (nº original `0017`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/command_processor.h:717; erro: include/rex/graphics/vulkan/command_processor.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0255-native-vertex-fetch-off-by-default/X360-0255-native-vertex-fetch-off-by-default.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_native_vertex_fetch`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
