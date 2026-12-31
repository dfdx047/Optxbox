# X360-0358 — Dragon Burst (2026-10-28): Burst Limit post effects off on the Renut as on the emulated path.

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0358-burst-limit-post-effects.patch](./X360-0358-burst-limit-post-effects.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst (2026-10-28): Burst Limit post effects off on the Renut as on the emulated path.


> Dragon Burst (2026-10-28): Burst Limit post effects off on the Renut as on the emulated path.
> 
> The pixel shaders carry the emulated path's ucode hash (HashShaderUcode, the XXH3 of the microcode as Xenia hashes
> it); the draw overrides keyed by it (burstlimit_patches.cpp: depth_of_field, glow_blur, motion_blur, soft_filter)
> drop the draws or replace pixel constants, so the background is as sharp as on the emulated path. Diagnostics, only
> with banjo_renut_diag_draw_log_s: the logged draws name the pixel shader c255 (device, literal, upload) and the
> toon shaders' c0-c8; the 256x256 DXT1 ramps and wide DXT5 textures log their first blocks once ([db-ramp]).

**Arquivos alterados (6):** `app/src/renut_engine/gpu/d3d/hooks/shader.cpp`, `app/src/renut_engine/gpu/guest/resources.h`, `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/shader_library.cpp`, `app/src/renut_engine/gpu/render/shader_library.h`, `app/src/renut_engine/gpu/render/textures.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L125)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0104-burst-limit-post-effects.patch` (nº original `0104`, commit `6584599`, 2026-10-28)
- **DragonBlast**: `patches/renut/0104-burst-limit-post-effects.patch` (nº original `0104`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0104-burst-limit-post-effects.patch` (nº original `0104`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/d3d/hooks/shader.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/guest/resources.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0358-burst-limit-post-effects/X360-0358-burst-limit-post-effects.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0358-burst-limit-post-effects/X360-0358-burst-limit-post-effects.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0104`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
