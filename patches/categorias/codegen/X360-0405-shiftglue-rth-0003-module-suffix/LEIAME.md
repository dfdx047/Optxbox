# X360-0405 — Shiftglue rth 0003 module suffix

- **Categoria:** `codegen` (Codegen (ReXGlue / XenonRecomp / XenosRecomp))
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0405-shiftglue-rth-0003-module-suffix.patch](./X360-0405-shiftglue-rth-0003-module-suffix.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- The CPU-specific set of an APK that carries two (kernel_state.cpp's
- ModuleLibraryPath): librexgpu-<name>_v82.so beside librexgpu-<name>.so.
- REX_MODULE_SUFFIX: the CPU-specific set of an APK that carries two (such
- as "_v82" beside the ARMv8.0 libraries), named lib<name><suffix>.so.

**Arquivos alterados (2):** `src/system/gpu_plugin_loader.cpp`, `src/system/kernel_state.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-rth-0003-module-suffix.patch` (sem numeração, commit `856c973a`, 2026-11-14)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/system/gpu_plugin_loader.cpp:18; erro: src/system/gpu_plugin_loader.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0405-shiftglue-rth-0003-module-suffix/X360-0405-shiftglue-rth-0003-module-suffix.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0405-shiftglue-rth-0003-module-suffix/X360-0405-shiftglue-rth-0003-module-suffix.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Rodar o gerador de código (`rexglue` / `XenonRecomp` / `XenosRecomp`) e verificar compilação limpa sem funções/branches não resolvidos.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
