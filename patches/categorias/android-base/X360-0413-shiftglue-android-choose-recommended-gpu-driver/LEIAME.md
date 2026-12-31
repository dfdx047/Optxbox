# X360-0413 — feat(android): choose the recommended gpu driver by default

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0413-shiftglue-android-choose-recommended-gpu-driver.patch](./X360-0413-shiftglue-android-choose-recommended-gpu-driver.patch)

## O que corrige

**Resumo documentado no patch:** feat(android): choose the recommended gpu driver by default


> android_gpu_driver now defaults to "auto", which loads the driver named
> by REX_ANDROID_RECOMMENDED_DRIVER (set by the game's activity from the
> Adreno model) and falls back to the system driver when none is
> recommended or its folder is missing. Expose the loaded driver's name
> for the settings page, and a helper to call a no-argument method on the
> Android activity through JNI (the zip import picker).
> 
> Tests: Thor (Adreno 740) auto loads turnip-gen8-v37; Astra (Adreno 830)
> auto keeps the system driver; Windows preview build
>  include/rex/ui/vulkan/android_gpu_driver.h | 12 ++++++-
>  src/ui/vulkan/android_gpu_driver.cpp       | 42 ++++++++++++++++++++--
>  2 files changed, 50 insertions(+), 4 del...

**CVars definidas:** `android_gpu_driver`

**Arquivos alterados (2):** `include/rex/ui/vulkan/android_gpu_driver.h`, `src/ui/vulkan/android_gpu_driver.cpp`

## Onde funcionou

Aparelhos: AYN Thor (SD8 Gen 2 / Adreno 740), nubia NP05J / RedMagic Astra (SD8 Elite / Adreno 830); GPUs: Adreno 740, Adreno 830; Drivers: Mesa Turnip Gen8 V37, Mesa Turnip, Driver Vulkan do sistema *(evidência: RoadToHorizons/docs/ANDROID.md#L39, RoadToHorizons/docs/ANDROID_60FPS_BACKLOG.md#L45, RoadToHorizons/docs/ANDROID_ODIN_BACKLOG.md#L267)*

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 77b873d2c0)` (sem numeração, commit `77b873d2c0`, Thu, 8 Oct 2026 15:43:09 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/ui/vulkan/android_gpu_driver.h: Arquivo ou diretório inexistente; erro: src/ui/vulkan/android_gpu_driver.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0413-shiftglue-android-choose-recommended-gpu-driver/X360-0413-shiftglue-android-choose-recommended-gpu-driver.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0413-shiftglue-android-choose-recommended-gpu-driver/X360-0413-shiftglue-android-choose-recommended-gpu-driver.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `android_gpu_driver`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
