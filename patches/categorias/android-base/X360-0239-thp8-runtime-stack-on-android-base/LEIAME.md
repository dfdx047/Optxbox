# X360-0239 — Thp8 runtime stack on android base

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0239-thp8-runtime-stack-on-android-base.patch](./X360-0239-thp8-runtime-stack-on-android-base.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `gpu_allow_invalid_fetch_constants`: Allow invalid fetch constants

**Notas técnicas presentes no código do patch:**
- GPU Native Residency
- Policy switches for the native-residency draw path and its telemetry. Every
- one of them defaults to the emulated behavior, so a build with this header
- behaves exactly like a build without it until a cvar is flipped.
- Diagnostic bookkeeping for the native-residency work: it answers "how much

**Arquivos alterados (59):** `include/rex/crypto/sha256.h`, `include/rex/cvar.h`, `include/rex/graphics/flags.h`, `include/rex/graphics/pipeline/texture/cache.h`, `include/rex/graphics/primitive_processor.h`, `include/rex/graphics/shared_memory.h`, `include/rex/graphics/vulkan/command_processor.h`, `include/rex/graphics/vulkan/deferred_command_buffer.h` (+51 arquivos)

## Onde funcionou

GPUs: Mali-G615 MC6 *(evidência: DragonBlast/CLAUDE.md#L53, DragonBlast/docs/ROADMAP.md#L25)*

## Jogos

Dragon Ball Z: Burst Limit *(refs: DragonBlast/CLAUDE.md#L53, DragonBlast/docs/ROADMAP.md#L25)*

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0001-thp8-runtime-stack-on-android-base.patch` (nº original `0001`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: resources/templates/init/rexglue_cmake.inja:115; erro: resources/templates/init/rexglue_cmake.inja: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0239-thp8-runtime-stack-on-android-base/X360-0239-thp8-runtime-stack-on-android-base.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_watch_rearm_oracle`, `gpu_native_residency`, `gpu_native_index`, `gpu_native_vertex`, `gpu_native_dedup`, `gpu_native_verify`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
