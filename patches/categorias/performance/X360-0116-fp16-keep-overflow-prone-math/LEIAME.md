# X360-0116 — Fp16 keep overflow prone math

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0116-fp16-keep-overflow-prone-math.patch](./X360-0116-fp16-keep-overflow-prone-math.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0116: contas que estouram o fp16 (maximo 65504) com vetores do mundo/vista - dot,
- comprimentos, normalizacoes, raizes, potencias, exp/log e divisoes - ficam em precisao
- total, com tudo o que chega a elas (no RG Cube o Raiden saia branco com o 0114).

**Arquivos alterados (1):** `src/graphics/vulkan/shader.cpp`

## Onde funcionou

Aparelhos: Anbernic RG Cube (Mali-G57)

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0116-fp16-keep-overflow-prone-math.patch` (nº original `0116`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0116-fp16-keep-overflow-prone-math.patch` (nº original `0116`, commit `b13665c`, 2026-10-21)
- **Dragon-Burst**: `patches/0116-fp16-keep-overflow-prone-math.patch` (nº original `0116`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0114`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/shader.cpp:109; erro: src/graphics/vulkan/shader.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0114` (`ps-fp16-relaxed-precision`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0116-fp16-keep-overflow-prone-math/X360-0116-fp16-keep-overflow-prone-math.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0116-fp16-keep-overflow-prone-math/X360-0116-fp16-keep-overflow-prone-math.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0116`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
