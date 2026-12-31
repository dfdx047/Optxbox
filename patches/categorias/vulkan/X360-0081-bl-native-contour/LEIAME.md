# X360-0081 — Bl native contour

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0081-bl-native-contour.patch](./X360-0081-bl-native-contour.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_skip_null_draws`: Salta draws que nao escrevem nada (sem cor, sem profundidade/stencil, sem memexport, fora de consultas de oclusao): os 24 pontos de cada frame do BL

**Notas técnicas presentes no código do patch:**
- Dragon Burst: render nativo, passo 3b (0080, dbz3_bl_native_contour) - a mascara do
- contorno dos lutadores (PS ABBFE80C449D5F12) por compute em vez do quad de ecra inteiro.
- true: tudo pronto, o draw pode ser saltado (o resolve seguinte e feito por compute).
- false: o draw segue normal (e o resolve seguinte ensina o destino); o motivo vai para o
- log ("contorno ainda nao (N)").

**Arquivos alterados (5):** `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650), Anbernic RG Cube (Mali-G57); GPUs: ARM Mali; Drivers: Mesa Turnip, Driver Qualcomm do sistema *(evidência: Dragon-Burst/docs/ESTADO.md#L319, Dragon-Burst/docs/ESTADO.md#L329)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L319, Dragon-Burst/docs/ESTADO.md#L329)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0080-bl-native-contour.patch` (nº original `0080`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0080-bl-native-contour.patch` (nº original `0080`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0080-bl-native-contour.patch` (nº original `0080`, commit `b021790`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+47)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:172; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0050` (`vulkan-texture-replacement`) (+42 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0081-bl-native-contour/X360-0081-bl-native-contour.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0081-bl-native-contour/X360-0081-bl-native-contour.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0080`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_bl_native_contour`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
