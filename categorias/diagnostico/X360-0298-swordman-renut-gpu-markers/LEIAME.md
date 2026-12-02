# X360-0298 — Swordman renut gpu markers

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0298-swordman-renut-gpu-markers.patch](./X360-0298-swordman-renut-gpu-markers.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- SwordMan (Android): GPU marker (swordman_renut_gpu_markers).
- SwordMan (Android): GPU markers around the draw (swordman_renut_gpu_markers, src/renut_gpu_markers.h).
- SwordMan (Android): one GPU marker around the whole clear (swordman_renut_gpu_markers).
- SwordMan (Android): GPU marker (swordman_renut_gpu_markers).
- SwordMan (Android): GPU marker (swordman_renut_gpu_markers).

**Arquivos alterados (7):** `app/src/renut_engine/gpu/backend/backend.cpp`, `app/src/renut_engine/gpu/backend/present.cpp`, `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/textures.cpp`, `app/thirdparty/plume/plume_vulkan.cpp`, `app/src/renut_engine/gpu/banjo_renut_record.h`, `app/src/renut_engine/gpu/banjo_renut_record.cpp`

## Onde funcionou

Drivers: KGSL (Adreno) *(evidência: ProjectSwordMan/docs/RENUT_ANDROID.md#L239, DragonFury/docs/PROGRESSO.md#L300)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: ProjectSwordMan/docs/RENUT_ANDROID.md#L239, DragonFury/docs/PROGRESSO.md#L300)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0014-swordman-renut-gpu-markers.patch` (nº original `0014`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0014-swordman-renut-gpu-markers.patch` (nº original `0014`, commit `52e1c97`, 2026-10-24)
- **Dragon-Burst**: `patches/renut/0014-swordman-renut-gpu-markers.patch` (nº original `0014`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0014-swordman-renut-gpu-markers.patch` (nº original `0014`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0014-swordman-renut-gpu-markers.patch` (nº original `0014`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/backend.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0298-swordman-renut-gpu-markers/X360-0298-swordman-renut-gpu-markers.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0298-swordman-renut-gpu-markers/X360-0298-swordman-renut-gpu-markers.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0014`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
