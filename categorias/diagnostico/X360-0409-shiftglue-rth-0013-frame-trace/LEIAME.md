# X360-0409 — Shiftglue rth 0013 frame trace

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0409-shiftglue-rth-0013-frame-trace.patch](./X360-0409-shiftglue-rth-0013-frame-trace.patch)

## O que corrige

**CVars definidas:** `fh1_native_post`

**Notas técnicas presentes no código do patch:**
- FH1 post-processing chain (exposure, bloom, sun shafts) before the final
- tone mapping: whether the draw with this pixel shader, or a resolve, is
- left out (fh1_native_post).
- The whole chain is left out this frame (mode 1, or mode 3 every other chain).
- Resolves (copy mode draws) are seen by IssueCopy.

**Arquivos alterados (3):** `include/rex/graphics/vulkan/fh1_native_executor.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/fh1_native_executor.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: RoadToHorizons/docs/rth/ROADMAP.md#L50)*

## Jogos

Forza Horizon (Xbox 360) *(refs: RoadToHorizons/docs/rth/ROADMAP.md#L50)*

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-rth-0013-frame-trace.patch` (sem numeração, commit `4e618ebe`, 2026-11-24)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/graphics/vulkan/fh1_native_executor.h: Arquivo ou diretório inexistente; erro: falha no patch: src/graphics/vulkan/command_processor.cpp:6016`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0409-shiftglue-rth-0013-frame-trace/X360-0409-shiftglue-rth-0013-frame-trace.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0409-shiftglue-rth-0013-frame-trace/X360-0409-shiftglue-rth-0013-frame-trace.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `fh1_native_post`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
