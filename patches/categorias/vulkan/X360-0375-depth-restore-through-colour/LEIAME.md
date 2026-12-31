# X360-0375 — Depth restore through colour

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0375-depth-restore-through-colour.patch](./X360-0375-depth-restore-through-colour.patch)

## O que corrige

**CVars definidas:** `swordman_renut_depth_restore`

**Notas técnicas presentes no código do patch:**
- Dragon Fury (2026-10-30): RestoreDepthThroughColorLocked, a pipeline per depth format.
- Dragon Fury (2026-10-30): the Budokai put a depth buffer back by drawing it as colour. After the frame's first pass
- they resolve the depth (a whole depth resolve), clear, and later draw that resolve's memory, sampled as 8_8_8_8,
- into a colour surface over the depth buffer's EDRAM (no depth bound): on the console the words land in the depth
- tiles, and the second pass (the Dragon Universe map's sky and clouds) tests against the depth as it was resolved.

**Arquivos alterados (8):** `app/src/renut_engine/gpu/backend/video.cpp`, `app/src/renut_engine/gpu/backend/video.h`, `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/surfaces.cpp`, `app/src/renut_engine/gpu/render/surfaces.h`, `app/src/renut_engine/gpu/render/textures.cpp`, `app/src/renut_engine/gpu/render/textures.h`, `app/src/renut_engine/gpu/shaders/host/depth_restore_ps.hlsl`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DragonFury/docs/PROGRESSO.md#L93)*

## De onde veio

- **DragonFury**: `patches/renut/0202-depth-restore-through-colour.patch` (nº original `0202`, commit `8d36388`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/backend/video.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0375-depth-restore-through-colour/X360-0375-depth-restore-through-colour.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0375-depth-restore-through-colour/X360-0375-depth-restore-through-colour.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0202`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_depth_restore`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
