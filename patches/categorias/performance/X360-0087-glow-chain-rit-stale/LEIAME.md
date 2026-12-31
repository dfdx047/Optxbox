# X360-0087 — Glow chain rit stale

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0087-glow-chain-rit-stale.patch](./X360-0087-glow-chain-rit-stale.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0086: o quad saltado e um passe opaco de ecra inteiro; no caminho normal o inicio dele
- (sobrescreve tudo, Dbz3RitNormalPassStart) esquecia o "render target sem a imagem" do passo 4
- deste alvo. Sem isto, com a composicao saltada, o draw seguinte que carrega o alvo de 1280
- (depois do Clear 4x) bania o passe anterior desenhado direto na textura.

**Arquivos alterados (1):** `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L668)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0086-glow-chain-rit-stale.patch` (nº original `0086`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0086-glow-chain-rit-stale.patch` (nº original `0086`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0086-glow-chain-rit-stale.patch` (nº original `0086`, commit `df704c2`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0009, X360-0011, X360-0018, X360-0019, X360-0020 (+26)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:8637; erro: src/graphics/vulkan/render_target_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0032` (`depth-shortcut-format-fix`) (+21 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0087-glow-chain-rit-stale/X360-0087-glow-chain-rit-stale.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0087-glow-chain-rit-stale/X360-0087-glow-chain-rit-stale.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0086`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
