# X360-0016 — Android fsr1 cas

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0016-android-fsr1-cas.patch](./X360-0016-android-fsr1-cas.patch)

## O que corrige

**Arquivos alterados (1):** `src/ui/CMakeLists.txt`

## Onde funcionou

Aparelhos: Anbernic RG Cube (Mali-G57) *(evidência: Dragon-Burst/docs/COMPATIBILIDADE.md#L59)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/COMPATIBILIDADE.md#L59)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0015-android-fsr1-cas.patch` (nº original `0015`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0015-android-fsr1-cas.patch` (nº original `0015`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0015-android-fsr1-cas.patch` (nº original `0015`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0015-android-fsr1-cas.patch` (nº original `0015`, commit `b9e9af6`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0015-android-fsr1-cas.patch (846 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências na série `0.10.0` (`f5337cd`):** `X360-0002` (`android-core`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0016-android-fsr1-cas/X360-0016-android-fsr1-cas.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0016-android-fsr1-cas/X360-0016-android-fsr1-cas.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
