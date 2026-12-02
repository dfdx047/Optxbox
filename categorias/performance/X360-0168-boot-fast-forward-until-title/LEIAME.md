# X360-0168 — Boot fast forward until title

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0168-boot-fast-forward-until-title.patch](./X360-0168-boot-fast-forward-until-title.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `game_data_root`: Override game data path

**Notas técnicas presentes no código do patch:**
- 0168 (src/system/runtime.cpp)
- 0168: o arranque acelerado acaba quando o jogo abre o video do titulo.
- Project SwordMan (0168): as logos do arranque do MGR sao imagens desenhadas pelo jogo
- (~26 s), nao videos. Com swordman_boot_fast_forward > 1 o relogio do guest corre essa vez
- mais depressa desde o arranque ate o jogo abrir o video do titulo

**Arquivos alterados (2):** `src/kernel/xboxkrnl/xboxkrnl_io.cpp`, `src/system/runtime.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0168-boot-fast-forward-until-title.patch` (nº original `0168`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0168-boot-fast-forward-until-title.patch` (nº original `0168`, commit `c28964c`, 2026-10-23)
- **Dragon-Burst**: `patches/0168-boot-fast-forward-until-title.patch` (nº original `0168`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0166, X360-0167`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/kernel/xboxkrnl/xboxkrnl_io.cpp:66; erro: src/kernel/xboxkrnl/xboxkrnl_io.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0166` (`skip-movies-by-name`), `X360-0167` (`skip-movies-relative-to-folder`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0168-boot-fast-forward-until-title/X360-0168-boot-fast-forward-until-title.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0168-boot-fast-forward-until-title/X360-0168-boot-fast-forward-until-title.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0168`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_boot_fast_forward`, `swordman_boot_fast_forward_until`, `swordman_boot_fast_forward_max_seconds`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
