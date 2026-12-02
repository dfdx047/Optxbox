# X360-0100 — Vdswap frame hook

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0100-vdswap-frame-hook.patch](./X360-0100-vdswap-frame-hook.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Project SwordMan (0100): ponto de pausa e contador de frames do app Android. O app
- define este ponteiro (android_hooks.cpp); o VdSwap chama-o no inicio de cada frame
- que o jogo apresenta, na thread do jogo que apresenta. Com a pausa pedida (menus do
- app por cima do jogo) essa thread fica parada ali ate a pausa acabar. Generico: nao
- depende de enderecos de um jogo. nullptr no PC.

**Arquivos alterados (1):** `src/kernel/xboxkrnl/xboxkrnl_video.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: ProjectSwordMan/docs/renut-port-analysis.md#L128)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0100-vdswap-frame-hook.patch` (nº original `0100`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0100-vdswap-frame-hook.patch` (nº original `0100`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0100-vdswap-frame-hook.patch` (nº original `0100`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0056, X360-0057`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/kernel/xboxkrnl/xboxkrnl_video.cpp:423; erro: src/kernel/xboxkrnl/xboxkrnl_video.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0056` (`gpu-startup-diagnostics`), `X360-0057` (`kernel-wait-diagnostics`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0100-vdswap-frame-hook/X360-0100-vdswap-frame-hook.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0100-vdswap-frame-hook/X360-0100-vdswap-frame-hook.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0100`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
