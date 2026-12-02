# X360-0366 — Present fsr max height

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0366-present-fsr-max-height.patch](./X360-0366-present-fsr-max-height.patch)

## O que corrige

**CVars definidas:** `swordman_renut_fsr_max_height`

**Notas técnicas presentes no código do patch:**
- Dragon Burst (2026-10-29): a performance-mode upscale (1.75x or more: the weak GPUs' 540p or 480p on a 1080p
- screen) runs FSR to this height, EASU and RCAS there, and the bilinear scan-out takes it to the screen. In the
- Snapdragon 480+ profile (RP5 GPU at 305 MHz) EASU + RCAS from 540p to 1080p took 7.9 ms of a 17.5 ms frame.
- 0: FSR always to the screen's height.
- Dragon Burst (2026-10-29): kFsrScaled, FSR at swordman_renut_fsr_max_height, then the bilinear scan-out.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/present.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: Dragon-Burst/docs/renut/PROGRESSO.md#L432, Dragon-Burst/docs/renut/PROGRESSO.md#L438)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L432, Dragon-Burst/docs/renut/PROGRESSO.md#L438)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0114-present-fsr-max-height.patch` (nº original `0114`, commit `f2f141a`, 2026-10-29)
- **DragonBlast**: `patches/renut/0114-present-fsr-max-height.patch` (nº original `0114`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0114-present-fsr-max-height.patch` (nº original `0114`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0366-present-fsr-max-height/X360-0366-present-fsr-max-height.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0366-present-fsr-max-height/X360-0366-present-fsr-max-height.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0114`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_fsr_max_height`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
