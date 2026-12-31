# X360-0336 — Zandatsu (Android, Mali Phase 5A): FP16 half-precision FSR 1 RCAS (FSR_RCAS_H) matching EASU (ren...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0336-fsr-rcas-fp16.patch](./X360-0336-fsr-rcas-fp16.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Mali Phase 5A): FP16 half-precision FSR 1 RCAS (FSR_RCAS_H) matching EASU (renut/0021).


> Zandatsu (Android, Mali Phase 5A): FP16 half-precision FSR 1 RCAS (FSR_RCAS_H) matching EASU (renut/0021).
> Without -enable-16bit-types ffx_a.h maps AH* to min16float (SPIR-V RelaxedPrecision), doubling ALU throughput
> and halving register pressure on Mali and Adreno without requiring shaderFloat16.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/shaders/host/present_rcas_ps.hlsl`

## Onde funcionou

GPUs: Adreno, ARM Mali

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0052-fsr-rcas-fp16.patch` (nº original `0052`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0052-fsr-rcas-fp16.patch` (nº original `0052`, commit `b78c041`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/shaders/host/present_rcas_ps.hlsl: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0336-fsr-rcas-fp16/X360-0336-fsr-rcas-fp16.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0336-fsr-rcas-fp16/X360-0336-fsr-rcas-fp16.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0052`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
