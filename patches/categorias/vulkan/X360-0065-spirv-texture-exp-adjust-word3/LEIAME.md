# X360-0065 — Spirv texture exp adjust word3

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0065-spirv-texture-exp-adjust-word3.patch](./X360-0065-spirv-texture-exp-adjust-word3.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- word 3 (exp_adjust). Dragon Burst: era lido da word 4, onde os bits
- 13:18 sao parte do LOD bias (12:21) - com o LOD bias -1 do Burst Limit
- o resultado saia multiplicado por 2^-16 (preto). O tradutor DXBC le a

**Arquivos alterados (1):** `src/graphics/pipeline/shader/spirv_translator_fetch.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L205)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0064-spirv-texture-exp-adjust-word3.patch` (nº original `0064`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0064-spirv-texture-exp-adjust-word3.patch` (nº original `0064`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0064-spirv-texture-exp-adjust-word3.patch` (nº original `0064`, commit `baf1800`, 2026-10-15)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0065-spirv-texture-exp-adjust-word3/X360-0065-spirv-texture-exp-adjust-word3.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0065-spirv-texture-exp-adjust-word3/X360-0065-spirv-texture-exp-adjust-word3.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
