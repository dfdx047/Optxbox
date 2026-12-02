# X360-0021 — Direct resolve to texture

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0021-direct-resolve-to-texture.patch](./X360-0021-direct-resolve-to-texture.patch)

## O que corrige

**CVars definidas:** `dbz3_direct_resolve_texture`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: atalho render target -> textura (VulkanRenderTargetCache).
- Procura uma textura ja criada com esta chave (sem criar) e marca-a como
- carregada depois de o conteudo ter sido escrito por outro caminho.
- DBZ3-Android: atalho render target -> textura (dbz3_direct_resolve_texture).
- DBZ3-Android: atalho render target -> textura para resolves de ecra inteiro

**Arquivos alterados (8):** `include/rex/graphics/pipeline/texture/cache.h`, `include/rex/graphics/vulkan/dbz3_gpuprof.h`, `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/pipeline/texture/cache.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); Drivers: Mesa Turnip *(evidência: DragonFury/docs/ESTADO.md#L413, DragonFury/docs/ESTADO.md#L1249)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/ESTADO.md#L413, DragonFury/docs/ESTADO.md#L1249)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0020-direct-resolve-to-texture.patch` (nº original `0020`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0020-direct-resolve-to-texture.patch` (nº original `0020`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0020-direct-resolve-to-texture.patch` (nº original `0020`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0020-direct-resolve-to-texture.patch` (nº original `0020`, commit `fe33be1`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0020-direct-resolve-to-texture.patch (23816 B): diff diferente (+1 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0018, X360-0019, X360-0009, X360-0011, X360-0020 (+1)`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/graphics/vulkan/dbz3_gpuprof.h: Arquivo ou diretório inexistente; erro: falha no patch: src/ui/vulkan/vulkan_presenter.cpp:56`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0001` (`dragon-fury-base-telemetry`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0021-direct-resolve-to-texture/X360-0021-direct-resolve-to-texture.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0021-direct-resolve-to-texture/X360-0021-direct-resolve-to-texture.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0020`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_direct_resolve_texture`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
