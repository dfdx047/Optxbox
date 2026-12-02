# X360-0362 — Census by primitive drawn resolves

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0362-census-by-primitive-drawn-resolves.patch](./X360-0362-census-by-primitive-drawn-resolves.patch)

## O que corrige

**CVars definidas:** `swordman_renut_draw_resolves`

**Notas técnicas presentes no código do patch:**
- Dragon Burst (2026-10-28, Cube at 60 fps): the single-sampled colour resolves drawn (DrawResolveCopy) on Vulkan too.
- A Burst Limit fight resolves ~20 targets a frame; on the Mali-G57 they take 5.2 of 16.9 GPU ms (renut_gpu_profile).
- Drawn they cost the same (5.2 ms, all 19 a frame drawn): the time is the passes they end and the bandwidth, not the
- copy. Off; kept for other GPUs. Same bits.
- Dragon Burst (2026-10-28, particles as squares): per pixel shader and primitive type, so a point list after the

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

GPUs: Mali-G57 *(evidência: Dragon-Burst/docs/renut/PROGRESSO.md#L347)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L347)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0110-census-by-primitive-drawn-resolves.patch` (nº original `0110`, commit `c2288e4`, 2026-10-28)
- **DragonBlast**: `patches/renut/0110-census-by-primitive-drawn-resolves.patch` (nº original `0110`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0110-census-by-primitive-drawn-resolves.patch` (nº original `0110`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0362-census-by-primitive-drawn-resolves/X360-0362-census-by-primitive-drawn-resolves.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0362-census-by-primitive-drawn-resolves/X360-0362-census-by-primitive-drawn-resolves.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0110`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_draw_resolves`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
