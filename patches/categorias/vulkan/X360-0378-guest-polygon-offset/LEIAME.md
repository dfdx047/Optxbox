# X360-0378 — Guest polygon offset

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0378-guest-polygon-offset.patch](./X360-0378-guest-polygon-offset.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Fury (2026-10-30): the guest's polygon offset, as Xenia's host render target path takes it
- (GetPreferredFacePolygonOffset): PA_SU_SC_MODE_CNTL poly_offset_front_enable (bit 11) unless front faces are
- culled, else poly_offset_back_enable (bit 12); poly_offset_para_enable (bit 13) for points and lines. The values are
- the device's copies of PA_SU_POLY_OFFSET_FRONT/BACK_SCALE/OFFSET at 0x2A50 (D3DRS_SLOPESCALEDEPTHBIAS * 16,
- D3DRS_DEPTHBIAS). The constant is in units of 24-bit depth (2^24 - 1 a unit, Xenia's

**Arquivos alterados (3):** `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/pipeline.cpp`, `app/src/renut_engine/gpu/render/pipeline.h`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DragonFury**: `patches/renut/0205-guest-polygon-offset.patch` (nº original `0205`, commit `c998eaa`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/render/pipeline.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0378-guest-polygon-offset/X360-0378-guest-polygon-offset.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0378-guest-polygon-offset/X360-0378-guest-polygon-offset.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0205`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
