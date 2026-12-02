# X360-0352 — Zandatsu (Android, v1.4 polish): soften SGSR 1 edge sharpness and clamp negative deltaY.

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0352-sgsr1-softer-edge-no-halo.patch](./X360-0352-sgsr1-softer-edge-no-halo.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, v1.4 polish): soften SGSR 1 edge sharpness and clamp negative deltaY.


> Zandatsu (Android, v1.4 polish): soften SGSR 1 edge sharpness and clamp negative deltaY.
> Eliminates dark ringing halo around character silhouettes over bright explosions.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/shaders/host/present_sgsr_ps.hlsl`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0068-sgsr1-softer-edge-no-halo.patch` (nº original `0068`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0068-sgsr1-softer-edge-no-halo.patch` (nº original `0068`, commit `0fab797`, 2026-11-23)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/shaders/host/present_sgsr_ps.hlsl: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0352-sgsr1-softer-edge-no-halo/X360-0352-sgsr1-softer-edge-no-halo.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0352-sgsr1-softer-edge-no-halo/X360-0352-sgsr1-softer-edge-no-halo.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0068`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
