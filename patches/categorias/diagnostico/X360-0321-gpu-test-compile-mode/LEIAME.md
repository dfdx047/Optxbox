# X360-0321 — Zandatsu (04/11): teste de GPU do app. swordman_diag_compile = serial | parallel compila de verda...

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0321-gpu-test-compile-mode.patch](./X360-0321-gpu-test-compile-mode.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (04/11): teste de GPU do app. swordman_diag_compile = serial | parallel compila de verdade os pipelines da lista (os conhecidos por derrubar o driver primeiro, sem os bloquear), grava o JSON em swordman_diag_out e sai do processo.

**CVars / opções adicionadas pelo patch:**
- `swordman_diag_out`: Zandatsu (GPU test): the JSON of swordman_diag_compile

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/pipeline.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Banjo-Kazooie / Renut *(refs: ProjectSwordMan/docs/HOTFIX_2026-11-04.md#L98)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0037-gpu-test-compile-mode.patch` (nº original `0037`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0037-gpu-test-compile-mode.patch` (nº original `0037`, commit `8a465d2`, 2026-11-04)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/pipeline.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0321-gpu-test-compile-mode/X360-0321-gpu-test-compile-mode.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0321-gpu-test-compile-mode/X360-0321-gpu-test-compile-mode.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0037`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_diag_compile`, `swordman_diag_out`, `swordman_diag_compile_seconds`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
