# X360-0098 — Dedupe unread writes

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0098-dedupe-unread-writes.patch](./X360-0098-dedupe-unread-writes.patch)

## O que corrige

**CVars definidas:** `dbz3_resolve_dedupe_unread_neutral`

**Notas técnicas presentes no código do patch:**
- 0097: diagnostico (desde a ultima linha do log): escritas lidas por um draw feito, sem
- leitor nenhum e so com leitores saltados; o ultimo leitor (hash do PS, 1 = apresentacao,
- 2 = compute do render nativo).
- 0097: quem le agora (o processador poe o hash do PS antes de MarkRead).
- 0097: porque cada destino (nao) deixa de ser resolvido: escritas lidas / sem leitor / so

**Arquivos alterados (2):** `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

GPUs: Adreno, ARM Mali *(evidência: Dragon-Burst/docs/ESTADO.md#L60, Dragon-Burst/docs/ESTADO.md#L119, Dragon-Burst/docs/ESTADO.md#L121)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L60, Dragon-Burst/docs/ESTADO.md#L119, Dragon-Burst/docs/ESTADO.md#L121)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0097-dedupe-unread-writes.patch` (nº original `0097`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0097-dedupe-unread-writes.patch` (nº original `0097`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0097-dedupe-unread-writes.patch` (nº original `0097`, commit `8255e50`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+59)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:227; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+54 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0098-dedupe-unread-writes/X360-0098-dedupe-unread-writes.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0098-dedupe-unread-writes/X360-0098-dedupe-unread-writes.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0097`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_resolve_dedupe_unread_neutral`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
