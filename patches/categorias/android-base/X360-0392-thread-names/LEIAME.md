# X360-0392 — Dragon Blast (2026-11-13): the Renut's own threads get names on Android ("Renut Render", "Renut R...

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0392-thread-names.patch](./X360-0392-thread-names.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Blast (2026-11-13): the Renut's own threads get names on Android ("Renut Render", "Renut Record", "Renut


> Dragon Blast (2026-11-13): the Renut's own threads get names on Android ("Renut Render", "Renut Record", "Renut
> Prebuild", "Renut Ring", "Renut Verify"). As plain std::threads they kept their parent's name, "SDLThread", and the
> app's core placement (android/native/src/thread_affinity.cpp) could not tell them from SDL's.

**Arquivos alterados (2):** `app/src/renut_engine/gpu/banjo_renut_tuning.cpp`, `app/src/renut_engine/gpu/banjo_renut_record.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/renut/0206-thread-names.patch` (nº original `0206`, commit `b458075`, 2026-11-13)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/banjo_renut_tuning.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/banjo_renut_record.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0392-thread-names/X360-0392-thread-names.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0392-thread-names/X360-0392-thread-names.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0206`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
