# X360-0259 — Fused direct resolve resolve census

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0259-fused-direct-resolve-resolve-census.patch](./X360-0259-fused-direct-resolve-resolve-census.patch)

## O que corrige

**CVars definidas:** `gpu_fused_resolve`

**Notas técnicas presentes no código do patch:**
- Fused resolve: host sample index of guest sample 0 (bits 0:1) and 1 (bits 2:3).
- Fused direct resolve (the fast 32bpp copy reading the host render target, no EDRAM dump), see
- tools/android/resolve_shaders: the single 8_8_8_8 render target owning the whole resolve span,
- already transitioned for the compute read, or nullptr if the resolve does not qualify.
- Fused resolve shader kinds: the fast 32bpp copy, the full 32bpp copy (format conversion,

**Arquivos alterados (2):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0021-fused-direct-resolve-resolve-census.patch` (nº original `0021`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:37; erro: src/graphics/vulkan/render_target_cache.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0259-fused-direct-resolve-resolve-census/X360-0259-fused-direct-resolve-resolve-census.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_fused_resolve`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
