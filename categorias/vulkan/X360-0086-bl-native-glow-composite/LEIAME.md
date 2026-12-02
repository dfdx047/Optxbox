# X360-0086 — Bl native glow composite

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0086-bl-native-glow-composite.patch](./X360-0086-bl-native-glow-composite.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_skip_null_draws`: Salta draws que nao escrevem nada (sem cor, sem profundidade/stencil, sem memexport, fora de consultas de oclusao): os 24 pontos de cada frame do BL

**Notas técnicas presentes no código do patch:**
- Composicao do brilho: tf0 = cena 1280x720 (ponto), tf1 = brilho 640x360 (bilinear);
- alvo 1280x720, UV 0,5..1280,5 x 0,5..720,5 (VS 36FB87, o do quad do passo 2).
- composicao do brilho (VS 36FB87D39CDD870F, PS F59256F3F90DE9FF, alvo 1280x720):
- oC0 = tf1 * c0.x + tf0 * c0.w (c0 = (8, 0, 0, 1)), tf0 = a cena 0DE59000 (ponto, o texel do
- pixel), tf1 = o brilho 100F9000 (640x360, bilinear, borda = aresta) em ((x + 0,5) / 2 - 0,5):

**Arquivos alterados (3):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: Dragon-Burst/docs/ESTADO.md#L162, Dragon-Burst/docs/ESTADO.md#L655, Dragon-Burst/docs/ESTADO.md#L656)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L162, Dragon-Burst/docs/ESTADO.md#L655, Dragon-Burst/docs/ESTADO.md#L656)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0085-bl-native-glow-composite.patch` (nº original `0085`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0085-bl-native-glow-composite.patch` (nº original `0085`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0085-bl-native-glow-composite.patch` (nº original `0085`, commit `40a2d60`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+49)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:200; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0081` (`bl-native-contour`) (+44 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0086-bl-native-glow-composite/X360-0086-bl-native-glow-composite.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0086-bl-native-glow-composite/X360-0086-bl-native-glow-composite.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0085`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_bl_native_glow_composite`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
