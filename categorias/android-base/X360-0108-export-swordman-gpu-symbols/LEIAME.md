# X360-0108 — Export swordman gpu symbols

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0108-export-swordman-gpu-symbols.patch](./X360-0108-export-swordman-gpu-symbols.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0108: a rexgpu-xenos compila com visibilidade escondida; estas duas sao para o app.

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DarkSoulsAndroid**: `patches/0108-export-swordman-gpu-symbols.patch` (nº original `0108`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0108-export-swordman-gpu-symbols.patch` (nº original `0108`, commit `2c5413a`, 2026-10-20)
- **Dragon-Burst**: `patches/0108-export-swordman-gpu-symbols.patch` (nº original `0108`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+47)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:122; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+42 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0108-export-swordman-gpu-symbols/X360-0108-export-swordman-gpu-symbols.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0108-export-swordman-gpu-symbols/X360-0108-export-swordman-gpu-symbols.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0108`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
