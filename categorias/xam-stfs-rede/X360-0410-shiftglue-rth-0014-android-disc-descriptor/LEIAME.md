# X360-0410 — Shiftglue rth 0014 android disc descriptor

- **Categoria:** `xam-stfs-rede` (XAM, STFS, Rede POSIX e Sistema de Arquivos (AFS/XMem))
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0410-shiftglue-rth-0014-android-disc-descriptor.patch](./X360-0410-shiftglue-rth-0014-android-disc-descriptor.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- A descriptor the app opened through the storage framework (a disc image picked with SAF) arrives as
- /proc/self/fd/N. Reopening that path asks the storage daemon again, by file path, and Android 16+ refuses it
- for files in shared storage the app doesn't own: duplicate the open descriptor instead.
- Runtime::Setup's failure path already shut the graphics system down, and with it the Vulkan device that the
- overlay drawers' textures and the presenter live on: the regular teardown in OnDestroy would call into it and

**Arquivos alterados (2):** `src/core/mapped_memory_posix.cpp`, `src/ui/rex_app.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-rth-0014-android-disc-descriptor.patch` (sem numeração, commit `898382a8`, 2026-11-15)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste (aplica limpo em rexglue-sdk 0.10.0 f5337cd; diverge em 465f9ef)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/ui/rex_app.cpp:49; erro: src/ui/rex_app.cpp: patch não se aplica`).
  - Standalone em `rexglue-sdk` 0.10.0 (`f5337cd`): **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0410-shiftglue-rth-0014-android-disc-descriptor/X360-0410-shiftglue-rth-0014-android-disc-descriptor.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0410-shiftglue-rth-0014-android-disc-descriptor/X360-0410-shiftglue-rth-0014-android-disc-descriptor.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
