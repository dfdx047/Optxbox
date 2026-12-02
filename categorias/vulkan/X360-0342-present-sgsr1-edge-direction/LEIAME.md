# X360-0342 — Zandatsu (Android, Phase 5C): add Qualcomm SGSR1 Edge Direction (BSD-3-Clause) single-pass FP16

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0342-present-sgsr1-edge-direction.patch](./X360-0342-present-sgsr1-edge-direction.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 5C): add Qualcomm SGSR1 Edge Direction (BSD-3-Clause) single-pass FP16


> Zandatsu (Android, Phase 5C): add Qualcomm SGSR1 Edge Direction (BSD-3-Clause) single-pass FP16
> spatial upscaler (present_effect = sgsr). Runs directly in the swapchain pass with zero intermediate
> texture or extra render pass, cutting scan-out bandwidth in half vs FSR 1 on Mali.

**Arquivos alterados (2):** `app/src/renut_engine/gpu/backend/present.cpp`, `app/src/renut_engine/gpu/shaders/host/present_sgsr_ps.hlsl`

## Onde funcionou

GPUs: ARM Mali; Drivers: Driver Qualcomm do sistema

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0058-present-sgsr1-edge-direction.patch` (nº original `0058`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0058-present-sgsr1-edge-direction.patch` (nº original `0058`, commit `55d93c5`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0342-present-sgsr1-edge-direction/X360-0342-present-sgsr1-edge-direction.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0342-present-sgsr1-edge-direction/X360-0342-present-sgsr1-edge-direction.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0058`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
