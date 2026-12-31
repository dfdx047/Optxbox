# X360-0388 — Dragon Blast (2026-11-13): counters in the command buffer hooks (Begin, End, Run recorded into a...

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0388-command-buffer-counters.patch](./X360-0388-command-buffer-counters.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Blast (2026-11-13): counters in the command buffer hooks (Begin, End, Run recorded into a buffer or queued),


> Dragon Blast (2026-11-13): counters in the command buffer hooks (Begin, End, Run recorded into a buffer or queued),
> which the glue logs every 10 s with the draw hooks' (android/native/src/renut/renut_glue.cpp). Raging Blast 2 draws
> into command buffers on its two no-hardware devices and runs them on the title device (docs/renut/HOOKMAP_RB2.md).

**Arquivos alterados (1):** `app/src/renut_engine/gpu/d3d/hooks/device.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball: Raging Blast 2

## De onde veio

- **DragonBlast**: `patches/renut/0202-command-buffer-counters.patch` (nº original `0202`, commit `07928db`, 2026-11-13)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/d3d/hooks/device.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0388-command-buffer-counters/X360-0388-command-buffer-counters.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0388-command-buffer-counters/X360-0388-command-buffer-counters.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0202`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
