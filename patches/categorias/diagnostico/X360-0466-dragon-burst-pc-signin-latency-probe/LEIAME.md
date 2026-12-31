# X360-0466 — Dragon Burst game 0009: v7.3's sign-in with any controller and latency probe on Android too

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0466-dragon-burst-pc-signin-latency-probe.patch](./X360-0466-dragon-burst-pc-signin-latency-probe.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst game 0009: v7.3's sign-in with any controller and latency probe on Android too


> Dragon Burst game 0009: v7.3's sign-in with any controller and latency probe on Android too
> 
> SDK 0192 brought the PC SDK's movable signed-in user (40f162f) and the latency probe (e6fabfb), which 0005 had left
> out for this SDK: the sign-in moves to the pad that pressed Start, and BurstLimitPlayTime logs player 1's action for
> latency_log. The UI watchdog (b5ef429) is back by itself (0005's __has_include).

**Arquivos alterados (2):** `src/burstlimit_signin.cpp`, `src/burstlimit_patches.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/game/0009-pc-signin-latency-probe.patch` (nº original `0009`, commit `988b8af`, 2026-10-29)

## Base

- **Camada alvo:** Código do port Android do jogo em `Dragon-Burst`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/burstlimit_signin.cpp: Arquivo ou diretório inexistente; erro: src/burstlimit_patches.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0466-dragon-burst-pc-signin-latency-probe/X360-0466-dragon-burst-pc-signin-latency-probe.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0466-dragon-burst-pc-signin-latency-probe/X360-0466-dragon-burst-pc-signin-latency-probe.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
