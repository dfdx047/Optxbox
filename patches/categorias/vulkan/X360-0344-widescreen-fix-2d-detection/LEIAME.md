# X360-0344 — Zandatsu (Android, Phase 5D+): prevent Ultrawide from flipping to 16:9 during boss attacks/heavy...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0344-widescreen-fix-2d-detection.patch](./X360-0344-widescreen-fix-2d-detection.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 5D+): prevent Ultrawide from flipping to 16:9 during boss attacks/heavy effects:


> Zandatsu (Android, Phase 5D+): prevent Ultrawide from flipping to 16:9 during boss attacks/heavy effects:
> - Increase kMaxWidened from 32 to 128 so chapter/boss targets never overflow.
> - Count draws to any full-width (GuestScreenWidth x 720) surface, not only IsWidenedSurface.
> - Gate captures-based 2D menu detection to widened < 500 and require 6 consecutive frames.

**Arquivos alterados (3):** `app/src/renut_engine/gpu/guest/sa2_screen.cpp`, `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/d3d/hooks/device.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0060-widescreen-fix-2d-detection.patch` (nº original `0060`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0060-widescreen-fix-2d-detection.patch` (nº original `0060`, commit `1b2b6dd`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/guest/sa2_screen.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0344-widescreen-fix-2d-detection/X360-0344-widescreen-fix-2d-detection.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0344-widescreen-fix-2d-detection/X360-0344-widescreen-fix-2d-detection.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0060`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
