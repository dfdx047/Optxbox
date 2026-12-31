# X360-0120 — Xendroid plus turnip fixes

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0120-xendroid-plus-turnip-fixes.patch](./X360-0120-xendroid-plus-turnip-fixes.patch)

## O que corrige

**CVars definidas:** `swordman_mul_zero_on_bits`

**Notas técnicas presentes no código do patch:**
- SwordMan 0120: teste de zero da multiplicacao nos bits (ver swordman_mul_zero_on_bits).
- Igual a min(|a|, |b|) == 0 com operandos ja absolutos, mas nos bits (UMin + IEqual).
- SwordMan 0120 (XenDroid Plus spirv_multiply_zero_test_on_bits): o Mesa junta
- min(|a|, |b|) == 0 ? 0 : a * b em nir_op_fmulz / fmadz, que o compilador ir3 do Turnip nao
- implementa (aborta a compilacao do shader: o draw desaparece). Com os operandos ja absolutos,

**Arquivos alterados (5):** `include/rex/graphics/pipeline/shader/spirv_translator.h`, `src/graphics/pipeline/shader/spirv_translator_alu.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Drivers: Mesa Turnip *(evidência: ProjectSwordMan/CREDITS.md#L16)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/CREDITS.md#L16)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0120-xendroid-plus-turnip-fixes.patch` (nº original `0120`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0120-xendroid-plus-turnip-fixes.patch` (nº original `0120`, commit `4286fbb`, 2026-10-21)
- **Dragon-Burst**: `patches/0120-xendroid-plus-turnip-fixes.patch` (nº original `0120`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0027, X360-0036, X360-0064, X360-0090, X360-0001 (+71)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/shader/spirv_translator.h:392; erro: include/rex/graphics/pipeline/shader/spirv_translator.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0027` (`std140-system-constants`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0064` (`ignore-fetch-lod-bias-diagnostic`), `X360-0090` (`vulkan-below-1x`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`) (+66 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0120-xendroid-plus-turnip-fixes/X360-0120-xendroid-plus-turnip-fixes.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0120-xendroid-plus-turnip-fixes/X360-0120-xendroid-plus-turnip-fixes.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0120`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_mul_zero_on_bits`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
