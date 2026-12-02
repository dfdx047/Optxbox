# X360-0389 — Dragon Blast (2026-11-13): the Renut's caches (renut_pipelines.bin, pipeline_list.bin) in the run...

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0389-renut-caches-in-cache-root.patch](./X360-0389-renut-caches-in-cache-root.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Blast (2026-11-13): the Renut's caches (renut_pipelines.bin, pipeline_list.bin) in the runtime's cache_root


> Dragon Blast (2026-11-13): the Renut's caches (renut_pipelines.bin, pipeline_list.bin) in the runtime's cache_root
> when it is set. Dragon Burst's SDK fork returned the app's data folder from GetExecutableFolder() on Android; Dragon
> Blast's SDK returns the APK's read-only library folder, so the pipelines were never kept between boots.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/banjo_renut_tuning.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball: Raging Blast 2

## De onde veio

- **DragonBlast**: `patches/renut/0203-renut-caches-in-cache-root.patch` (nº original `0203`, commit `07928db`, 2026-11-13)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/banjo_renut_tuning.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0389-renut-caches-in-cache-root/X360-0389-renut-caches-in-cache-root.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0389-renut-caches-in-cache-root/X360-0389-renut-caches-in-cache-root.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0203`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
