# X360-0371 — Dragon Burst renut 0119: the Qualcomm driver gets the compact draw layout when it reports 5-7 des...

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0371-qualcomm-driver-compact-sets.patch](./X360-0371-qualcomm-driver-compact-sets.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst renut 0119: the Qualcomm driver gets the compact draw layout when it reports 5-7 descriptor sets


> Dragon Burst renut 0119: the Qualcomm driver gets the compact draw layout when it reports 5-7 descriptor sets
> 
> The Honor Magic 7 Pro (Adreno 830, Qualcomm's Vulkan 1.3 driver, maxBoundDescriptorSets 7) crashed in
> vkCreatePipelineLayout on the 8-set draw layout at the Renut's start (SIGSEGV in vulkan.adreno.so). The compact
> layout (the Mali-G57's) is now used there too; below 5 the sets stay merged (Adreno 650), Turnip keeps the 8.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

Aparelhos: AYN Odin 3; GPUs: Adreno 650, Adreno 830, Mali-G57; Drivers: Mesa Turnip, Driver Qualcomm do sistema

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **Dragon-Burst**: `patches/renut/0119-qualcomm-driver-compact-sets.patch` (nº original `0119`, commit `d94eb1f`, 2026-10-29)
- **DragonBlast**: `patches/renut/0119-qualcomm-driver-compact-sets.patch` (nº original `0119`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0119-qualcomm-driver-compact-sets.patch` (nº original `0119`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0371-qualcomm-driver-compact-sets/X360-0371-qualcomm-driver-compact-sets.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0371-qualcomm-driver-compact-sets/X360-0371-qualcomm-driver-compact-sets.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0119`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
