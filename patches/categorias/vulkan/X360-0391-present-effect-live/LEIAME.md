# X360-0391 — Dragon Blast (2026-11-13): the Renut's scan-out follows present_effect_live, the in-game menu's u...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0391-present-effect-live.patch](./X360-0391-present-effect-live.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Blast (2026-11-13): the Renut's scan-out follows present_effect_live, the in-game menu's upscaler (the SDK


> Dragon Blast (2026-11-13): the Renut's scan-out follows present_effect_live, the in-game menu's upscaler (the SDK
> presenter's live override: 1 = bilinear, 2 = FSR 1), so switching it no longer needs a restart in the Renut.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/present.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/renut/0205-present-effect-live.patch` (nº original `0205`, commit `b458075`, 2026-11-13)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0391-present-effect-live/X360-0391-present-effect-live.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0391-present-effect-live/X360-0391-present-effect-live.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0205`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
