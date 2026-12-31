# X360-0303 — Present fsr1 cas

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0303-present-fsr1-cas.patch](./X360-0303-present-fsr1-cas.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Zandatsu (renut/0019): AMD FSR 1 and CAS at scan-out, with the SDK presenter's options (ui/presenter.cpp, the same
- as the emulated GPU's): present_effect (bilinear, cas, fsr), present_fsr_sharpness_reduction,
- present_cas_additional_sharpness. Read every frame: they change live from the app's menu.
- Zandatsu (renut/0019): present_effect on the scan-out, as the emulated GPU's presenter does it.
- fsr: AMD FSR 1. EASU from the frame into an image of the scan-out's size when that is larger than the frame (else

**Arquivos alterados (5):** `app/src/renut_engine/gpu/backend/present.cpp`, `app/src/renut_engine/gpu/shaders/host/present_output.hlsli`, `app/src/renut_engine/gpu/shaders/host/present_easu_ps.hlsl`, `app/src/renut_engine/gpu/shaders/host/present_rcas_ps.hlsl`, `app/src/renut_engine/gpu/shaders/host/present_cas_ps.hlsl`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/CREDITS.md#L11)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0019-present-fsr1-cas.patch` (nº original `0019`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0019-present-fsr1-cas.patch` (nº original `0019`, commit `67f47cd`, 2026-10-24)
- **Dragon-Burst**: `patches/renut/0019-present-fsr1-cas.patch` (nº original `0019`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0019-present-fsr1-cas.patch` (nº original `0019`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0019-present-fsr1-cas.patch` (nº original `0019`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0303-present-fsr1-cas/X360-0303-present-fsr1-cas.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0303-present-fsr1-cas/X360-0303-present-fsr1-cas.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0019`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
