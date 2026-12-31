# X360-0412 — feat(ui): load custom vulkan drivers and gpu turbo through

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0412-shiftglue-android-adrenotools-custom-vulkan-gpu.patch](./X360-0412-shiftglue-android-adrenotools-custom-vulkan-gpu.patch)

## O que corrige

**Resumo documentado no patch:** feat(ui): load custom vulkan drivers and gpu turbo through


> adrenotools
> 
> libadrenotools (BSD-2) becomes a submodule, built on Android. With
> android_gpu_driver the runtime copies a driver package (Mesa Turnip, as
> emulators ship it: meta.json and the .so) from REX_ANDROID_DRIVERS_DIR
> into internal storage and opens it in place of the system libvulkan,
> falling back to the system driver on any failure;
> android_gpu_driver_env passes settings such as TU_DEBUG to it.
> android_gpu_turbo holds the Adreno GPU at its highest clocks while the
> app is shown. DynamicLibrary can adopt a handle opened elsewhere.
> 
> Tests: android-arm64 and win-amd64 builds; on a Snapdragon 8 Elite the
> race route runs with turbo
>  include/rex/platform/dynlib.h              |   5 +
>  inc...

**CVars definidas:** `android_gpu_driver`, `android_gpu_driver_env`, `android_gpu_turbo`

**Arquivos alterados (7):** `include/rex/platform/dynlib.h`, `include/rex/ui/vulkan/android_gpu_driver.h`, `src/ui/CMakeLists.txt`, `src/ui/rex_app.cpp`, `src/ui/vulkan/android_gpu_driver.cpp`, `src/ui/vulkan/vulkan_instance.cpp`, `thirdparty/CMakeLists.txt`

## Onde funcionou

GPUs: Adreno 740, Snapdragon 8 Elite; Drivers: Mesa Turnip Gen8 V37, Mesa Turnip, Driver Vulkan do sistema *(evidência: RoadToHorizons/docs/ANDROID.md#L39, RoadToHorizons/docs/ANDROID_60FPS_BACKLOG.md#L45, RoadToHorizons/docs/ANDROID_ODIN_BACKLOG.md#L208)*

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit bc28642793)` (sem numeração, commit `bc28642793`, Thu, 1 Oct 2026 14:08:37 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/ui/CMakeLists.txt:157; erro: src/ui/CMakeLists.txt: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0412-shiftglue-android-adrenotools-custom-vulkan-gpu/X360-0412-shiftglue-android-adrenotools-custom-vulkan-gpu.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0412-shiftglue-android-adrenotools-custom-vulkan-gpu/X360-0412-shiftglue-android-adrenotools-custom-vulkan-gpu.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `android_gpu_driver`, `android_gpu_driver_env`, `android_gpu_turbo`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
