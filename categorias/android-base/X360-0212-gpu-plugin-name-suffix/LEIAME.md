# X360-0212 — the GPU plugin name carries the native set's suffix

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0212-gpu-plugin-name-suffix.patch](./X360-0212-gpu-plugin-name-suffix.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0197: the GPU plugin name carries the native set's suffix


> Dragon Burst 0197: the GPU plugin name carries the native set's suffix
> 
> The APK carries two sets of the native libraries: ARMv8.2 (LSE atomics inline) and ARMv8.0 for CPUs without LSE
> (Snapdragon 665 and others), whose libraries end in "_v80" (librexruntime_v80.so, librexgpu-xenos_v80.so). The
> runtime of each set loads the GPU plugin of the same set: REX_GPU_PLUGIN_SUFFIX, defined by the app's CMake on
> rexruntime ("" when not defined).

**Arquivos alterados (1):** `src/system/gpu_plugin_loader.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/0197-gpu-plugin-name-suffix.patch` (nº original `0197`, commit `84f9ca3`, 2026-11-10)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0212-gpu-plugin-name-suffix/X360-0212-gpu-plugin-name-suffix.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0212-gpu-plugin-name-suffix/X360-0212-gpu-plugin-name-suffix.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
