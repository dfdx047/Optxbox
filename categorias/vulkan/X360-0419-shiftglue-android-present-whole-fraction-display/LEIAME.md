# X360-0419 — feat(android): present at a whole fraction of the display

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0419-shiftglue-android-present-whole-fraction-display.patch](./X360-0419-shiftglue-android-present-whole-fraction-display.patch)

## O que corrige

**Resumo documentado no patch:** feat(android): present at a whole fraction of the display


> size
> 
> Android's swapchain scales its images to the window, so a swapchain
> smaller than the display costs no composition. The presenter now
> divides it by the largest whole number that still holds the game's
> output at the render scale (android_present_divisor: 0 automatic, 1
> the display's size). A 2960x1848 tablet presents at 1480x924 at 1x; a
> 1080p screen keeps its size.
> 
> Tests: S10 Ultra (Mali-G720) two cooled race runs each, 21.45-21.76 ms
> against 22.54-22.63 at 2,400-3,000 draws, image fills the panel;
> Odin 2 Portal keeps its 1920x1080 swapchain
>  src/ui/vulkan/vulkan_presenter.cpp | 38 ++++++++++++++++++++++++++++++
>  1 file changed, 38 insertions(+)

**CVars definidas:** `android_present_divisor`

**Arquivos alterados (1):** `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740); GPUs: Mali-G720 *(evidência: RoadToHorizons/docs/MALI_BACKLOG.md#L86)*

## Jogos

Forza Horizon (Xbox 360) *(refs: RoadToHorizons/docs/MALI_BACKLOG.md#L86)*

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 5f2c75cb5f)` (sem numeração, commit `5f2c75cb5f`, Mon, 2 Nov 2026 01:43:52 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/ui/vulkan/vulkan_presenter.cpp:15; erro: src/ui/vulkan/vulkan_presenter.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0419-shiftglue-android-present-whole-fraction-display/X360-0419-shiftglue-android-present-whole-fraction-display.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0419-shiftglue-android-present-whole-fraction-display/X360-0419-shiftglue-android-present-whole-fraction-display.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `android_present_divisor`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
