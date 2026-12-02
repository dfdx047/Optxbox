# X360-0025 — Rb2 fixes turnip switches

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0025-rb2-fixes-turnip-switches.patch](./X360-0025-rb2-fixes-turnip-switches.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `render_target_path_vulkan`: Vulkan render target implementation path

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (de RB2-Android, BSD-3): com "a+" a libc do Android comeca a ler no FIM do
- ficheiro (a glibc comeca no inicio), por isso os pipelines guardados nunca eram lidos e o
- armazenamento era refeito em cada arranque (pipelines compilados a meio do jogo).
- Take the path desktop NVIDIA GPUs take (they have no native D24): 32-bit float host depth.
- S3TC. vulkan_mask_features=textureCompressionBC takes the decompression fallbacks (as

**Arquivos alterados (6):** `include/rex/ui/flags.h`, `src/graphics/vulkan/pipeline_cache.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`, `src/ui/vulkan/vulkan_device.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx, ARM Mali; Drivers: Mesa Turnip, Driver Qualcomm do sistema *(evidência: Dragon-Burst/docs/ESTADO.md#L310, DragonFury/docs/ESTADO.md#L465, DragonFury/docs/ESTADO.md#L466)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: Dragon-Burst/docs/ESTADO.md#L310, DragonFury/docs/ESTADO.md#L465, DragonFury/docs/ESTADO.md#L466)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0024-rb2-fixes-turnip-switches.patch` (nº original `0024`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0024-rb2-fixes-turnip-switches.patch` (nº original `0024`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0024-rb2-fixes-turnip-switches.patch` (nº original `0024`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0024-rb2-fixes-turnip-switches.patch` (nº original `0024`, commit `1913a7f`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0024-rb2-fixes-turnip-switches.patch (13075 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências na série `0.10.0` (`f5337cd`):** `X360-0009` (`vulkan-driver-pipeline-cache`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0025-rb2-fixes-turnip-switches/X360-0025-rb2-fixes-turnip-switches.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0025-rb2-fixes-turnip-switches/X360-0025-rb2-fixes-turnip-switches.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_disable_depth_unorm24`, `vulkan_mask_features`, `dbz3_vk_disable_extensions`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
