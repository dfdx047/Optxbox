# X360-0037 — Mali no vertex stores

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0037-mali-no-vertex-stores.patch](./X360-0037-mali-no-vertex-stores.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: aceitar (Mali); draws com memexport no VS sao recusados.
- DBZ3-Android: Mali (Bifrost/Valhall) nao tem esta feature. So e precisa
- para memexport em vertex shaders, que o Budokai 3 nao usa; o command
- processor falha so o draw que a pedir.

**Arquivos alterados (2):** `src/graphics/vulkan/command_processor.cpp`, `src/ui/vulkan/vulkan_device.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: DragonFury/docs/ESTADO.md#L677)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/ESTADO.md#L677)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0036-mali-no-vertex-stores.patch` (nº original `0036`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0036-mali-no-vertex-stores.patch` (nº original `0036`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0036-mali-no-vertex-stores.patch` (nº original `0036`, commit `cb17b08`, 2026-10-14)
- **DragonBlast**: `patches/rexglue-sdk-android/0039-mali-no-vertex-stores.patch` (nº original `0039`, commit `7f2b69a`, 2026-11-13)
- **DragonFury**: `patches/0036-mali-no-vertex-stores.patch` (nº original `0036`, commit `f8df672`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0036-mali-no-vertex-stores.patch (2317 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências na série `0.10.0` (`f5337cd`):** `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0026` (`force-storage-buffer-range`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0037-mali-no-vertex-stores/X360-0037-mali-no-vertex-stores.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0037-mali-no-vertex-stores/X360-0037-mali-no-vertex-stores.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
