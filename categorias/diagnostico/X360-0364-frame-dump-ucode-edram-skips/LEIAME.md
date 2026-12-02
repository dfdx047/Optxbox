# X360-0364 — Frame dump ucode edram skips

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0364-frame-dump-ucode-edram-skips.patch](./X360-0364-frame-dump-ucode-edram-skips.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst (2026-10-29): and D95AFF9F (the loading screen's dragon balls, mode / light / ambient in c0-c2).
- Dragon Burst (2026-10-28): the ucode hash too (the emulated path's, draw overrides) and each target's EDRAM base.
- Dragon Burst (2026-10-29): otherwise stream 0's first 32 bytes as the fetch constant names them.
- Dragon Burst (2026-10-29): a Begin/DrawVerticesUP draw's first two vertices, as big-endian floats.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **Dragon-Burst**: `patches/renut/0112-frame-dump-ucode-edram-skips.patch` (nº original `0112`, commit `34b4b9a`, 2026-10-29)
- **DragonBlast**: `patches/renut/0112-frame-dump-ucode-edram-skips.patch` (nº original `0112`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0112-frame-dump-ucode-edram-skips.patch` (nº original `0112`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0364-frame-dump-ucode-edram-skips/X360-0364-frame-dump-ucode-edram-skips.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0364-frame-dump-ucode-edram-skips/X360-0364-frame-dump-ucode-edram-skips.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0112`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
