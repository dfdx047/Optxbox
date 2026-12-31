# X360-0420 — fix(android): load imported qualcomm drivers under unique

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0420-shiftglue-android-qualcomm-drivers-unique-soname.patch](./X360-0420-shiftglue-android-qualcomm-drivers-unique-soname.patch)

## O que corrige

**Resumo documentado no patch:** fix(android): load imported qualcomm drivers under unique


> sonames
> 
> Qualcomm driver packages ship vulkan.adreno.so, libgsl.so and their
> other libraries under the system driver's sonames. The system driver is
> already loaded when the game opens Vulkan, so the linker returned the
> loaded libraries and every imported Qualcomm package silently ran the
> system driver. The loader now gives each library in a copied package a
> same-length soname no other package library uses, patches the DT_SONAME
> and DT_NEEDED strings that name them and renames the files.
> 
> Tests: Android build; on the Adreno 830 the stock Qualcomm 800.51 and
> 842.8 packages now report driver versions 0x80320033 and 0x8034A008
> instead of the system's 0x80320028; Turnip still loads
>  src/ui/vul...

**Arquivos alterados (1):** `src/ui/vulkan/android_gpu_driver.cpp`

## Onde funcionou

GPUs: Adreno 830; Drivers: Mesa Turnip, Driver Qualcomm (v800/v842), Driver Vulkan do sistema

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 2758038295)` (sem numeração, commit `2758038295`, Sun, 11 Oct 2026 14:54:40 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/ui/vulkan/android_gpu_driver.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0420-shiftglue-android-qualcomm-drivers-unique-soname/X360-0420-shiftglue-android-qualcomm-drivers-unique-soname.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0420-shiftglue-android-qualcomm-drivers-unique-soname/X360-0420-shiftglue-android-qualcomm-drivers-unique-soname.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
