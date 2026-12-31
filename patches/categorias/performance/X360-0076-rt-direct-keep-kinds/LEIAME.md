# X360-0076 — Rt direct keep kinds

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0076-rt-direct-keep-kinds.patch](./X360-0076-rt-direct-keep-kinds.patch)

## O que corrige

**CVars definidas:** `dbz3_rt_keep_dd`, `dbz3_rt_keep_cd`, `dbz3_rt_keep_dc`, `dbz3_rt_keep_cc`

**Notas técnicas presentes no código do patch:**
- Dragon Burst (0075): no RP5 (16/10 21:08) fazer todas as transferencias muda 22% da imagem (o
- desfoque do fundo), como desligar o modo direto: alguma das saltadas faz falta. Estas quatro
- mantem so um tipo (origem -> destino), para o autoteste dizer qual.

**Arquivos alterados (1):** `src/graphics/pipeline/render_target/cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: Dragon-Burst/docs/ESTADO.md#L260, Dragon-Burst/docs/ESTADO.md#L266)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L260, Dragon-Burst/docs/ESTADO.md#L266)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0075-rt-direct-keep-kinds.patch` (nº original `0075`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0075-rt-direct-keep-kinds.patch` (nº original `0075`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0075-rt-direct-keep-kinds.patch` (nº original `0075`, commit `e4b0c59`, 2026-10-16)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0029, X360-0030, X360-0031, X360-0033, X360-0034 (+5)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/render_target/cache.cpp:76; erro: src/graphics/pipeline/render_target/cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0029` (`rt-direct-depth-resolve`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0031` (`rt-direct-transfer-log`), `X360-0033` (`rt-direct-elide-restores`), `X360-0034` (`hoist-uploads-restore-whitelist`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0047` (`restore-identity-check`), `X360-0048` (`effects-toggles-defaults`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0076-rt-direct-keep-kinds/X360-0076-rt-direct-keep-kinds.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0076-rt-direct-keep-kinds/X360-0076-rt-direct-keep-kinds.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0075`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_keep_dd`, `dbz3_rt_keep_cd`, `dbz3_rt_keep_dc`, `dbz3_rt_keep_cc`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
