# X360-0348 — Zandatsu (Android, Phase 5D+++++): fill full Ultrawide screen on 2D menus/videos too.

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0348-widescreen-stretch-2d-menus.patch](./X360-0348-widescreen-stretch-2d-menus.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 5D+++++): fill full Ultrawide screen on 2D menus/videos too.


> Zandatsu (Android, Phase 5D+++++): fill full Ultrawide screen on 2D menus/videos too.
> FrontBufferImageLocked already crops to the clean 0..1280 region for Frame2D; FitFrame now fills
> the full display in widescreen mode so menus have zero black bars while 3D stays true Hor+ Ultrawide.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/present.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0064-widescreen-stretch-2d-menus.patch` (nº original `0064`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0064-widescreen-stretch-2d-menus.patch` (nº original `0064`, commit `c073aff`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0348-widescreen-stretch-2d-menus/X360-0348-widescreen-stretch-2d-menus.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0348-widescreen-stretch-2d-menus/X360-0348-widescreen-stretch-2d-menus.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0064`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
