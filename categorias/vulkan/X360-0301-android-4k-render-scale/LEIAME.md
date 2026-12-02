# X360-0301 — Android 4k render scale

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0301-android-4k-render-scale.patch](./X360-0301-android-4k-render-scale.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Zandatsu (Android, renut/0017): code 5 is 3x (4K, 3840x2160) instead of 4x (2880p): the 4K option of the menu.
- The render resolutions only (codes 0-4: 720p, 480p, 1080p, 1440p, 2160p; Android: 4 is 540p, 5 is 2160p and 6

**Arquivos alterados (3):** `app/src/renut_engine/gpu/render/render_scale.h`, `app/src/renut_engine/gpu/render/surfaces.cpp`, `app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_common.h`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0017-android-4k-render-scale.patch` (nº original `0017`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0017-android-4k-render-scale.patch` (nº original `0017`, commit `6b5bd7a`, 2026-10-24)
- **Dragon-Burst**: `patches/renut/0017-android-4k-render-scale.patch` (nº original `0017`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0017-android-4k-render-scale.patch` (nº original `0017`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0017-android-4k-render-scale.patch` (nº original `0017`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/render_scale.h: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/render/surfaces.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0301-android-4k-render-scale/X360-0301-android-4k-render-scale.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0301-android-4k-render-scale/X360-0301-android-4k-render-scale.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0017`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
