# X360-0374 — Budokai rendering fixes

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0374-budokai-rendering-fixes.patch](./X360-0374-budokai-rendering-fixes.patch)

## O que corrige

**CVars definidas:** `swordman_renut_invalid_fetch`

**Notas técnicas presentes no código do patch:**
- Dragon Fury (2026-10-30): and each element's destination swizzle as compiled (word 1's low 12 bits), same order.
- Dragon Fury (2026-10-30): the other components D3D's bind moved. The recompiled shader reads each element with
- the swizzle it was compiled with; the GPU with the one the bind wrote (from the declaration's type). The
- Budokai's colours are D3DCOLOR: compiled xyzw, bound zyxw (the swapped word holds B, G, R, A), so the host
- element takes the bound swizzle: the type that puts in each component the shader reads what the GPU's fetch

**Arquivos alterados (8):** `app/src/renut_engine/gpu/d3d/hooks/device.cpp`, `app/src/renut_engine/gpu/d3d/hooks/shader.cpp`, `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/textures.cpp`, `app/src/renut_engine/gpu/shaders/host/gs_vertex.hlsli`, `app/src/renut_engine/gpu/shaders/host/point_sprite_gs.hlsl`, `app/src/renut_engine/gpu/shaders/host/rectangle_list_gs.hlsl`, `app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_recompiler.cpp`

## Onde funcionou

GPUs: Adreno 650 *(evidência: DragonFury/docs/PROGRESSO.md#L80)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DragonFury/docs/PROGRESSO.md#L80)*

## De onde veio

- **DragonFury**: `patches/renut/0201-budokai-rendering-fixes.patch` (nº original `0201`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/d3d/hooks/device.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/d3d/hooks/shader.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0374-budokai-rendering-fixes/X360-0374-budokai-rendering-fixes.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0374-budokai-rendering-fixes/X360-0374-budokai-rendering-fixes.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0201`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_invalid_fetch`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
