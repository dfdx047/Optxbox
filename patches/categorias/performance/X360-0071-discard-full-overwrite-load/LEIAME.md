# X360-0071 — Discard full overwrite load

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0071-discard-full-overwrite-load.patch](./X360-0071-discard-full-overwrite-load.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_async_skip_incomplete_frames`: When async shader compilation is enabled, skip presenting frames that used placeholder pipelines to avoid visible flashing

**Notas técnicas presentes no código do patch:**
- Dragon Burst (dbz3_discard_full_overwrite): o draw que vai abrir o passe sobrescreve a cor
- toda? Entao o passe nao carrega a cor (DONT_CARE) e a area de render fica no scissor.
- Passe aberto so na area do scissor (dbz3_discard): um draw que sai dela recomeca o passe.
- Dragon Burst (dbz3_discard_full_overwrite): so a cor 0, sem as outras.
- Transferencias desenham fora do scissor: nunca dentro de um passe limitado (dbz3_discard).

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx; Drivers: Mesa Turnip *(evidência: Dragon-Burst/docs/ESTADO.md#L216, DragonFury/CHANGELOG.md#L415, DragonFury/docs/ESTADO.md#L917)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: Dragon-Burst/docs/ESTADO.md#L216, DragonFury/CHANGELOG.md#L415, DragonFury/docs/ESTADO.md#L917)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0070-discard-full-overwrite-load.patch` (nº original `0070`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0070-discard-full-overwrite-load.patch` (nº original `0070`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0070-discard-full-overwrite-load.patch` (nº original `0070`, commit `1e3f30d`, 2026-10-16)
- **DragonFury**: `patches/0052-discard-full-overwrite-load.patch` (nº original `0052`, commit `f60f59d`, 2026-10-17)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0052-discard-full-overwrite-load.patch (12725 B): diff diferente (+90 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+27)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:91; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+22 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0071-discard-full-overwrite-load/X360-0071-discard-full-overwrite-load.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0071-discard-full-overwrite-load/X360-0071-discard-full-overwrite-load.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0070`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_discard_full_overwrite`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
