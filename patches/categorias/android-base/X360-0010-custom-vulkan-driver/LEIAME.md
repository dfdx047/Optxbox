# X360-0010 — Custom vulkan driver

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0010-custom-vulkan-driver.patch](./X360-0010-custom-vulkan-driver.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_log_debug_messages`: Log Vulkan debug messages

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: assume a posse de um handle ja aberto por outro meio (por
- exemplo, o driver Vulkan carregado pelo libadrenotools).
- DBZ3-Android: driver Vulkan alternativo (por exemplo Turnip/Mesa) carregado
- com o libadrenotools. A app (MainActivity) copia o .so para a pasta interna e
- define REX_VULKAN_DRIVER_DIR e REX_VULKAN_DRIVER_NAME; sem essas variaveis usa-se

**Arquivos alterados (3):** `include/rex/platform/dynlib.h`, `src/core/dynlib_posix.cpp`, `src/ui/vulkan/vulkan_instance.cpp`

## Onde funcionou

Drivers: Mesa Turnip, Driver Vulkan do sistema *(evidência: ProjectSwordMan/docs/RENUT_ANDROID.md#L104)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: ProjectSwordMan/docs/RENUT_ANDROID.md#L104)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0009-custom-vulkan-driver.patch` (nº original `0009`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0009-custom-vulkan-driver.patch` (nº original `0009`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0009-custom-vulkan-driver.patch` (nº original `0009`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0009-custom-vulkan-driver.patch` (nº original `0009`, commit `2cfd971`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0009-custom-vulkan-driver.patch (3688 B): diff diferente (-6 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0010-custom-vulkan-driver/X360-0010-custom-vulkan-driver.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0010-custom-vulkan-driver/X360-0010-custom-vulkan-driver.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
