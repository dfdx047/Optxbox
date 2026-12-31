# X360-0038 — Mali optional features

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0038-mali-optional-features.patch](./X360-0038-mali-optional-features.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_require_geometry_shader`: Require geometryShader support for Vulkan GPU emulation (disable to allow fallback primitive emulation paths)
- `vulkan_require_fill_mode_non_solid`: Require fillModeNonSolid support for Vulkan GPU emulation (disable to allow fallback to solid fill for line/point polygon modes)

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: continuar sem paridade exata (Mali).
- DBZ3-Android: continuar sem paridade exata (Mali).
- DBZ3-Android: continuar sem paridade exata (Mali).

**Arquivos alterados (2):** `src/graphics/vulkan/render_target_cache.cpp`, `src/ui/vulkan/vulkan_device.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: DragonFury/docs/ESTADO.md#L682, DragonFury/docs/ESTADO.md#L683)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/ESTADO.md#L682, DragonFury/docs/ESTADO.md#L683)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0037-mali-optional-features.patch` (nº original `0037`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0037-mali-optional-features.patch` (nº original `0037`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0037-mali-optional-features.patch` (nº original `0037`, commit `cb17b08`, 2026-10-14)
- **DragonBlast**: `patches/rexglue-sdk-android/0040-mali-optional-features.patch` (nº original `0040`, commit `7f2b69a`, 2026-11-13)
- **DragonFury**: `patches/0037-mali-optional-features.patch` (nº original `0037`, commit `5c2c42b`, 2026-10-13)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências na série `0.10.0` (`f5337cd`):** `X360-0242` (`vulkan-depth-format-switch`), `X360-0037` (`mali-no-vertex-stores`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0038-mali-optional-features/X360-0038-mali-optional-features.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0038-mali-optional-features/X360-0038-mali-optional-features.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_require_geometry_shader`, `vulkan_require_fill_mode_non_solid`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
