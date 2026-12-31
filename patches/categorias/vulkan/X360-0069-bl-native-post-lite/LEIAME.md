# X360-0069 — Bl native post lite

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0069-bl-native-post-lite.patch](./X360-0069-bl-native-post-lite.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_async_skip_incomplete_frames`: When async shader compilation is enabled, skip presenting frames that used placeholder pipelines to avoid visible flashing

**Notas técnicas presentes no código do patch:**
- Dragon Burst: render nativo, passo 3 (definido em render_target_cache.cpp).
- Passo 3: o presenter le a imagem final (conta como leitura) e nada fica pendente.
- Dragon Burst (dbz3_skip_null_draws): sem cor (mascara 0 ou PS sem saida), sem
- profundidade nem stencil e sem memexport, o draw nao muda nada - salvo numa consulta de
- oclusao, onde as amostras contam.

**Arquivos alterados (2):** `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L212, Dragon-Burst/docs/ESTADO.md#L603, Dragon-Burst/docs/ESTADO.md#L609)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0068-bl-native-post-lite.patch` (nº original `0068`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0068-bl-native-post-lite.patch` (nº original `0068`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0068-bl-native-post-lite.patch` (nº original `0068`, commit `6450660`, 2026-10-16)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+36)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:75; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+31 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0069-bl-native-post-lite/X360-0069-bl-native-post-lite.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0069-bl-native-post-lite/X360-0069-bl-native-post-lite.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0068`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_skip_null_draws`, `dbz3_resolve_dedupe`, `dbz3_bl_native_post_lite`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
