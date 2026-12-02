# X360-0030 — Rt direct keep msaa clear transfer

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0030-rt-direct-keep-msaa-clear-transfer.patch](./X360-0030-rt-direct-keep-msaa-clear-transfer.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- MSAA, formato) tem a sua imagem no host; as copias entre imagens quando o jogo muda de
- configuracao sobre a mesma zona do EDRAM (as "transferencias de propriedade" do Xenia,
- 8-9 ms por frame num Adreno 650) ficam reduzidas as que levam uma limpeza feita com
- outra contagem de amostras (ver Dbz3DirectAllowsTransfer). As limpezas por resolve
- DBZ3-Android (dbz3_rt_direct): das transferencias entre imagens do host so ficam as que

**Arquivos alterados (2):** `include/rex/graphics/pipeline/render_target/cache.h`, `src/graphics/pipeline/render_target/cache.cpp`

## Onde funcionou

GPUs: Adreno 650 *(evidência: DragonFury/docs/ESTADO.md#L554)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DragonFury/docs/ESTADO.md#L554)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0029-rt-direct-keep-msaa-clear-transfer.patch` (nº original `0029`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0029-rt-direct-keep-msaa-clear-transfer.patch` (nº original `0029`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0029-rt-direct-keep-msaa-clear-transfer.patch` (nº original `0029`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0029-rt-direct-keep-msaa-clear-transfer.patch` (nº original `0029`, commit `cefc105`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0029-rt-direct-keep-msaa-clear-transfer.patch (5933 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0029`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/render_target/cache.h:314; erro: include/rex/graphics/pipeline/render_target/cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0029` (`rt-direct-depth-resolve`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0030-rt-direct-keep-msaa-clear-transfer/X360-0030-rt-direct-keep-msaa-clear-transfer.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0030-rt-direct-keep-msaa-clear-transfer/X360-0030-rt-direct-keep-msaa-clear-transfer.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0029`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
