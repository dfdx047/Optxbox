# X360-0394 — Dragon Blast (2026-11-14): swordman_renut_swap_images, the Renut swap chain image count (read at...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0394-swap-images.patch](./X360-0394-swap-images.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Blast (2026-11-14): swordman_renut_swap_images, the Renut swap chain image count (read at start; 0 =


> Dragon Blast (2026-11-14): swordman_renut_swap_images, the Renut swap chain image count (read at start; 0 =
> frames in flight + 1). Frame generation presents twice a game frame at 120 Hz, which a 3-image chain only fits
> with no slack.

**CVars definidas:** `swordman_renut_swap_images`

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

Aparelhos: AYN Odin 3; GPUs: Adreno *(evidência: DragonBlast/docs/ROADMAP.md#L102, DragonBlast/docs/ROADMAP.md#L103)*

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/renut/0208-swap-images.patch` (nº original `0208`, commit `a7cef7a`, 2026-11-14)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0394-swap-images/X360-0394-swap-images.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0394-swap-images/X360-0394-swap-images.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0208`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_swap_images`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
