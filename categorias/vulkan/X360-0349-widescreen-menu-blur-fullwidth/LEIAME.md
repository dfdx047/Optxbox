# X360-0349 — Zandatsu (Android, Phase 5D++++++): expand viewport for XUI 2-pass menu blur (PS 10140E45F89324E5...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0349-widescreen-menu-blur-fullwidth.patch](./X360-0349-widescreen-menu-blur-fullwidth.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 5D++++++): expand viewport for XUI 2-pass menu blur (PS 10140E45F89324E5) in Ultrawide.


> Zandatsu (Android, Phase 5D++++++): expand viewport for XUI 2-pass menu blur (PS 10140E45F89324E5) in Ultrawide.
> Eliminates the 20% transparent right strip where raw 3D bricks showed through the green Pause/Save blur.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0065-widescreen-menu-blur-fullwidth.patch` (nº original `0065`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0065-widescreen-menu-blur-fullwidth.patch` (nº original `0065`, commit `99cb798`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0349-widescreen-menu-blur-fullwidth/X360-0349-widescreen-menu-blur-fullwidth.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0349-widescreen-menu-blur-fullwidth/X360-0349-widescreen-menu-blur-fullwidth.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0065`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
