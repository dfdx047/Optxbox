# X360-0365 — Patched fetch reordered vfetch

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0365-patched-fetch-reordered-vfetch.patch](./X360-0365-patched-fetch-reordered-vfetch.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst (2026-10-29): a draw with no vertex declaration reads the vertex shader's vfetch instructions as the
- game's Direct3D last patched them, and the game patches them again for its next draws before the render thread gets
- to this one: they are read now (DrawCall::fetch_words).
- Dragon Burst (2026-10-29): the words are the draw's, read on the game thread when it was queued (ReadPatchedFetchWords,
- queued.cpp): the game binds one shader to several declarations a frame (the loading screen's dragon balls, the

**Arquivos alterados (5):** `app/src/renut_engine/gpu/backend/queued.cpp`, `app/src/renut_engine/gpu/d3d/hooks/shader.cpp`, `app/src/renut_engine/gpu/guest/resources.h`, `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/draw.h`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L414)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0113-patched-fetch-reordered-vfetch.patch` (nº original `0113`, commit `34b4b9a`, 2026-10-29)
- **DragonBlast**: `patches/renut/0113-patched-fetch-reordered-vfetch.patch` (nº original `0113`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0113-patched-fetch-reordered-vfetch.patch` (nº original `0113`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/queued.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/d3d/hooks/shader.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0365-patched-fetch-reordered-vfetch/X360-0365-patched-fetch-reordered-vfetch.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0365-patched-fetch-reordered-vfetch/X360-0365-patched-fetch-reordered-vfetch.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0113`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
