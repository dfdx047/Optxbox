# X360-0033 — Rt direct elide restores

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0033-rt-direct-elide-restores.patch](./X360-0033-rt-direct-elide-restores.patch)

## O que corrige

**CVars definidas:** `dbz3_rt_elide_restores`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (dbz3_rt_direct): eliminacao de resolves + restauros redundantes.
- O Budokai 3, por lutador, copia a cor e a profundidade do ecra para texturas, desenha
- a silhueta noutro render target e volta a desenhar essas texturas por cima do ecra
- (restauro). No modo direto o render target do ecra nao e tocado entretanto, por isso o
- restauro nao muda nada e a copia so serviu para ele. O que se faz:

**Arquivos alterados (4):** `include/rex/graphics/pipeline/render_target/cache.h`, `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: Dragon-Burst/docs/ESTADO.md#L376, DragonFury/docs/ESTADO.md#L582, DragonFury/docs/ESTADO.md#L615)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: Dragon-Burst/docs/ESTADO.md#L376, DragonFury/docs/ESTADO.md#L582, DragonFury/docs/ESTADO.md#L615)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0032-rt-direct-elide-restores.patch` (nº original `0032`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0032-rt-direct-elide-restores.patch` (nº original `0032`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0032-rt-direct-elide-restores.patch` (nº original `0032`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0032-rt-direct-elide-restores.patch` (nº original `0032`, commit `a57ec35`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0032-rt-direct-elide-restores.patch (13181 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0029, X360-0030, X360-0031, X360-0001, X360-0011 (+13)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/render_target/cache.h:315; erro: include/rex/graphics/pipeline/render_target/cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0029` (`rt-direct-depth-resolve`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0031` (`rt-direct-transfer-log`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`) (+8 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0033-rt-direct-elide-restores/X360-0033-rt-direct-elide-restores.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0033-rt-direct-elide-restores/X360-0033-rt-direct-elide-restores.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0032`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_elide_restores`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
