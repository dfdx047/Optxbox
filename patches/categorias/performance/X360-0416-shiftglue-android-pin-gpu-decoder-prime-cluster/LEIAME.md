# X360-0416 — perf(android): pin the gpu command decoder to the prime

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0416-shiftglue-android-pin-gpu-decoder-prime-cluster.patch](./X360-0416-shiftglue-android-pin-gpu-decoder-prime-cluster.patch)

## O que corrige

**Resumo documentado no patch:** perf(android): pin the gpu command decoder to the prime


> cluster
> 
> Add android_thread_cores (default auto, hot-reloadable), which pins
> threads to cores by thread-name prefix. auto puts the GPU command
> decoder on the fastest cores when two or more of them form their own
> cluster (Snapdragon 8 Elite cores 6-7) and leaves other devices alone.
> Left to the scheduler the decoder spent whole stretches on the slower
> cores: on the Astra at the 60 fps limit, frames over 17.5 ms fell from
> about 25 % to 2 % and decoder CPU from 16.2 to 10.2 ms a frame pinned,
> with GPU time unchanged.
> 
> Tests: two in-run A/Bs on the Astra; Android build
>  src/core/threading_posix.cpp | 190 +++++++++++++++++++++++++++++++++++
>  1 file changed, 190 insertions(+)

**CVars definidas:** `android_thread_cores`

**Arquivos alterados (1):** `src/core/threading_posix.cpp`

## Onde funcionou

Aparelhos: nubia NP05J / RedMagic Astra (SD8 Elite / Adreno 830); GPUs: Snapdragon 8 Elite *(evidência: RoadToHorizons/docs/ANDROID.md#L80, RoadToHorizons/docs/MALI_BACKLOG.md#L83, RoadToHorizons/docs/NEAR_NATIVE_RESEARCH.md#L696)*

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 27161d55c0)` (sem numeração, commit `27161d55c0`, Tue, 13 Oct 2026 19:56:58 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/core/threading_posix.cpp:53; erro: src/core/threading_posix.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0416-shiftglue-android-pin-gpu-decoder-prime-cluster/X360-0416-shiftglue-android-pin-gpu-decoder-prime-cluster.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0416-shiftglue-android-pin-gpu-decoder-prime-cluster/X360-0416-shiftglue-android-pin-gpu-decoder-prime-cluster.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `android_thread_cores`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
