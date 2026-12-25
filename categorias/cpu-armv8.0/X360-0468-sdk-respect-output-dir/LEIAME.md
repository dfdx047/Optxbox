# X360-0468 — SDK CMake: respeitar REXGLUE_OUTPUT_DIR para isolar libs estáticas ARMv8.2 e ARMv8.0

- **Categoria:** `cpu-armv8.0` (Compatibilidade ARMv8.0-a, LSE, FTZ e otimizações de CPU)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0468-sdk-respect-output-dir.patch](./X360-0468-sdk-respect-output-dir.patch)

## O que corrige

**CVars / flags:** nenhuma (variável CMake `REXGLUE_OUTPUT_DIR`)

O `CMakeLists.txt` do `rexglue-sdk` sobrescrevia incondicionalmente `CMAKE_RUNTIME/LIBRARY/ARCHIVE_OUTPUT_DIRECTORY` para `${REXGLUE_ROOT}/out/${REX_PLATFORM}`, ignorando `REXGLUE_OUTPUT_DIR`. Em APKs universais que compilam ARMv8.2 e ARMv8.0 no mesmo projeto, bibliotecas estáticas ARMv8.2 (`libspdlog.a`, `liblibavutil.a`, etc.) eram linkadas dentro da `librexruntime_v80.so`, vazando 170+ instruções LSE inline (`cas`, `ldadd`, `swp`) e causando `SIGILL` imediato em CPUs ARMv8.0 (Snapdragon 665/685, Exynos 9611).

O patch faz o SDK respeitar `REXGLUE_OUTPUT_DIR` quando definido, isolando completamente `.a` e `.so` entre os dois builds.

**Arquivos alterados:** `CMakeLists.txt`

## Onde funcionou

Xiaomi Mi A3 (SD665 / Adreno 610, ARMv8.0 sem LSE) *(evidência: Dragon-Burst/CHANGELOG.md v0.2.3, commit e53d5ca — auditoria llvm-objdump confirmou 0 instruções LSE inline em librexruntime_v80.so, librexgpu-xenos_v80.so e libgame.so)*

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/0199-sdk-respect-output-dir.patch` (nº original `0199`, commit `e53d5ca`, 2026-12-25; contagem do cabeçalho de hunk ajustada para `git apply --check` limpo)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma (aplica de forma independente sobre `465f9ef`). Combinar com `REXGLUE_OUTPUT_DIR` dedicado no `build.gradle.kts` / CMake do build ARMv8.0.

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/cpu-armv8.0/X360-0468-sdk-respect-output-dir/X360-0468-sdk-respect-output-dir.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/cpu-armv8.0/X360-0468-sdk-respect-output-dir/X360-0468-sdk-respect-output-dir.patch
```

## Como verificar

Compilar o build ARMv8.0 passando `-DREXGLUE_OUTPUT_DIR=<pasta-v80>` e auditar `librexruntime_v80.so`, `librexgpu-xenos_v80.so` e `libgame.so` com `llvm-objdump -d` confirmando 0 instruções LSE inline fora dos helpers `__aarch64_*` de `-moutline-atomics`; validar boot em hardware ARMv8.0 (ex.: Xiaomi Mi A3).

## Status

`validado`

## Riscos

Nenhum quando `REXGLUE_OUTPUT_DIR` não está definido (mantém o diretório padrão `${REXGLUE_ROOT}/out/${REX_PLATFORM}`).
