# X360-0338 — Zandatsu (Android, Phase 5B): Mali-G720/G1-Ultra cut-off and scissor fixes (issue #78):

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0338-mali-cutoff-and-scissor-fixes.patch](./X360-0338-mali-cutoff-and-scissor-fixes.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 5B): Mali-G720/G1-Ultra cut-off and scissor fixes (issue #78):


> Zandatsu (Android, Phase 5B): Mali-G720/G1-Ultra cut-off and scissor fixes (issue #78):
> - Match Immortalis-* and Mali-G1* (Lumex / Dimensity 9500) in MaliWithThreeDigits.
> - Default swordman_renut_scissor_area to '16' (Mali 16x16 tile alignment, avoiding garbage blocks on G720).
> - Keep boundViewport/boundScissor tracked on multi-viewport/scissor (MRT) calls so renut/0029 always re-emits.

**CVars / opções adicionadas pelo patch:**
- `swordman_renut_scissor_area`: Zandatsu: the render area of those passes: exact (the scissor), 16 or 64 (the scissor widened to blocks of that size) or full (the whole target)

**Arquivos alterados (2):** `app/src/renut_engine/gpu/backend/present.cpp`, `app/thirdparty/plume/plume_vulkan.cpp`

## Onde funcionou

GPUs: Mali-G720 *(evidência: ProjectSwordMan/docs/TARDE_2026-11-03.md#L223)*

## Jogos

Metal Gear Rising: Revengeance, Banjo-Kazooie / Renut *(refs: ProjectSwordMan/docs/TARDE_2026-11-03.md#L223)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0054-mali-cutoff-and-scissor-fixes.patch` (nº original `0054`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0054-mali-cutoff-and-scissor-fixes.patch` (nº original `0054`, commit `deb8905`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente; erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0338-mali-cutoff-and-scissor-fixes/X360-0338-mali-cutoff-and-scissor-fixes.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0338-mali-cutoff-and-scissor-fixes/X360-0338-mali-cutoff-and-scissor-fixes.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0054`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_scissor_area`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
