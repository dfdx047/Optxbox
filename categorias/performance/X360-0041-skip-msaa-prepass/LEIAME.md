# X360-0041 — Skip msaa prepass

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0041-skip-msaa-prepass.patch](./X360-0041-skip-msaa-prepass.patch)

## O que corrige

**CVars definidas:** `dbz3_skip_msaa_prepass`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (dbz3_skip_msaa_prepass): no inicio de cada frame o Budokai 3 desenha
- cor e profundidade num render target 4x MSAA com pitch 640 (o mesmo EDRAM que o ecra
- 1x 1280) a partir do frame anterior, e o render target cache transfere isso para a
- imagem 1x. Com render targets diretos a imagem 1x ja guarda o frame anterior, por isso
- este pre-passo (e a transferencia 4x -> 1x) pode ser saltado: no Mali custam ~17 ms.

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: ARM Mali; Drivers: Mesa Turnip *(evidência: DragonFury/CHANGELOG.md#L156, DragonFury/docs/ESTADO.md#L722, DragonFury/docs/ESTADO.md#L727)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L156, DragonFury/docs/ESTADO.md#L722, DragonFury/docs/ESTADO.md#L727)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0040-skip-msaa-prepass.patch` (nº original `0040`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0040-skip-msaa-prepass.patch` (nº original `0040`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0040-skip-msaa-prepass.patch` (nº original `0040`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0040-skip-msaa-prepass.patch` (nº original `0040`, commit `537175e`, 2026-10-14)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0040-skip-msaa-prepass.patch (1835 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+9)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:76; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+4 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0041-skip-msaa-prepass/X360-0041-skip-msaa-prepass.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0041-skip-msaa-prepass/X360-0041-skip-msaa-prepass.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0040`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_skip_msaa_prepass`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
