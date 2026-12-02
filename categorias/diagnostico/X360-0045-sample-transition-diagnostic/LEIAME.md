# X360-0045 — Sample transition diagnostic

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0045-sample-transition-diagnostic.patch](./X360-0045-sample-transition-diagnostic.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: diagnostico das transicoes para leitura feitas no draw (cada uma pode
- fechar o passe aberto). A cada 3000 transicoes escreve as mais frequentes por
- (uso anterior, tamanho, formato, base).
- Mesma ideia que em Dbz3EndStorageWrite: passar ja para leitura, fora do passe.

**Arquivos alterados (1):** `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: DragonFury/docs/ESTADO.md#L760)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/ESTADO.md#L760)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0044-sample-transition-diagnostic.patch` (nº original `0044`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0044-sample-transition-diagnostic.patch` (nº original `0044`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0044-sample-transition-diagnostic.patch` (nº original `0044`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0044-sample-transition-diagnostic.patch` (nº original `0044`, commit `03f5c6f`, 2026-10-14)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0044-sample-transition-diagnostic.patch (3743 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0011, X360-0018, X360-0019, X360-0020, X360-0021 (+4)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/texture_cache.cpp:1924; erro: src/graphics/vulkan/texture_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0021` (`direct-resolve-to-texture`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0044` (`resolve-early-transition`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0045-sample-transition-diagnostic/X360-0045-sample-transition-diagnostic.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0045-sample-transition-diagnostic/X360-0045-sample-transition-diagnostic.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0044`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
