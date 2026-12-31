# X360-0403 — Shiftglue fh4droid zz validation

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0403-shiftglue-fh4droid-zz-validation.patch](./X360-0403-shiftglue-fh4droid-zz-validation.patch)

## O que corrige

**Arquivos alterados (1):** `src/ui/vulkan/vulkan_instance.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-fh4droid-zz-validation.patch` (sem numeração, commit `e175e354`, 2026-11-09)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/ui/vulkan/vulkan_instance.cpp:408; erro: src/ui/vulkan/vulkan_instance.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0403-shiftglue-fh4droid-zz-validation/X360-0403-shiftglue-fh4droid-zz-validation.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0403-shiftglue-fh4droid-zz-validation/X360-0403-shiftglue-fh4droid-zz-validation.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
