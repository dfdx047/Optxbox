# X360-0112 — Overlay drawn frame times

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0112-overlay-drawn-frame-times.patch](./X360-0112-overlay-drawn-frame-times.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0112 (SwordMan): no modo 30 FPS (dbz3_frameskip = N) so 1 em cada N+1 frames do jogo e
- desenhado; os outros custam quase nada. O grafico de frames do jogo alternava entre ~16 ms e
- o custo do frame desenhado ("batimento cardiaco"). Aqui cada ponto passa a ser o tempo entre
- frames desenhados (soma de N+1 frames seguidos), e o FPS e o dos desenhados.

**Arquivos alterados (1):** `src/ui/overlay/debug_overlay.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0112-overlay-drawn-frame-times.patch` (nº original `0112`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0112-overlay-drawn-frame-times.patch` (nº original `0112`, commit `faa6069`, 2026-10-21)
- **Dragon-Burst**: `patches/0112-overlay-drawn-frame-times.patch` (nº original `0112`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0112-overlay-drawn-frame-times/X360-0112-overlay-drawn-frame-times.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0112-overlay-drawn-frame-times/X360-0112-overlay-drawn-frame-times.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
