# X360-0070 — Resolve dedupe skipped readers

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0070-resolve-dedupe-skipped-readers.patch](./X360-0070-resolve-dedupe-skipped-readers.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Passo 3: as texturas que um draw (feito ou saltado) amostra.
- Passo 3: leitor saltado (o destino que so ele le pode deixar de ser resolvido).
- 2) Sem leitor: um destino cujas escritas so sao lidas por draws saltados (draw overrides
- dos efeitos desligados, o quad da profundidade linear do passo 2) durante 120 escritas
- seguidas deixa de ser resolvido. Escritas sem leitor nenhum nao contam (ex.: o brilho

**Arquivos alterados (2):** `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: Dragon-Burst/docs/ESTADO.md#L214)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L214)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0069-resolve-dedupe-skipped-readers.patch` (nº original `0069`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0069-resolve-dedupe-skipped-readers.patch` (nº original `0069`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0069-resolve-dedupe-skipped-readers.patch` (nº original `0069`, commit `613b4c9`, 2026-10-16)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+37)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:181; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+32 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0070-resolve-dedupe-skipped-readers/X360-0070-resolve-dedupe-skipped-readers.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0070-resolve-dedupe-skipped-readers/X360-0070-resolve-dedupe-skipped-readers.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0069`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
