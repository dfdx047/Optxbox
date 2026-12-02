# X360-0293 — Android 540p render scale

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0293-android-540p-render-scale.patch](./X360-0293-android-540p-render-scale.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- SwordMan (Android): code 4 is 3/4 (540p, 960x540) instead of 3x (4K, which no phone renders). The shader table
- (renutTextureScale, shader_common.h) has the same change; the shader cache is built for Android only.

**Arquivos alterados (3):** `app/src/renut_engine/gpu/render/render_scale.h`, `app/src/renut_engine/gpu/render/surfaces.cpp`, `app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_common.h`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0009-android-540p-render-scale.patch` (nº original `0009`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0009-android-540p-render-scale.patch` (nº original `0009`, commit `df47eda`, 2026-10-23)
- **Dragon-Burst**: `patches/renut/0009-android-540p-render-scale.patch` (nº original `0009`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0009-android-540p-render-scale.patch` (nº original `0009`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0009-android-540p-render-scale.patch` (nº original `0009`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/render_scale.h: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/render/surfaces.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0293-android-540p-render-scale/X360-0293-android-540p-render-scale.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0293-android-540p-render-scale/X360-0293-android-540p-render-scale.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0009`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
