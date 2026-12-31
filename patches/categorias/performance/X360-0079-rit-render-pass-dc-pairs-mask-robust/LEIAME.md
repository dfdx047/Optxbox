# X360-0079 — Rit render pass dc pairs mask robust

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0079-rit-render-pass-dc-pairs-mask-robust.patch](./X360-0079-rit-render-pass-dc-pairs-mask-robust.patch)

## O que corrige

**CVars definidas:** `dbz3_rt_dc_base0_to_pitch13`, `dbz3_rt_dc_base0_to_pitch16`, `dbz3_rt_dc_other`

**Notas técnicas presentes no código do patch:**
- Passo 4 sem dynamic rendering (driver da Qualcomm do RP5, Vulkan 1.1, 0078): render pass e
- framebuffer para desenhar na vista da textura. O framebuffer e destruido quando a submissao
- que o usou terminar (a vista pode morrer com a textura).
- 0078: dos pares profundidade -> cor (todos ligados por omissao), qual faz falta ao desfoque?
- O autoteste desliga um de cada vez; os que nao mudarem a imagem podem ficar desligados (cada

**Arquivos alterados (5):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/ui/vulkan/vulkan_device.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: ARM Mali; Drivers: Mesa Turnip, Driver Qualcomm do sistema *(evidência: Dragon-Burst/docs/ESTADO.md#L307, Dragon-Burst/docs/ESTADO.md#L310, Dragon-Burst/docs/ESTADO.md#L316)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L307, Dragon-Burst/docs/ESTADO.md#L310, Dragon-Burst/docs/ESTADO.md#L316)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0078-rit-render-pass-dc-pairs-mask-robust.patch` (nº original `0078`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0078-rit-render-pass-dc-pairs-mask-robust.patch` (nº original `0078`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0078-rit-render-pass-dc-pairs-mask-robust.patch` (nº original `0078`, commit `aa04d96`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+48)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:194; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0031` (`rt-direct-transfer-log`) (+43 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0079-rit-render-pass-dc-pairs-mask-robust/X360-0079-rit-render-pass-dc-pairs-mask-robust.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0079-rit-render-pass-dc-pairs-mask-robust/X360-0079-rit-render-pass-dc-pairs-mask-robust.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0078`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_dc_base0_to_pitch13`, `dbz3_rt_dc_base0_to_pitch16`, `dbz3_rt_dc_other`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
