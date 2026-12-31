# X360-0027 — Std140 system constants

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0027-std140-system-constants.patch](./X360-0027-std140-system-constants.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (de Skate3-Mobile): sem isto user_clip_planes (vec4[6]) ficava no
- offset 28, que o std140 nao permite (vec4 alinhado a 16). So e valido com
- uniformBufferStandardLayout/scalarBlockLayout, que o driver antigo da Qualcomm
- (Vulkan 1.1, Adreno 650 do RP5) nao tem. Com o outro preenchimento mais abaixo,
- todos os vec3/vec4/arrays ficam nos alinhamentos do std140.

**Arquivos alterados (1):** `include/rex/graphics/pipeline/shader/spirv_translator.h`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 650; Drivers: Driver Qualcomm do sistema *(evidência: DragonFury/docs/ESTADO.md#L513, DragonFury/docs/GUIA_PORT_XBOX360_ANDROID.md#L206)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DragonFury/docs/ESTADO.md#L513, DragonFury/docs/GUIA_PORT_XBOX360_ANDROID.md#L206)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0026-std140-system-constants.patch` (nº original `0026`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0026-std140-system-constants.patch` (nº original `0026`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0026-std140-system-constants.patch` (nº original `0026`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0026-std140-system-constants.patch` (nº original `0026`, commit `e422368`, 2026-10-13)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0027-std140-system-constants/X360-0027-std140-system-constants.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0027-std140-system-constants/X360-0027-std140-system-constants.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
