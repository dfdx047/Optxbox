# X360-0343 — Zandatsu (Android, Phase 5D): fix Ultrawide Save/Pause menu 20% unfiltered seam and auto-enable A...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0343-widescreen-menu-seam-and-afrc-auto.patch](./X360-0343-widescreen-menu-seam-and-afrc-auto.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 5D): fix Ultrawide Save/Pause menu 20% unfiltered seam and auto-enable AFRC on Mali Valhall v10+:


> Zandatsu (Android, Phase 5D): fix Ultrawide Save/Pause menu 20% unfiltered seam and auto-enable AFRC on Mali Valhall v10+:
> - draw.cpp: do not widen destination texture on 1280-column menu captures of the widened back buffer.
> - video.cpp: default swordman_renut_afrc = auto (enables AFRC on 3-digit Mali/Immortalis/G1* = -15% GPU ms on G615; off on G57).

**CVars definidas:** `swordman_renut_afrc`

**Arquivos alterados (2):** `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

GPUs: ARM Mali

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0059-widescreen-menu-seam-and-afrc-auto.patch` (nº original `0059`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0059-widescreen-menu-seam-and-afrc-auto.patch` (nº original `0059`, commit `760e872`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0343-widescreen-menu-seam-and-afrc-auto/X360-0343-widescreen-menu-seam-and-afrc-auto.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0343-widescreen-menu-seam-and-afrc-auto/X360-0343-widescreen-menu-seam-and-afrc-auto.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0059`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_afrc`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
