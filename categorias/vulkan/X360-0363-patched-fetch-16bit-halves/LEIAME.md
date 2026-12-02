# X360-0363 — Patched fetch 16bit halves

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0363-patched-fetch-16bit-halves.patch](./X360-0363-patched-fetch-16bit-halves.patch)

## O que corrige

**CVars definidas:** `swordman_renut_diag_vs`

**Notas técnicas presentes no código do patch:**
- Dragon Burst (2026-10-28): 16-bit data (every Xbox 360 FLOAT16_n / SHORTn / USHORTn declaration type) is 8in16,
- fetched with the stream's 8in32 swap, which exchanges each pair of components; D3D patched the vfetch's
- destination swizzle to undo it (the toon VS 59D0D3EA: normal _xyz -> _yxw, uv xy__ -> yx__), but the
- recompiled shader keeps the container's swizzle, so the halves are swapped back here as for a declaration
- of that type (BoundDeclType). Without it the characters' normal and uv came in swapped: grey hair.

**Arquivos alterados (3):** `app/src/renut_engine/gpu/d3d/hooks/shader.cpp`, `app/src/renut_engine/gpu/guest/resources.h`, `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L374)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0111-patched-fetch-16bit-halves.patch` (nº original `0111`, commit `4b679ef`, 2026-10-29)
- **DragonBlast**: `patches/renut/0111-patched-fetch-16bit-halves.patch` (nº original `0111`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0111-patched-fetch-16bit-halves.patch` (nº original `0111`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/d3d/hooks/shader.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/guest/resources.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0363-patched-fetch-16bit-halves/X360-0363-patched-fetch-16bit-halves.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0363-patched-fetch-16bit-halves/X360-0363-patched-fetch-16bit-halves.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0111`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_diag_vs`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
