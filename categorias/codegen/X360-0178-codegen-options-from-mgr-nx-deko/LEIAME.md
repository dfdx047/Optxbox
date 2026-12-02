# X360-0178 — # 0178 (SwordMan): the code generator options of mgr-nx-deko (third_party/mgr-nx-deko/patches/rex...

- **Categoria:** `codegen` (Codegen (ReXGlue / XenonRecomp / XenosRecomp))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0178-codegen-options-from-mgr-nx-deko.patch](./X360-0178-codegen-options-from-mgr-nx-deko.patch)

## O que corrige

**Resumo documentado no patch:** # 0178 (SwordMan): the code generator options of mgr-nx-deko (third_party/mgr-nx-deko/patches/rexglue-sdk-v0.10.0.patch,


> # 0178 (SwordMan): the code generator options of mgr-nx-deko (third_party/mgr-nx-deko/patches/rexglue-sdk-v0.10.0.patch,
> # only src/codegen, include/rex/codegen, include/rex/ppc and resources/templates/codegen). Every option is off by
> # default; mgr_codegen.toml turns them on one at a time. GPL-3.0 (the port), BSD-3-Clause (the SDK).

**CVars definidas:** `register_shard_span_bytes`

**Arquivos alterados (29):** `include/rex/codegen/config.h`, `include/rex/ppc/context.h`, `include/rex/ppc/diet_ops.h`, `include/rex/ppc/intrinsics.h`, `resources/templates/codegen/dll_targets_cmake.inja`, `resources/templates/codegen/pch_h.inja`, `resources/templates/codegen/register_cpp.inja`, `resources/templates/codegen/register_shard_cpp.inja` (+21 arquivos)

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0178-codegen-options-from-mgr-nx-deko.patch` (nº original `0178`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0178-codegen-options-from-mgr-nx-deko.patch` (nº original `0178`, commit `99bdbef`, 2026-10-24)
- **Dragon-Burst**: `patches/0178-codegen-options-from-mgr-nx-deko.patch` (nº original `0178`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0178-codegen-options-from-mgr-nx-deko/X360-0178-codegen-options-from-mgr-nx-deko.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0178-codegen-options-from-mgr-nx-deko/X360-0178-codegen-options-from-mgr-nx-deko.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `register_shard_span_bytes`. Rodar o gerador de código (`rexglue` / `XenonRecomp` / `XenosRecomp`) e verificar compilação limpa sem funções/branches não resolvidos.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
