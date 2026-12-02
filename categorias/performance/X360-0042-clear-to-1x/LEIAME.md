# X360-0042 — Clear to 1x

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0042-clear-to-1x.patch](./X360-0042-clear-to-1x.patch)

## O que corrige

**CVars definidas:** `dbz3_clear_to_1x`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (dbz3_clear_to_1x): o D3D do XDK faz Clear() com um retangulo (shaders
- embutidos: VS 1E6883FCCDE1F688 com posicao em pixeis e cor por vertice, PS
- A4A965C189287B99 = cor interpolada) num render target 4x MSAA de metade da largura
- (pitch 640, o mesmo EDRAM que 1280 a 1x), que depois tem de ser transferido para a
- imagem 1x. Com render targets diretos desenha-se o mesmo retangulo diretamente na

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: Dragon-Burst/docs/COMPATIBILIDADE.md#L64, Dragon-Burst/docs/ESTADO.md#L417, DragonFury/CHANGELOG.md#L146)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: Dragon-Burst/docs/COMPATIBILIDADE.md#L64, Dragon-Burst/docs/ESTADO.md#L417, DragonFury/CHANGELOG.md#L146)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0041-clear-to-1x.patch` (nº original `0041`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0041-clear-to-1x.patch` (nº original `0041`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0041-clear-to-1x.patch` (nº original `0041`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0041-clear-to-1x.patch` (nº original `0041`, commit `af7fcac`, 2026-10-14)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0041-clear-to-1x.patch (3691 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+10)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:76; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+5 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0042-clear-to-1x/X360-0042-clear-to-1x.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0042-clear-to-1x/X360-0042-clear-to-1x.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0041`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_clear_to_1x`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
