# X360-0482 — PPC Intrinsics: corrigir deslocamento de bits em simde_mm_vsl e simde_mm_vsr

- **Categoria:** `cpu-armv8.0` (CPU ARMv8.0-a / NEON / PPC)
- **Camada / Base:** ReXGlue SDK (465f9ef)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0482-bonfire-ppc-fix-simde-vsl-vsr-bit-shift-intrinsics.patch](./X360-0482-bonfire-ppc-fix-simde-vsl-vsr-bit-shift-intrinsics.patch)

## O que corrige

Corrupção de bits em operações vetoriais AltiVec vsl/vsr traduzidas via SIMDe em ARM64.

**Arquivos alterados (1):** `include/rex/ppc/intrinsics.h`

## Onde funcionou

não documentado

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0204-ppc-fix-simde_mm_vsl-and-simde_mm_vsr-bit-shift-intr.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/cpu-armv8.0/X360-0482-bonfire-ppc-fix-simde-vsl-vsr-bit-shift-intrinsics/X360-0482-bonfire-ppc-fix-simde-vsl-vsr-bit-shift-intrinsics.patch
git apply <caminho-do-Optxbox>/patches/categorias/cpu-armv8.0/X360-0482-bonfire-ppc-fix-simde-vsl-vsr-bit-shift-intrinsics/X360-0482-bonfire-ppc-fix-simde-vsl-vsr-bit-shift-intrinsics.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
