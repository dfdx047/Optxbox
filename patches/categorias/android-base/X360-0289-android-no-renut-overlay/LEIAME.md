# X360-0289 — Android no renut overlay

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0289-android-no-renut-overlay.patch](./X360-0289-android-no-renut-overlay.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- SwordMan (Android): not on Android either. libmain.so links the SDK's one Dear ImGui (no second copy for reNut's
- overlay: duplicate symbols), as the Switch build does.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/overlay/app_integration.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0005-android-no-renut-overlay.patch` (nº original `0005`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0005-android-no-renut-overlay.patch` (nº original `0005`, commit `990b4a6`, 2026-10-23)
- **Dragon-Burst**: `patches/renut/0005-android-no-renut-overlay.patch` (nº original `0005`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0005-android-no-renut-overlay.patch` (nº original `0005`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0005-android-no-renut-overlay.patch` (nº original `0005`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/overlay/app_integration.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0289-android-no-renut-overlay/X360-0289-android-no-renut-overlay.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0289-android-no-renut-overlay/X360-0289-android-no-renut-overlay.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0005`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
