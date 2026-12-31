# X360-0288 — Optional input read hook

- **Categoria:** `entrada` (Entrada (toque, gamepad, vibração, teclado))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0288-optional-input-read-hook.patch](./X360-0288-optional-input-read-hook.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- SwordMan (Android): only with an SDK that has the controller read hook (banjo-nx's fork); without it late input is
- off (no delay, no latency probe at the reads).

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/render_thread.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Banjo-Kazooie / Renut

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0004-optional-input-read-hook.patch` (nº original `0004`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0004-optional-input-read-hook.patch` (nº original `0004`, commit `82620ef`, 2026-10-23)
- **Dragon-Burst**: `patches/renut/0004-optional-input-read-hook.patch` (nº original `0004`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0004-optional-input-read-hook.patch` (nº original `0004`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0004-optional-input-read-hook.patch` (nº original `0004`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/render_thread.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0288-optional-input-read-hook/X360-0288-optional-input-read-hook.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0288-optional-input-read-hook/X360-0288-optional-input-read-hook.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0004`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
