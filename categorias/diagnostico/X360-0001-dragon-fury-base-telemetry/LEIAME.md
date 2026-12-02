# X360-0001 — Dragon fury base telemetry

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0001-dragon-fury-base-telemetry.patch](./X360-0001-dragon-fury-base-telemetry.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_allow_present_mode_immediate`: Allow immediate present mode (no vsync)
- `vulkan_allow_present_mode_mailbox`: Allow mailbox present mode (triple buffering)

**Notas técnicas presentes no código do patch:**
- DBZ3 (v1.4.1): tiempo total (us) del command processor dormido en WAIT_REG_MEM.
- Dragon Burst: lo lee la linea `perf` del backend Vulkan (Android).
- DBZ3 (v1.4.1): microssegundos que o command processor passa a dormir em WAIT_REG_MEM
- (a espera de que o guest escreva um registo/memoria). Lido pela linha `perf`.
- DBZ3 (v1.4.1): la misma telemetria que en D3D12 para Vulkan (y por tanto Linux): fps

**Arquivos alterados (4):** `include/rex/graphics/command_processor.h`, `src/graphics/command_processor.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: DarkSoulsAndroid/README.md#L300, Dragon-Burst/docs/ESTADO.md#L9, Dragon-Burst/docs/ESTADO.md#L165)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0000-dragon-fury-base-telemetry.patch` (nº original `0000`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0000-dragon-fury-base-telemetry.patch` (nº original `0000`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0000-dragon-fury-base-telemetry.patch` (nº original `0000`, commit `cb17b08`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0001-dragon-fury-base-telemetry/X360-0001-dragon-fury-base-telemetry.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0001-dragon-fury-base-telemetry/X360-0001-dragon-fury-base-telemetry.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_allow_present_mode_immediate`, `vulkan_allow_present_mode_mailbox`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
