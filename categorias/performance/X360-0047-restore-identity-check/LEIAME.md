# X360-0047 — Restore identity check

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0047-restore-identity-check.patch](./X360-0047-restore-identity-check.patch)

## O que corrige

**CVars definidas:** `dbz3_rt_restore_identity_only`

**Notas técnicas presentes no código do patch:**
- dbz3_rt_restore_identity_only: alem do shader, os vertices tem de ser uma copia
- identidade de ecra inteiro (ver IssueDraw); sem isto os especiais ficavam pretos.
- Copia identidade: VS de passagem (posicao em pixeis + UV) com os 3 vertices de um
- retangulo de ecra inteiro (0,0)-(L,0)-(0,A) e UV (0,0)-(1,0)-(0,1), viewport desligado.
- Os efeitos dos especiais desenham o ecra por cima dele transformado (outros vertices ou

**Arquivos alterados (3):** `include/rex/graphics/pipeline/render_target/cache.h`, `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: ARM Mali *(evidência: DragonFury/docs/ESTADO.md#L790, DragonFury/docs/ESTADO.md#L799)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/ESTADO.md#L790, DragonFury/docs/ESTADO.md#L799)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0046-restore-identity-check.patch` (nº original `0046`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0046-restore-identity-check.patch` (nº original `0046`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0046-restore-identity-check.patch` (nº original `0046`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0046-restore-identity-check.patch` (nº original `0046`, commit `38e34a2`, 2026-10-14)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0046-restore-identity-check.patch (5961 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0029, X360-0030, X360-0033, X360-0034, X360-0039 (+18)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/render_target/cache.h:333; erro: include/rex/graphics/pipeline/render_target/cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0029` (`rt-direct-depth-resolve`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0033` (`rt-direct-elide-restores`), `X360-0034` (`hoist-uploads-restore-whitelist`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0031` (`rt-direct-transfer-log`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`) (+13 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0047-restore-identity-check/X360-0047-restore-identity-check.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0047-restore-identity-check/X360-0047-restore-identity-check.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0046`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_restore_identity_only`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
