# X360-0390 — Dragon Blast (2026-11-13): swordman_renut_skip_ps changes live (the list is parsed again when its...

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0390-live-skip-ps.patch](./X360-0390-live-skip-ps.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Blast (2026-11-13): swordman_renut_skip_ps changes live (the list is parsed again when its text changes), to


> Dragon Blast (2026-11-13): swordman_renut_skip_ps changes live (the list is parsed again when its text changes), to
> map Raging Blast 2's effects in one fight: skip a pixel shader's draws, measure the GPU time, look at the picture.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball: Raging Blast 2

## De onde veio

- **DragonBlast**: `patches/renut/0204-live-skip-ps.patch` (nº original `0204`, commit `505f459`, 2026-11-13)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0390-live-skip-ps/X360-0390-live-skip-ps.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0390-live-skip-ps/X360-0390-live-skip-ps.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0204`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
