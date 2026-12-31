# X360-0493 — POSIX Exception Handler: evitar spin infinito e registrar PC da instrução com falha

- **Categoria:** `diagnostico` (Diagnóstico e Telemetria)
- **Camada / Base:** ReXGlue SDK 0.10.0 (f5337cd + série Android)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0493-dragonblast-exception-handler-no-spin-log-pc.patch](./X360-0493-dragonblast-exception-handler-no-spin-log-pc.patch)

## O que corrige

App travando silenciosamente em loop infinito dentro do exception handler POSIX sem registrar o endereço PC do crash.

**Arquivos alterados (1):** `src/core/exception_handler_posix.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball: Raging Blast 1/2

## De onde veio

- `DragonBlast/patches/rexglue-sdk-android/0050-exception-handler-no-spin-and-log-pc.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/diagnostico/X360-0493-dragonblast-exception-handler-no-spin-log-pc/X360-0493-dragonblast-exception-handler-no-spin-log-pc.patch
git apply <caminho-do-Optxbox>/patches/categorias/diagnostico/X360-0493-dragonblast-exception-handler-no-spin-log-pc/X360-0493-dragonblast-exception-handler-no-spin-log-pc.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
