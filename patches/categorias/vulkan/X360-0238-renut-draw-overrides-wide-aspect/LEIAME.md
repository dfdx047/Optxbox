# X360-0238 — DBZ3-Android 0078: per-pixel-shader draw overrides (the Dragon Burst SDK's 0050, the registry onl...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0238-renut-draw-overrides-wide-aspect.patch](./X360-0238-renut-draw-overrides-wide-aspect.patch)

## O que corrige

**Resumo documentado no patch:** DBZ3-Android 0078: per-pixel-shader draw overrides (the Dragon Burst SDK's 0050, the registry only) and the


> DBZ3-Android 0078: per-pixel-shader draw overrides (the Dragon Burst SDK's 0050, the registry only) and the
> widescreen state (its 0186: wide_aspect.h), what the Renut renderer reads.

**Arquivos alterados (5):** `src/core/CMakeLists.txt`, `include/rex/graphics/draw_overrides.h`, `include/rex/graphics/wide_aspect.h`, `src/core/draw_overrides.cpp`, `src/core/wide_aspect.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/0078-renut-draw-overrides-wide-aspect.patch` (nº original `0078`, commit `89ef2e4`, 2026-10-30)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste (aplica limpo em rexglue-sdk 0.10.0 f5337cd; diverge em 465f9ef)`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/graphics/draw_overrides.h: já existe no diretório de trabalho; erro: src/core/draw_overrides.cpp: já existe no diretório de trabalho`).
  - Standalone em `rexglue-sdk` 0.10.0 (`f5337cd`): **aplica limpo**.

## Relações

- **Dependências na série `0.10.0` (`f5337cd`):** `X360-0002` (`android-core`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0238-renut-draw-overrides-wide-aspect/X360-0238-renut-draw-overrides-wide-aspect.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
