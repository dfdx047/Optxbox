# X360-0495 — Perf Counter: flush imediato de CSV de telemetria para evitar perda de dados em crash

- **Categoria:** `diagnostico` (Diagnóstico e Telemetria)
- **Camada / Base:** ReXGlue SDK 0.10.0 (f5337cd + série Android)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0495-dragonblast-perf-csv-flush.patch](./X360-0495-dragonblast-perf-csv-flush.patch)

## O que corrige

Arquivo CSV de métricas de performance ficando vazio ou truncado quando o app fecha abruptamente.

**Arquivos alterados (1):** `src/core/perf/counter.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball: Raging Blast 1/2

## De onde veio

- `DragonBlast/patches/rexglue-sdk-android/0052-perf-csv-flush.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/diagnostico/X360-0495-dragonblast-perf-csv-flush/X360-0495-dragonblast-perf-csv-flush.patch
git apply <caminho-do-Optxbox>/patches/categorias/diagnostico/X360-0495-dragonblast-perf-csv-flush/X360-0495-dragonblast-perf-csv-flush.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
