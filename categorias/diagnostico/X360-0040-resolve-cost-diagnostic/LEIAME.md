# X360-0040 — Resolve cost diagnostic

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0040-resolve-cost-diagnostic.patch](./X360-0040-resolve-cost-diagnostic.patch)

## O que corrige

**CVars definidas:** `dbz3_resolve_debug`

**Notas técnicas presentes no código do patch:**
- Diagnostico (cvars.txt: dbz3_resolve_debug = 1): nao faz trabalho nenhum no resolve,
- as texturas ficam com o conteudo antigo. Serve so para medir quanto custa o resolve.

**Arquivos alterados (1):** `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: ARM Mali *(evidência: DragonFury/CHANGELOG.md#L390, DragonFury/docs/ESTADO.md#L709, DragonFury/docs/ESTADO.md#L712)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L390, DragonFury/docs/ESTADO.md#L709, DragonFury/docs/ESTADO.md#L712)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0039-resolve-cost-diagnostic.patch` (nº original `0039`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0039-resolve-cost-diagnostic.patch` (nº original `0039`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0039-resolve-cost-diagnostic.patch` (nº original `0039`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0039-resolve-cost-diagnostic.patch` (nº original `0039`, commit `ef7a069`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0009, X360-0011, X360-0018, X360-0019, X360-0020 (+9)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:72; erro: src/graphics/vulkan/render_target_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0032` (`depth-shortcut-format-fix`) (+4 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0040-resolve-cost-diagnostic/X360-0040-resolve-cost-diagnostic.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0040-resolve-cost-diagnostic/X360-0040-resolve-cost-diagnostic.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0039`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_resolve_debug`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
