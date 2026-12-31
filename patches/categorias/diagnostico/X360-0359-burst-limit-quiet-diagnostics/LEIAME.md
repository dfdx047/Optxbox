# X360-0359 — Dragon Burst (2026-10-28): the Burst Limit diagnostics only with the draw log.

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0359-burst-limit-quiet-diagnostics.patch](./X360-0359-burst-limit-quiet-diagnostics.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst (2026-10-28): the Burst Limit diagnostics only with the draw log.


> Dragon Burst (2026-10-28): the Burst Limit diagnostics only with the draw log.
> 
> [db-decl] (registered declarations, the declaration each vertex shader draws with) and [db-tex] (guest formats first
> sampled) log only with banjo_renut_diag_draw_log_s, as [db-ramp] and the c255 lines already did: the normal path
> logs none of them and skips the per-draw set lookup. The unregistered-declaration warning stays. With the draw
> log on, the first draw of each pixel shader is logged too (a census, for effects that come and go).

**Arquivos alterados (3):** `app/src/renut_engine/gpu/d3d/hooks/shader.cpp`, `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/textures.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L198, Dragon-Burst/docs/renut/PROGRESSO.md#L207)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0105-burst-limit-quiet-diagnostics.patch` (nº original `0105`, commit `7259164`, 2026-10-28)
- **DragonBlast**: `patches/renut/0105-burst-limit-quiet-diagnostics.patch` (nº original `0105`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0105-burst-limit-quiet-diagnostics.patch` (nº original `0105`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/d3d/hooks/shader.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0359-burst-limit-quiet-diagnostics/X360-0359-burst-limit-quiet-diagnostics.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0359-burst-limit-quiet-diagnostics/X360-0359-burst-limit-quiet-diagnostics.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0105`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
