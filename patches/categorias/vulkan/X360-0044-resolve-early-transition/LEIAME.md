# X360-0044 — Resolve early transition

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0044-resolve-early-transition.patch](./X360-0044-resolve-early-transition.patch)

## O que corrige

**CVars definidas:** `dbz3_resolve_early_transition`

**Notas técnicas presentes no código do patch:**
- Classificacao pelo destino da primeira barreira de imagem (diagnostico).
- A textura resolvida vai ser amostrada mais a frente no frame, normalmente com um passe
- ja aberto: se a transicao para leitura ficasse para o draw que a usa, a barreira fechava
- esse passe (no Mali ~25 fins de passe por frame, cada um com carga + gravacao dos tiles).
- O resolve corre fora de passes, por isso a transicao faz-se ja aqui.

**Arquivos alterados (2):** `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: DragonFury/docs/ESTADO.md#L739, DragonFury/docs/ESTADO.md#L753)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/ESTADO.md#L739, DragonFury/docs/ESTADO.md#L753)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0043-resolve-early-transition.patch` (nº original `0043`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0043-resolve-early-transition.patch` (nº original `0043`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0043-resolve-early-transition.patch` (nº original `0043`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0043-resolve-early-transition.patch` (nº original `0043`, commit `d6aca4c`, 2026-10-14)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0043-resolve-early-transition.patch (3984 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+17)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:3496; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+12 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0044-resolve-early-transition/X360-0044-resolve-early-transition.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0044-resolve-early-transition/X360-0044-resolve-early-transition.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0043`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_resolve_early_transition`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
