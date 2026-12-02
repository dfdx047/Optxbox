# X360-0084 — Bl native downsample

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0084-bl-native-downsample.patch](./X360-0084-bl-native-downsample.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_skip_null_draws`: Salta draws que nao escrevem nada (sem cor, sem profundidade/stencil, sem memexport, fora de consultas de oclusao): os 24 pontos de cada frame do BL

**Notas técnicas presentes no código do patch:**
- Dragon Burst: render nativo, passo 3b (0083+) - os passes seguintes da cadeia do brilho
- do contorno por compute, com o mesmo esquema do 0080 (o quad e saltado, o resolve que o
- fecha e feito por um compute que escreve a(s) textura(s) do destino aprendido).
- Como Dbz3NativeContourBegin: true = o draw pode ser saltado.
- Para cada draw que chega ao reconhecimento (antes dele) e no fim de cada draw feito.

**Arquivos alterados (3):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L631, Dragon-Burst/docs/ESTADO.md#L638)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0083-bl-native-downsample.patch` (nº original `0083`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0083-bl-native-downsample.patch` (nº original `0083`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0083-bl-native-downsample.patch` (nº original `0083`, commit `442e234`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+47)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:194; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0081` (`bl-native-contour`) (+42 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0084-bl-native-downsample/X360-0084-bl-native-downsample.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0084-bl-native-downsample/X360-0084-bl-native-downsample.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0083`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_bl_native_downsample`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
