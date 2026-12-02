# X360-0299 — Swordman renut frame dump

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0299-swordman-renut-frame-dump.patch](./X360-0299-swordman-renut-frame-dump.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- SwordMan (Android): one frame of draws, clears and resolves (swordman_renut_frame_dump, src/renut_frame_dump.h).

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: ProjectSwordMan/docs/RENUT_ANDROID.md#L291)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0015-swordman-renut-frame-dump.patch` (nº original `0015`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0015-swordman-renut-frame-dump.patch` (nº original `0015`, commit `9da5b24`, 2026-10-24)
- **Dragon-Burst**: `patches/renut/0015-swordman-renut-frame-dump.patch` (nº original `0015`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0015-swordman-renut-frame-dump.patch` (nº original `0015`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0015-swordman-renut-frame-dump.patch` (nº original `0015`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0299-swordman-renut-frame-dump/X360-0299-swordman-renut-frame-dump.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0299-swordman-renut-frame-dump/X360-0299-swordman-renut-frame-dump.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0015`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
