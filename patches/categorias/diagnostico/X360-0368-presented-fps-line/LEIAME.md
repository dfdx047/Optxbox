# X360-0368 — Dragon Burst renut 0116: the 10 s stats say what reached the screen

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0368-presented-fps-line.patch](./X360-0368-presented-fps-line.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst renut 0116: the 10 s stats say what reached the screen


> Dragon Burst renut 0116: the 10 s stats say what reached the screen
> 
> "[renut] presented: game_fps=... presented_fps=... (N shown, M of them generated)" after the 10 s line, from
> rex::perf::GetPresentStats (counted where the Renut presents): for 120 Hz, the unlocked rate and the interpolated
> 120 (B2-B4 on the Odin 3), the game rate and the presented rate side by side.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/banjo_renut_tuning.cpp`

## Onde funcionou

Aparelhos: AYN Odin 3

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **Dragon-Burst**: `patches/renut/0116-presented-fps-line.patch` (nº original `0116`, commit `2de5f81`, 2026-10-29)
- **DragonBlast**: `patches/renut/0116-presented-fps-line.patch` (nº original `0116`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0116-presented-fps-line.patch` (nº original `0116`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/banjo_renut_tuning.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0368-presented-fps-line/X360-0368-presented-fps-line.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0368-presented-fps-line/X360-0368-presented-fps-line.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0116`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
