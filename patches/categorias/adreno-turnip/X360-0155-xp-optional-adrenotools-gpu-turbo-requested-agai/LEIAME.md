# X360-0155 — Xp optional adrenotools gpu turbo requested again aft

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0155-xp-optional-adrenotools-gpu-turbo-requested-agai.patch](./X360-0155-xp-optional-adrenotools-gpu-turbo-requested-agai.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_log_debug_messages`: Log Vulkan debug messages

**Notas técnicas presentes no código do patch:**
- adrenotools_turbo / adrenotools_turbo_reassert_seconds (Android with libadrenotools): requests
- the KGSL GPU power control state when due - at the first call, after a pause and periodically.
- To be called once per frame.
- adrenotools_turbo: the KGSL power control state, again after a pause and periodically
- (XenDroid Plus 3e1766c15).

**Arquivos alterados (3):** `include/rex/ui/vulkan/instance.h`, `src/graphics/vulkan/command_processor.cpp`, `src/ui/vulkan/vulkan_instance.cpp`

## Onde funcionou

Drivers: Driver Qualcomm do sistema, KGSL (Adreno)

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0155-xp-optional-adrenotools-gpu-turbo-requested-again-aft.patch` (nº original `0155`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0155-xp-optional-adrenotools-gpu-turbo-requested-again-aft.patch` (nº original `0155`, commit `16c252e`, 2026-10-21)
- **Dragon-Burst**: `patches/0155-xp-optional-adrenotools-gpu-turbo-requested-again-aft.patch` (nº original `0155`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+59)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:3511; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+54 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0155-xp-optional-adrenotools-gpu-turbo-requested-agai/X360-0155-xp-optional-adrenotools-gpu-turbo-requested-agai.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0155-xp-optional-adrenotools-gpu-turbo-requested-agai/X360-0155-xp-optional-adrenotools-gpu-turbo-requested-agai.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0155`).

## Como verificar

Verificar a presença e o efeito das CVars: `adrenotools_turbo`, `adrenotools_turbo_reassert_seconds`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
