# X360-0490 — ZeroFG 4x: geração de quadros 4x por pontos médios encadeados (chained midpoints)

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0214)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0490-bonfire-zerofg-4x-chained-midpoints.patch](./X360-0490-bonfire-zerofg-4x-chained-midpoints.patch)

## O que corrige

Suporte a multiplicação 4x de FPS via interpolação encadeada de pontos médios em telas de 120 Hz+.

**Arquivos alterados (2):** `include/rex/ui/vulkan/presenter.h`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

AYN Odin 3; Retroid Pocket 5 (SD865 / Adreno 650)

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0215-bonfire-zerofg-4x-chained-midpoints.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/frame-gen/X360-0490-bonfire-zerofg-4x-chained-midpoints/X360-0490-bonfire-zerofg-4x-chained-midpoints.patch
git apply <caminho-do-Optxbox>/patches/categorias/frame-gen/X360-0490-bonfire-zerofg-4x-chained-midpoints/X360-0490-bonfire-zerofg-4x-chained-midpoints.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
