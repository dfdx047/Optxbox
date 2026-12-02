# X360-0215 — Rt direct switches driver cache

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0215-rt-direct-switches-driver-cache.patch](./X360-0215-rt-direct-switches-driver-cache.patch)

## O que corrige

**CVars definidas:** `dbz3_rt_direct_drop_transfers`, `dbz3_rt_direct_clear_siblings`, `dbz3_rt_keep_dd`, `dbz3_rt_keep_cd`, `dbz3_rt_keep_dc`, `dbz3_rt_dc_base0_to_pitch13`, `dbz3_rt_dc_base0_to_pitch16`, `dbz3_rt_dc_other`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (Dragon Burst 0073/0075/0076/0078): as partes do modo direto que nao tinham
- interruptor proprio, para o autoteste separar qual muda a imagem. No Burst Limit o modo
- direto fazia sumir um lutador no Mali e o desfoque do fundo precisava das transferencias
- profundidade -> cor. No Budokai 3 os valores por omissao sao os de antes (todas as
- transferencias saltadas): o autoteste diz se alguma faz falta.

**Arquivos alterados (2):** `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

GPUs: Adreno 6xx, ARM Mali; Drivers: Mesa Turnip, Driver Qualcomm do sistema *(evidência: DragonFury/CHANGELOG.md#L417, DragonFury/CHANGELOG.md#L418, DragonFury/docs/ESTADO.md#L920)*

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L417, DragonFury/CHANGELOG.md#L418, DragonFury/docs/ESTADO.md#L920)*

## De onde veio

- **DragonFury**: `patches/0053-rt-direct-switches-driver-cache.patch` (nº original `0053`, commit `f60f59d`, 2026-10-17)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/render_target/cache.cpp:53; erro: src/graphics/pipeline/render_target/cache.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0215-rt-direct-switches-driver-cache/X360-0215-rt-direct-switches-driver-cache.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_direct_drop_transfers`, `dbz3_rt_direct_clear_siblings`, `dbz3_rt_keep_dd`, `dbz3_rt_keep_cd`, `dbz3_rt_keep_dc`, `dbz3_rt_dc_base0_to_pitch13`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
