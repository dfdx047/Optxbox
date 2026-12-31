# X360-0291 — Android rgba swapchain

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0291-android-rgba-swapchain.patch](./X360-0291-android-rgba-swapchain.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- SwordMan (Android): RGBA, the gralloc's own layout. Turnip lists BGRA too, but the Adreno gralloc rejects its buffers
- ("Memory Layout input parameter validation failed") and nothing reaches the screen.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno; Drivers: Mesa Turnip

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0007-android-rgba-swapchain.patch` (nº original `0007`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0007-android-rgba-swapchain.patch` (nº original `0007`, commit `38b15b9`, 2026-10-23)
- **Dragon-Burst**: `patches/renut/0007-android-rgba-swapchain.patch` (nº original `0007`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0007-android-rgba-swapchain.patch` (nº original `0007`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0007-android-rgba-swapchain.patch` (nº original `0007`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0291-android-rgba-swapchain/X360-0291-android-rgba-swapchain.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0291-android-rgba-swapchain/X360-0291-android-rgba-swapchain.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0007`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
