# X360-0437 — fix(vulkan): skip sparse shared memory on turnip

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0437-shiftglue-vulkan-skip-sparse-shared-memory-turni.patch](./X360-0437-shiftglue-vulkan-skip-sparse-shared-memory-turni.patch)

## O que corrige

**Resumo documentado no patch:** fix(vulkan): skip sparse shared memory on turnip


> Turnip on the Adreno 740 advertises sparse residency buffers, but
> resolves written into the sparse shared memory read back as zeros, so
> every frame came out black. A plain buffer renders correctly and lets
> the Odin 2 Portal run Turnip, which is 11% faster than the stock driver
> at 1x and 16% faster at 4x MSAA, with a much lower p95 frame time.
> 
> Tests: Odin 2 Portal drive route with turnip-r8 at 4x and no sparse
> flag renders the correct image; frame median 40.6 ms, p95 49.9 ms
> (stock 48.7 ms, p95 76 ms)
>  src/graphics/vulkan/shared_memory.cpp | 9 ++++++++-
>  1 file changed, 8 insertions(+), 1 deletion(-)

**Arquivos alterados (1):** `src/graphics/vulkan/shared_memory.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740); GPUs: Adreno 740; Drivers: Mesa Turnip, Driver Vulkan do sistema

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit cd5c76c841)` (sem numeração, commit `cd5c76c841`, Thu, 8 Oct 2026 02:16:16 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0437-shiftglue-vulkan-skip-sparse-shared-memory-turni/X360-0437-shiftglue-vulkan-skip-sparse-shared-memory-turni.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0437-shiftglue-vulkan-skip-sparse-shared-memory-turni/X360-0437-shiftglue-vulkan-skip-sparse-shared-memory-turni.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
