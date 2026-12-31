# X360-0095 — Below 1x no present no composite

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0095-below-1x-no-present-no-composite.patch](./X360-0095-below-1x-no-present-no-composite.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0094: sem o passo 1 (imagem final direta) nem a composicao do brilho abaixo de 1x.
- Autoteste de 17/10 13:06 (Galaxy M54, Exynos 1380 / Mali-G68, 75%): a imagem de
- referencia saiu espremida numa faixa no topo da tela; com o passo 1 desligado ficou certa.
- A composicao ficou desligada por padrao no 0093 (imagem errada no S20 FE a 1x).

**Arquivos alterados (1):** `include/rex/graphics/vulkan/render_target_cache.h`

## Onde funcionou

GPUs: ARM Mali

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit

## De onde veio

- **DarkSoulsAndroid**: `patches/0094-below-1x-no-present-no-composite.patch` (nº original `0094`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0094-below-1x-no-present-no-composite.patch` (nº original `0094`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0094-below-1x-no-present-no-composite.patch` (nº original `0094`, commit `c7081a3`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+10)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:193; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0081` (`bl-native-contour`) (+5 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0095-below-1x-no-present-no-composite/X360-0095-below-1x-no-present-no-composite.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0095-below-1x-no-present-no-composite/X360-0095-below-1x-no-present-no-composite.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0094`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
