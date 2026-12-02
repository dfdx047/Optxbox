# X360-0114 — Ps fp16 relaxed precision

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0114-ps-fp16-relaxed-precision.patch](./X360-0114-ps-fp16-relaxed-precision.patch)

## O que corrige

**CVars definidas:** `swordman_ps_fp16`

**Notas técnicas presentes no código do patch:**
- 0114: acrescenta OpDecorate <id> RelaxedPrecision aos resultados float da aritmetica de um
- fragment shader. Os valores que chegam (por qualquer cadeia de operacoes) a coordenadas de
- amostragem, ao Dref ou ao gl_FragDepth ficam em precisao total. So mexe em decoracoes.
- Instrucoes com tipo + resultado: as aritmeticas float que podem ser relaxadas.
- Que instrucoes tem tipo+resultado (para o mapa de definicoes): as aritmeticas acima e as de

**Arquivos alterados (1):** `src/graphics/vulkan/shader.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DarkSoulsAndroid**: `patches/0114-ps-fp16-relaxed-precision.patch` (nº original `0114`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0114-ps-fp16-relaxed-precision.patch` (nº original `0114`, commit `a9c7a5d`, 2026-10-21)
- **Dragon-Burst**: `patches/0114-ps-fp16-relaxed-precision.patch` (nº original `0114`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0114-ps-fp16-relaxed-precision/X360-0114-ps-fp16-relaxed-precision.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0114-ps-fp16-relaxed-precision/X360-0114-ps-fp16-relaxed-precision.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_ps_fp16`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
