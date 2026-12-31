# X360-0491 — DRS: escalonamento dinâmico de resolução de desenho por percentual (Dynamic Resolution Scaling)

- **Categoria:** `performance` (Performance, Pacing e Renderização)
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0215)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0491-bonfire-drs-dynamic-draw-resolution-percent.patch](./X360-0491-bonfire-drs-dynamic-draw-resolution-percent.patch)

## O que corrige

Quedas de FPS em cenas pesadas de GPU onde resolução fixa excede o orçamento de frametime mobile.

**Arquivos alterados (0):** (ver arquivo `.patch`)

## Onde funcionou

Xiaomi Mi A3 (SD665 / Adreno 610); Anbernic RG Cube (Mali-G57); Retroid Pocket 5 (SD865 / Adreno 650); AYN Odin 3

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0216-bonfire-drs-dynamic-draw-resolution-percent.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/performance/X360-0491-bonfire-drs-dynamic-draw-resolution-percent/X360-0491-bonfire-drs-dynamic-draw-resolution-percent.patch
git apply <caminho-do-Optxbox>/patches/categorias/performance/X360-0491-bonfire-drs-dynamic-draw-resolution-percent/X360-0491-bonfire-drs-dynamic-draw-resolution-percent.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
