# X360-0128 — Xp publish shader translations only once they are com

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0128-xp-publish-shader-translations-only-once-they-ar.patch](./X360-0128-xp-publish-shader-translations-only-once-they-ar.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- True if the shader has already been translated. Published last by the
- translating thread (release), so once this is true, the binary, the
- validity and the shader's bindings are complete.
- Publish last: readers take is_translated() as the binary, the validity and
- (after PostTranslation) the shader's bindings being complete.

**Arquivos alterados (2):** `include/rex/graphics/pipeline/shader/shader.h`, `src/graphics/pipeline/shader/translator.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0128-xp-publish-shader-translations-only-once-they-are-com.patch` (nº original `0128`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0128-xp-publish-shader-translations-only-once-they-are-com.patch` (nº original `0128`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0128-xp-publish-shader-translations-only-once-they-are-com.patch` (nº original `0128`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0128-xp-publish-shader-translations-only-once-they-ar/X360-0128-xp-publish-shader-translations-only-once-they-ar.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0128-xp-publish-shader-translations-only-once-they-ar/X360-0128-xp-publish-shader-translations-only-once-they-ar.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
