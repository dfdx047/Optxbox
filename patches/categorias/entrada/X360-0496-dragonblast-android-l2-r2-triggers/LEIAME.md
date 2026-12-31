# X360-0496 — Entrada Android: suporte correto a gatilhos analógicos L2/R2 em gamepads Android (ex.: Retroid Pocket 5)

- **Categoria:** `entrada` (Entrada (Controles, Toque, Vibração))
- **Camada / Base:** ReXGlue SDK 0.10.0 (f5337cd + série Android)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0496-dragonblast-android-l2-r2-triggers.patch](./X360-0496-dragonblast-android-l2-r2-triggers.patch)

## O que corrige

Gatilhos L2/R2 de controles Android não respondendo ou sem eixo analógico mapeado corretamente no ReXGlue.

**Arquivos alterados (0):** (ver arquivo `.patch`)

## Onde funcionou

Retroid Pocket 5 (SD865 / Adreno 650)

## Jogos

Dragon Ball: Raging Blast 1/2

## De onde veio

- `DragonBlast/patches/rexglue-sdk-android/0053-android-l2-r2-triggers.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/entrada/X360-0496-dragonblast-android-l2-r2-triggers/X360-0496-dragonblast-android-l2-r2-triggers.patch
git apply <caminho-do-Optxbox>/patches/categorias/entrada/X360-0496-dragonblast-android-l2-r2-triggers/X360-0496-dragonblast-android-l2-r2-triggers.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
