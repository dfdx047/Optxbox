# X360-0020 — Log large resolves and textures

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0020-log-large-resolves-and-textures.patch](./X360-0020-log-large-resolves-and-textures.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: descricao dos resolves grandes (uma vez por combinacao), para o
- atalho render target -> textura: origem, destino, formato, endian e troca R/B.
- DBZ3-Android: descricao das texturas grandes carregadas (uma vez por chave), para
- ligar aos resolves grandes (mesmo endereco) no atalho render target -> textura.

**Arquivos alterados (2):** `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DarkSoulsAndroid**: `patches/0019-log-large-resolves-and-textures.patch` (nº original `0019`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0019-log-large-resolves-and-textures.patch` (nº original `0019`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0019-log-large-resolves-and-textures.patch` (nº original `0019`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0019-log-large-resolves-and-textures.patch` (nº original `0019`, commit `6a2d864`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0019-log-large-resolves-and-textures.patch (4809 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0009, X360-0011, X360-0018, X360-0019`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:1149; erro: src/graphics/vulkan/render_target_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0020-log-large-resolves-and-textures/X360-0020-log-large-resolves-and-textures.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0020-log-large-resolves-and-textures/X360-0020-log-large-resolves-and-textures.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0019`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
