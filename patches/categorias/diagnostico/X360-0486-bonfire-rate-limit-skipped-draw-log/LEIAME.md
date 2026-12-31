# X360-0486 — Vulkan CommandProcessor: aplicar rate-limit ao log de draws ignorados para evitar overhead de I/O

- **Categoria:** `diagnostico` (Diagnóstico e Telemetria)
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0209)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0486-bonfire-rate-limit-skipped-draw-log.patch](./X360-0486-bonfire-rate-limit-skipped-draw-log.patch)

## O que corrige

Spam de logs de skipped draws no logcat consumindo CPU e causando stutters em tempo real.

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0210-bonfire-p2-rate-limit-skipped-draw-log.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/diagnostico/X360-0486-bonfire-rate-limit-skipped-draw-log/X360-0486-bonfire-rate-limit-skipped-draw-log.patch
git apply <caminho-do-Optxbox>/patches/categorias/diagnostico/X360-0486-bonfire-rate-limit-skipped-draw-log/X360-0486-bonfire-rate-limit-skipped-draw-log.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
