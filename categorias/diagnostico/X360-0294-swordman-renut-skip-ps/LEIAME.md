# X360-0294 — Swordman renut skip ps

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0294-swordman-renut-skip-ps.patch](./X360-0294-swordman-renut-skip-ps.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `banjo_renut_diag_blend_skip_exclude`: Diagnostic: pixel shader hashes (hex, comma separated) banjo_gpu_blend_skip leaves alone

**Notas técnicas presentes no código do patch:**
- SwordMan (Android): Renut's counterpart of SwordMan's swordman_skip_ps (the Xenia path): to measure what a pixel
- shader costs, the draws with these pixel shaders are not drawn. Hex hashes as the GPU profile names them
- (renut_gpu_profile with banjo_renut_diag_gpu_shaders), comma separated. Read at start.
- swordman_renut_skip_ps, parsed once.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

GPUs: Adreno; Drivers: Mesa Turnip, Driver Qualcomm do sistema *(evidência: ProjectSwordMan/docs/RENUT_ANDROID.md#L112, Dragon-Burst/docs/renut/PROGRESSO.md#L335, Dragon-Burst/docs/renut/PROGRESSO.md#L417)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/RENUT_ANDROID.md#L112, Dragon-Burst/docs/renut/PROGRESSO.md#L335, Dragon-Burst/docs/renut/PROGRESSO.md#L417)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0010-swordman-renut-skip-ps.patch` (nº original `0010`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0010-swordman-renut-skip-ps.patch` (nº original `0010`, commit `5092992`, 2026-10-23)
- **Dragon-Burst**: `patches/renut/0010-swordman-renut-skip-ps.patch` (nº original `0010`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0010-swordman-renut-skip-ps.patch` (nº original `0010`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0010-swordman-renut-skip-ps.patch` (nº original `0010`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0294-swordman-renut-skip-ps/X360-0294-swordman-renut-skip-ps.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0294-swordman-renut-skip-ps/X360-0294-swordman-renut-skip-ps.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0010`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_skip_ps`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
