# X360-0110 — Rtt float depth and f32

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0110-rtt-float-depth-and-f32.patch](./X360-0110-rtt-float-depth-and-f32.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_resolve_debug`: DBZ3-Android: 1 = resolves sem trabalho na GPU (so para medir o custo)

**Notas técnicas presentes no código do patch:**
- 0110 (MGR): cor k_32_FLOAT -> texturas k_32_FLOAT sem passar pela memoria.
- 0110: render target k_32_FLOAT (R32_SFLOAT no host) -> buffer linear de floats.
- 0110 (MGR): cor k_32_FLOAT -> textura k_32_FLOAT (ex. profundidade linear 1280x720).
- 0110 (MGR): resolve de cor k_32_FLOAT para as texturas k_32_FLOAT ja existentes no destino,
- sem passar pela memoria do guest: compute -> buffer linear -> copia para a imagem (as

**Arquivos alterados (3):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0110-rtt-float-depth-and-f32.patch` (nº original `0110`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0110-rtt-float-depth-and-f32.patch` (nº original `0110`, commit `09fa306`, 2026-10-20)
- **Dragon-Burst**: `patches/0110-rtt-float-depth-and-f32.patch` (nº original `0110`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+39)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:996; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0081` (`bl-native-contour`) (+34 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0110-rtt-float-depth-and-f32/X360-0110-rtt-float-depth-and-f32.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0110-rtt-float-depth-and-f32/X360-0110-rtt-float-depth-and-f32.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0110`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_rtt_float`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
