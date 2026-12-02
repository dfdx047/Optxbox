# X360-0328 — Zandatsu (Android): o intervalo de apresentacao que o MGR pede vai para o log a cada mudanca, e fica

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0328-pacing-log-interval.patch](./X360-0328-pacing-log-interval.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android): o intervalo de apresentacao que o MGR pede vai para o log a cada mudanca, e fica


> Zandatsu (Android): o intervalo de apresentacao que o MGR pede vai para o log a cada mudanca, e fica
> exportado (swordman_renut_frame_refreshes) para o alvo do ADPF da app seguir o ritmo do jogo (12/11).

**Arquivos alterados (1):** `app/src/renut_engine/gpu/sa2_renut_pacing.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L23, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L123, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L130)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0044-pacing-log-interval.patch` (nº original `0044`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0044-pacing-log-interval.patch` (nº original `0044`, commit `af44760`, 2026-11-12)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/sa2_renut_pacing.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0328-pacing-log-interval/X360-0328-pacing-log-interval.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0328-pacing-log-interval/X360-0328-pacing-log-interval.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0044`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
