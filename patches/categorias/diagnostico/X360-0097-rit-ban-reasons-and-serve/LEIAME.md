# X360-0097 — Rit ban reasons and serve

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0097-rit-ban-reasons-and-serve.patch](./X360-0097-rit-ban-reasons-and-serve.patch)

## O que corrige

**CVars definidas:** `dbz3_rit_serve_resolves`

**Notas técnicas presentes no código do patch:**
- 0096 (dbz3_rit_serve_resolves): um resolve do render target que ficou sem a imagem do passe
- (ela foi para a textura), sem nada desenhado desde entao, e servido pela textura: copia por
- desenho para o destino (ou nada, se o destino e a propria textura). false = nao da (bane).
- Uma transferencia, um compute que substitui um quad ou um resolve saltado mexeu no EDRAM:
- acaba o "nada desenhado desde o passe".

**Arquivos alterados (3):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

GPUs: Adreno, ARM Mali *(evidência: Dragon-Burst/docs/ESTADO.md#L60, Dragon-Burst/docs/ESTADO.md#L109, Dragon-Burst/docs/ESTADO.md#L112)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L60, Dragon-Burst/docs/ESTADO.md#L109, Dragon-Burst/docs/ESTADO.md#L112)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0096-rit-ban-reasons-and-serve.patch` (nº original `0096`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0096-rit-ban-reasons-and-serve.patch` (nº original `0096`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0096-rit-ban-reasons-and-serve.patch` (nº original `0096`, commit `8255e50`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+59)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:307; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0081` (`bl-native-contour`) (+54 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0097-rit-ban-reasons-and-serve/X360-0097-rit-ban-reasons-and-serve.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0097-rit-ban-reasons-and-serve/X360-0097-rit-ban-reasons-and-serve.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0096`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rit_serve_resolves`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
