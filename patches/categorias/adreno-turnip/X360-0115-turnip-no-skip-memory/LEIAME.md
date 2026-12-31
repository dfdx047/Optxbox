# X360-0115 — Turnip no skip memory

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0115-turnip-no-skip-memory.patch](./X360-0115-turnip-no-skip-memory.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_resolve_debug`: DBZ3-Android: 1 = resolves sem trabalho na GPU (so para medir o custo)

**Notas técnicas presentes no código do patch:**
- 0115: resolve sem memoria permitido neste driver (nao no Turnip, salvo cvar).
- 0115: no Turnip o resolve sem memoria deixa a imagem errada (RP5, varredura 21/10): la a
- memoria do guest e sempre escrita, salvo swordman_skip_memory_turnip.

**Arquivos alterados (2):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); Drivers: Mesa Turnip

## Jogos

não documentado

## De onde veio

- **DarkSoulsAndroid**: `patches/0115-turnip-no-skip-memory.patch` (nº original `0115`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0115-turnip-no-skip-memory.patch` (nº original `0115`, commit `908db8d`, 2026-10-21)
- **Dragon-Burst**: `patches/0115-turnip-no-skip-memory.patch` (nº original `0115`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+35)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:996; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0081` (`bl-native-contour`) (+30 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0115-turnip-no-skip-memory/X360-0115-turnip-no-skip-memory.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0115-turnip-no-skip-memory/X360-0115-turnip-no-skip-memory.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0115`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_skip_memory_turnip`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
