# X360-0177 — Critical section spin cvar

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0177-critical-section-spin-cvar.patch](./X360-0177-critical-section-spin-cvar.patch)

## O que corrige

**CVars definidas:** `swordman_cs_spin`

**Notas técnicas presentes no código do patch:**
- 0177 (SwordMan): RtlEnterCriticalSection's spin before it sleeps. The game's count is x256 tight CAS rounds, which
- on the RP5 is 14% of MGR's job workers (simpleperf, 23/10) while the lock is held by another worker.

**Arquivos alterados (1):** `src/kernel/xboxkrnl/xboxkrnl_rtl.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: ProjectSwordMan/docs/RENUT_ANDROID.md#L147, ProjectSwordMan/docs/RENUT_ANDROID.md#L166)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/RENUT_ANDROID.md#L147, ProjectSwordMan/docs/RENUT_ANDROID.md#L166)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0177-critical-section-spin-cvar.patch` (nº original `0177`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0177-critical-section-spin-cvar.patch` (nº original `0177`, commit `e8d2b49`, 2026-10-23)
- **Dragon-Burst**: `patches/0177-critical-section-spin-cvar.patch` (nº original `0177`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0177-critical-section-spin-cvar/X360-0177-critical-section-spin-cvar.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0177-critical-section-spin-cvar/X360-0177-critical-section-spin-cvar.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_cs_spin`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
