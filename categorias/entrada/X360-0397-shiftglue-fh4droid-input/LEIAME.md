# X360-0397 — Shiftglue fh4droid input

- **Categoria:** `entrada` (Entrada (toque, gamepad, vibração, teclado))
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0397-shiftglue-fh4droid-input.patch](./X360-0397-shiftglue-fh4droid-input.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `fh4droid_pad_inner`: FH4Droid physical controller calibration
- `fh4droid_pad_outer`: FH4Droid physical controller calibration
- `fh4droid_pad_curve`: FH4Droid physical controller calibration
- `fh4droid_trigger_inner`: FH4Droid physical controller calibration
- `fh4droid_trigger_outer`: FH4Droid physical controller calibration

**Notas técnicas presentes no código do patch:**
- Physical calibration must not alter host-menu navigation.
- Optional calibration applies only to physical gamepads, leaving host
- menu navigation, synthetic touch input and racing-wheel shaping intact.

**Arquivos alterados (2):** `include/rex/input/input_driver.h`, `src/input/sdl/sdl_input_driver.cpp`

## Onde funcionou

não documentado

## Jogos

Forza Horizon (Xbox 360)

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-fh4droid-input.patch` (sem numeração, commit `e175e354`, 2026-11-09)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/input/input_driver.h:84; erro: include/rex/input/input_driver.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0397-shiftglue-fh4droid-input/X360-0397-shiftglue-fh4droid-input.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0397-shiftglue-fh4droid-input/X360-0397-shiftglue-fh4droid-input.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `fh4droid_pad_inner`, `fh4droid_pad_outer`, `fh4droid_pad_curve`, `fh4droid_trigger_inner`, `fh4droid_trigger_outer`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
