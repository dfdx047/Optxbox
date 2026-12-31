# X360-0367 — Render thread background

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0367-render-thread-background.patch](./X360-0367-render-thread-background.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst (Android, renut/0115): with the app in the background the thread waits for work without the 2 ms
- wake-ups of sa2_renut_wake_batch (nothing is drawn: the game is stopped).

**Arquivos alterados (2):** `app/src/renut_engine/gpu/backend/render_thread.cpp`, `app/src/renut_engine/gpu/backend/render_thread.h`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L459, DragonFury/docs/PROGRESSO.md#L139)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0115-render-thread-background.patch` (nº original `0115`, commit `cfdffa4`, 2026-10-29)
- **DragonBlast**: `patches/renut/0115-render-thread-background.patch` (nº original `0115`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0115-render-thread-background.patch` (nº original `0115`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/render_thread.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/backend/render_thread.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0367-render-thread-background/X360-0367-render-thread-background.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0367-render-thread-background/X360-0367-render-thread-background.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0115`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
