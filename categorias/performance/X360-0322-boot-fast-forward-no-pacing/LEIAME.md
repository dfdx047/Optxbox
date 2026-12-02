# X360-0322 — Zandatsu (12/11): "Pular as logos" volta a funcionar no Renut. O MGR conta as logos por frame: o...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0322-boot-fast-forward-no-pacing.patch](./X360-0322-boot-fast-forward-no-pacing.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (12/11): "Pular as logos" volta a funcionar no Renut. O MGR conta as logos por frame: o pacing de 60 Hz e o present FIFO prendiam-nas ao tempo real (relogio do guest x8 sem efeito). Com o arranque acelerado (SDK 0168) ativo, os Swap saem logo e so 1 frame em 8 e desenhado.

**Arquivos alterados (2):** `app/src/renut_engine/gpu/sa2_renut_pacing.cpp`, `app/src/renut_engine/gpu/backend/queued.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6) *(evidência: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L16, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L209)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L16, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L209)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0038-boot-fast-forward-no-pacing.patch` (nº original `0038`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0038-boot-fast-forward-no-pacing.patch` (nº original `0038`, commit `d4229f4`, 2026-11-12)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/sa2_renut_pacing.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/backend/queued.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0322-boot-fast-forward-no-pacing/X360-0322-boot-fast-forward-no-pacing.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0322-boot-fast-forward-no-pacing/X360-0322-boot-fast-forward-no-pacing.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0038`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
