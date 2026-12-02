# X360-0402 — Shiftglue fh4droid z driver preflight

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0402-shiftglue-fh4droid-z-driver-preflight.patch](./X360-0402-shiftglue-fh4droid-z-driver-preflight.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- The preflight process supplies its paths without initializing SDL.
- SDL attaches a thread to the JVM on its first JNI call with no name, and
- ART then renames it "Thread-N". The presenter's first paint runs on the GPU
- command decoder, so "GPU Commands" became "Thread-9" (POCO F7 Pro, 0.9.1)
- and android_thread_cores, which matches names, no longer found it. The

**Arquivos alterados (4):** `include/rex/ui/vulkan/android_gpu_driver.h`, `src/ui/vulkan/android_gpu_driver.cpp`, `src/ui/vulkan/vulkan_instance.cpp`, `thirdparty/libadrenotools/src/hook/hook_impl.cpp`

## Onde funcionou

Aparelhos: POCO F7; Drivers: Driver Vulkan do sistema

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-fh4droid-z-driver-preflight.patch` (sem numeração, commit `001eebc2`, 2026-11-21)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/ui/vulkan/android_gpu_driver.h: Arquivo ou diretório inexistente; erro: src/ui/vulkan/android_gpu_driver.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0402-shiftglue-fh4droid-z-driver-preflight/X360-0402-shiftglue-fh4droid-z-driver-preflight.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0402-shiftglue-fh4droid-z-driver-preflight/X360-0402-shiftglue-fh4droid-z-driver-preflight.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
