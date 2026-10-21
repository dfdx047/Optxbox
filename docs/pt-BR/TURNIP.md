# Turnip (Mesa) no Android: Guia de Suporte

[English](../en/TURNIP.md) · **Português (Brasil)**

Este documento reúne o que um port Android derivado do Xenia precisa saber para suportar o Mesa Turnip,
o driver Vulkan de código aberto para GPUs Adreno (freedreno): que chips Snapdragon ele suporta e com
que builds, como carregá-lo sem root, as variáveis de ambiente que mudam o seu comportamento, os
limites que importam para um backend do Xenia, como outros emuladores o expõem e o que o Dragon Burst
faz com tudo isso. Ele complementa as notas sobre drivers em [GUIA_DE_PORT.md](GUIA_DE_PORT.md) e o
log de início em [DIAGNOSTICO.md](DIAGNOSTICO.md).

## Sumário

0. [Regra: otimizar para o Turnip no Adreno](#0-regra-otimizar-para-o-turnip-no-adreno)
1. [GPUs suportadas e o mapeamento de SoC](#1-gpus-suportadas-e-o-mapeamento-de-soc)
2. [Carregando o Turnip sem root](#2-carregando-o-turnip-sem-root)
3. [Variáveis de ambiente e identificadores](#3-variáveis-de-ambiente-e-identificadores)
4. [Limitações relevantes para um backend Vulkan derivado do Xenia](#4-limitações-relevantes-para-um-backend-vulkan-derivado-do-xenia)
5. [Emuladores que trazem ou suportam o Turnip](#5-emuladores-que-trazem-ou-suportam-o-turnip)
6. [Recomendações para o Dragon Burst (baseado no Xenia)](#6-recomendações-para-o-dragon-burst-baseado-no-xenia)
7. [O que o Dragon Burst faz (2026-10-16)](#7-o-que-o-dragon-burst-faz-2026-10-16)

10. [Correções de driver do XenDroid (2026-10-21)](#10-correções-de-driver-do-xendroid-2026-10-21)
---

Compilado em 2026-10-16. Cada fato traz um link para a fonte. Os itens marcados **[NÃO VERIFICADO]** não puderam ser confirmados numa fonte primária durante esta pesquisa. Isso inclui conhecimento geral e relatos de segunda mão.

**Ressalva sobre as fontes:** o gitlab.freedesktop.org e os arquivos de código brutos do GitHub estavam bloqueados por regras de robots/proxy durante esta pesquisa. O código do Mesa foi lido pelo espelho do AOSP (`android.googlesource.com/platform/external/mesa3d`, branch `main`). Esse espelho pode estar semanas ou meses atrás do `main` do Mesa. Por exemplo, `nobinmerging`, que a documentação do Mesa lista, não existe no `tu_util.cc` dele. Confira no upstream antes de confiar em listas exatas de flags ou em limites.

## 0. Regra: otimizar para o Turnip no Adreno

Decidido em 2026-10-20, a partir do Project SwordMan e para todos os ports depois dele:

- **As otimizações são feitas para o Turnip no Adreno.** Os ports anteriores (Dragon Fury, Dragon
  Burst) foram ajustados no driver da Qualcomm do sistema. Do SwordMan em diante, toda medição,
  autoteste e otimização no Adreno é feita no Turnip, e um problema do Turnip (imagem errada,
  `VK_ERROR_DEVICE_LOST`, crash no arranque) é um bug a corrigir no port até o Turnip ficar 100%.
- **O driver da Qualcomm continua disponível.** Ele segue como opção na aba Drivers e funciona como
  antes; só não é o alvo das otimizações.
- **Sem troca silenciosa de driver.** O jogo nunca volta sozinho ao driver do sistema: a proteção
  antiga fazia isso depois de um crash cedo e deixou os testes do RP5 um dia inteiro no driver da
  Qualcomm sem ninguém perceber (um crash 20 s depois do arranque, uma corrida do runtime, tinha
  marcado o Turnip como falho para sempre enquanto o launcher ainda o mostrava como ativo).
- **Fallback com o consentimento do usuário depois de 3 arranques falhos.** O launcher conta os
  arranques seguidos que fecharam antes do primeiro frame com o Turnip ativo (um arquivo pequeno que
  os dois processos leem, zerado pelo jogo nos primeiros frames e por qualquer troca de driver). A
  partir do 3º, o aviso de erro diz que o Turnip não conseguiu abrir o jogo, oferece **Usar o driver
  do sistema** (um toque) ou outra versão do Turnip e pede o log (Salvar log + Discord), porque este
  port é otimizado para o Turnip.
- **Registre o driver em uso** no log do app em toda sessão, para o log provar que driver rodou.
- Aparelhos de teste: um Adreno 6xx no Turnip (Retroid Pocket 5, SD865 / Adreno 650) e uma Mali (RG
  Cube, Mali-G57). A seção 6.1 abaixo é a recomendação da pesquisa anterior (driver do sistema por
  padrão); nos nossos ports o padrão no Adreno é o Turnip.

---

## 1. GPUs suportadas e o mapeamento de SoC

### 1.1 O que diz o upstream

- A documentação do Mesa ainda descreve o Turnip como "a Vulkan 1.3 driver for Adreno 6xx GPUs", com a lista de chips em `src/freedreno/common/freedreno_devices.py`. A página da documentação está atrás do código. Fonte: https://docs.mesa3d.org/drivers/freedreno.html
- A6xx é dividido em subgerações: `a6xx_gen1_low` (605/608/610/612), `gen1` (615/616/618/619/620/630), `gen2` (640/680), `gen3` (650, FD621), `gen4` (variantes do A635, como o 7c+ Gen 3 e o FD643, além de 660, FD644 ("called A662 in kgsl"), FD663 e 690). 605, 608 e 612 estão marcados "TODO: Test it, based only on libwrapfake dumps". O 690 tem `broken_ds_ubwc_quirk`. Fonte: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/common/freedreno_devices.py
- A7xx no mesmo arquivo: FD725 (a7xx_gen1, `cmdbuf_start_a725_quirk`), FD730 (gen1), FD735 (gen2, `enable_tp_ubwc_flag_hint`), FD740 (gen2), X1-85, X1-45 e FDA32 (G3x Gen 2). Existe um template `a7xx_gen3`. A página do espelho foi cortada antes de aparecerem os chips que o usam. Fonte: a mesma URL.
- O suporte a A730/A740 entrou no Mesa 23.3 (set. 2023), de início sem GMEM. Fonte: https://www.phoronix.com/news/TURNIP-Vulkan-Adreno-A700
- O GMEM do A7xx foi adicionado no MR 26461 e, na época, testado só no A740. Fonte: https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/26461/commits
- O suporte ao A750 veio pelo MR 26934 "turnip: A750 support (sysmem)", de Danylo Piliaiev. Ele desligou o EXT_fragment_density_map no A750 e foi usado para colocar o SM8650 em funcionamento. Fontes: https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/26934 e https://lkml.iu.edu/hypermail/linux/kernel/2402.2/00423.html. A versão exata do Mesa que o contém (supostamente a 24.1) está **[NÃO VERIFICADO]**. Na FOSDEM 2024 o A750 estava "under review". Fonte: https://archive.fosdem.org/2024/events/attachments/fosdem-2024-2033-turnip-update-on-open-source-vulkan-driver-for-adreno-gpus/slides/22737/Update_on_Open_Source_Vulkan_Driver_for_Adreno_gqrqgmC.pdf
- O ray query está ativo para "Adreno 740 and newer" desde o Mesa 25.0. Fonte: https://www.phoronix.com/news/Mesa-TURNIP-VK_KHR_ray_query
- O Turnip é compilado por padrão para AArch64 desde o Mesa 25.1 ("stable enough"). Fonte: https://www.phoronix.com/news/Mesa-25.1-Turnip-ARM64-Default
- O suporte do Turnip ao Adreno Gen 8 foi integrado no Mesa 26.0 (jan. 2026), com foco no Snapdragon X2 Elite e no 8 Elite Gen 5 (A840). O VRS está desligado no Gen 8 porque "some issues are still being worked through". Fontes: https://www.phoronix.com/news/Mesa-26.0-Adreno-Gen-8-Graphics e https://www.phoronix.com/news/Freedreno-Lands-Adreno-Gen-8
- A Collabora (set. 2026) diz que o Turnip tem como alvo as séries Adreno 600, 700 e 800. A conformância Vulkan 1.3 do A6xx foi feita no Android, e o Turnip está sendo integrado ao `external/mesa3d` do AOSP. Fonte: https://www.collabora.com/news-and-blog/news-and-events/mesa-on-android-how-we-brought-turnip,-skiavk,-and-cuttlefish-to-ci.html
- **Fora do upstream, só com patch:** A710/A720/A722 precisam de patches fora da árvore (`a710-720.py`). São só sysmem ou instáveis. Fontes: https://github.com/The412Banner/Banners-Turnip e https://github.com/whitebelyash/freedreno_turnip-CI/releases. Issue upstream do A710: https://gitlab.freedesktop.org/mesa/mesa/-/issues/10575
- **Peças A8xx de celular (810/812/825/829/830) no Android:** dependem dos patches `turnip/gen8` e `tu8_kgsl` do whitebelyash. O A830 tem GMEM com falhas ("write page faults", então use `TU_DEBUG=sysmem`). O A810 é "very slow" e o A812 não foi testado. Fonte: https://github.com/whitebelyash/freedreno_turnip-CI/releases
- O estado upstream do A830, A825, A829 e A810 está **[NÃO VERIFICADO]**. A Phoronix cita só o A840 e o X2-85.
- O A613 foi adicionado por patch no whitebelyash Mainline v30. O seu estado upstream está **[NÃO VERIFICADO]**. O A732 (7+ Gen 3) e o A702 não têm suporte confirmado no Turnip: **[NÃO VERIFICADO / considere sem suporte]**.

### 1.2 Tabela de SoCs

Fontes das colunas de SoC para GPU: https://en.wikipedia.org/wiki/List_of_Qualcomm_Snapdragon_systems_on_chips e https://en.wikipedia.org/wiki/Adreno. `Build.SOC_MODEL` existe a partir da API 31 (Android 12) e costuma devolver a peça base sem o sufixo `-AB` ou `-AC`, por exemplo "SM8250" tanto para o 865 quanto para o 870. Esse comportamento está **[NÃO VERIFICADO]**: registre a string bruta e compare por prefixo.

Notas sobre as colunas:
- **Estado upstream:** S = estável/upstream, E = experimental ou só com patch, U = sem suporte/desconhecido.
- **Builds que o pessoal usa:** o que a comunidade recomenda. "Mainline" quer dizer builds simples do Mesa main, como K11MCH1, StevenMXZ, Banners A6xx/A7xx padrão ou MrPurple Txx.

| SOC_MODEL | Nome comercial | Adreno | Geração Turnip | Estado upstream | Builds que o pessoal usa |
|---|---|---|---|---|---|
| SDM845 | 845 / 850 | 630 | a6xx gen1 | S | Mainline |
| SM8150 | 855/855+/860 | 640 | a6xx gen2 | S | Mainline |
| SM8250 | 865/865+/870 | 650 | a6xx gen3 | S | MrPurple T19, K11MCH1 v24.3.0 R9v2 [1]; o NetherSX2 usa um 24.1.0 R18 a6xx modificado [2] |
| SM8350 | 888 | 660 | a6xx gen4 | S | Mainline |
| SM7325 | 778G/782G | 642L | a6xx gen4 (família A635) **[mapeamento NÃO VERIFICADO]** | S | Mainline |
| SM7350 | 780G | 642 | a6xx gen4? **[NÃO VERIFICADO]** | S? | Mainline |
| SM7450 | 7 Gen 1 | 644 | a6xx gen4 (FD644) | S | Mainline |
| SM7250 | 765/765G/768G | 620 | a6xx gen1 | S | Mainline |
| SM7150 / SM7125 | 730G/732G/720G | 618 | a6xx gen1 | S | Mainline |
| SDM710/712, SDM670 | 710/712, 670 | 616, 615 | a6xx gen1 | S | Mainline |
| SM6150 | 675/678 | 612 | gen1_low (não testado) | E | Mainline |
| SM6115/SM6125/SM6225/SM4250 | 662/665/680/460 | 610 | gen1_low | S | MrPurple T19 [2] |
| SM6350, SM6375, SM4350, SM4375, SM7225 | 690, 695, 480, 4 Gen 1, 750G | 619L/619 | a6xx gen1 | S | Mainline |
| SM4450 | 4 Gen 2 | 613 | só com patch | E | whitebelyash v30+ |
| SM8450 / SM8475 | 8 Gen 1 / 8+ Gen 1 | 730 | a7xx gen1 | S | Mainline (24.1.0 R17 segundo usuários [3]) |
| SM7475 | 7+ Gen 2 | 725 | a7xx gen1 | S | Mainline |
| SM8550 | 8 Gen 2 | 740 | a7xx gen2 | S | Mainline, MrPurple T30, StevenMXZ 26.3.0 R4 [1]; falha da One UI: `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` [4] |
| SM8635 | 8s Gen 3 | 735 | a7xx gen2 | S | Mainline |
| SM8650 | 8 Gen 3 | 750 | a7xx gen3 | S | Mainline, "Balemuni Apex" [1] |
| SM7675 | 7+ Gen 3 | 732 | nenhuma confirmada | U **[NÃO VERIFICADO]** | Qualcomm de fábrica |
| SM6450 / SM6475 / SM7435 | 6 Gen 1 / 6 Gen 3 / 7s Gen 2 | 710 | só com patch | E (gambiarras de sysmem/GMEM) | builds "Gmem" do K11MCH1, Banners A710/A720 [2][4] |
| SM7550 | 7 Gen 3 | 720 | só com patch | E | igual ao A710 |
| SM7750 | 7 Gen 4 | 722 | só com patch | E | whitebelyash v30+ (GMEM desligado) |
| SM6650 / SM7635 | 6 Gen 4 / 7s Gen 3 / 7s Gen 4 | 810 | patches gen8 | E ("very slow") | whitebelyash / StevenMXZ Gen8 |
| SM8735 | 8s Gen 4 | 825 | patches gen8 | E | whitebelyash / StevenMXZ Gen8 |
| SM8845 | 8 Gen 5 | 829 | patches gen8 | E | whitebelyash / StevenMXZ Gen8 |
| SM8750 | 8 Elite | 830 | patches gen8 (`a830v2 descriptor hack`) | E (falhas de GMEM, então use sysmem) | StevenMXZ Gen8 V36 [1], whitebelyash Stable v2 |
| SM8850 | 8 Elite Gen 5 | 840 | gen8 (upstream no 26.0 para msm) | E no Android/kgsl | StevenMXZ Gen8 V36 [1], whitebelyash Stable v2 |

Fontes da tabela:
- [1] https://www.joeysretrohandhelds.com/?p=9344 (set. 2026)
- [2] https://github.com/nckstwrt/NetherSX2-Turnip
- [3] https://redlib.hackliberty.org/r/EmulationOnAndroid/comments/1kgwlhg/turnip_2520_r4_is_out (relatos de usuários)
- [4] https://github.com/K11MCH1/AdrenoToolsDrivers/releases

---

## 2. Carregando o Turnip sem root

### 2.1 libadrenotools

O libadrenotools (bylaws, BSD-2-Clause) é "for apps, not end users". Fonte: https://github.com/bylaws/libadrenotools

- Ele suporta Android 9+ apenas em arm64. Recursos: carregamento de driver personalizado, ativação de BCn no driver de fábrica e redirecionamento de arquivos.
- Ponto de entrada, de https://raw.githubusercontent.com/bylaws/libadrenotools/master/include/adrenotools/driver.h:
  ```c
  void *adrenotools_open_libvulkan(int dlopenMode, int featureFlags, const char *tmpLibDir,
      const char *hookLibDir, const char *customDriverDir, const char *customDriverName,
      const char *fileRedirectDir, void **userMappingHandle);
  ```
  Devolve um handle de `libvulkan`. O `vkGetInstanceProcAddr` é obtido a partir desse handle.
- As flags são `ADRENOTOOLS_DRIVER_CUSTOM=1<<0`, `ADRENOTOOLS_DRIVER_FILE_REDIRECT=1<<1` e `ADRENOTOOLS_DRIVER_GPU_MAPPING_IMPORT=1<<2`. Fonte: https://raw.githubusercontent.com/bylaws/libadrenotools/master/include/adrenotools/priv.h
- Requisitos obrigatórios, dos comentários do header:
  - O app TEM de usar `useLegacyPackaging = true` (libs nativas extraídas).
  - `hookLibDir` TEM de ser igual a `getApplicationInfo().nativeLibraryDir`. Caso contrário, o driver de fábrica é carregado como reserva silenciosa, ou `vkEnumeratePhysicalDevices` devolve 0.
  - `customDriverDir` TEM de estar no armazenamento interno do app (por exemplo `/data/user/0/<pkg>/files/...`), não no sdcard, senão o dlopen dá EPERM.
  - `tmpLibDir` só é necessário na API < 29 (sem memfd).
- Outras funções: `adrenotools_set_turbo(bool)` força os clocks máximos, ainda dentro dos limites térmicos. `adrenotools_import_user_mem` e chamadas parecidas são só para o driver de fábrica (kgsl).
- Os .so de hook (compilados pelo CMake da biblioteca: hook principal, impl, hooks de file-redirect e de gsl-alloc) têm de ir no APK. Os nomes exatos dos arquivos estão **[NÃO VERIFICADO]**: confira os alvos do CMake.

### 2.2 Formato do pacote de driver

Um pacote de driver é um zip com `meta.json` mais o `.so`. Exemplo do builder do whitebelyash (https://github.com/whitebelyash/freedreno_turnip-CI/blob/main/turnip_builder.sh):

```json
{ "schemaVersion": 1, "name": "Mainline Turnip vX", "description": "...", "author": "...",
  "packageVersion": "1", "vendor": "Mesa", "driverVersion": "Vulkan 1.4.335",
  "minApi": 28, "libraryName": "libvulkan_freedreno.so" }
```

- O app descompacta o pacote no armazenamento interno e passa `libraryName` como `customDriverName`.
- `minApi` deve ser comparado com `Build.VERSION.SDK_INT`.
- Os pacotes de blob da Qualcomm usam o mesmo formato com outro `libraryName`, por exemplo `vulkan.adreno.so`. Esse nome está **[NÃO VERIFICADO]**.

### 2.3 Flags de build e backends de kernel

- Os builds Android para adrenotools usam `-Dplatforms=android -Dfreedreno-kmds=kgsl -Dplatform-sdk-version=…`. Fonte: o builder do whitebelyash acima.
- Escolha do backend em `tu_knl.cc` (https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_knl.cc):
  - **kgsl:** abre `/dev/kgsl-3d0`. É o kernel downstream de fábrica do Android.
  - **msm:** render node DRM com nome de driver "msm". É o kernel Linux upstream, por exemplo Armada/ROCKNIX no Odin 2 Mini.
  - **virtio_gpu:** native context DRM.
  - Um build só contém os backends escolhidos por `TU_HAS_KGSL`, `TU_HAS_MSM` e `TU_HAS_VIRTIO`.
- A Collabora confirma os três backends (msm, kgsl, virtio). Fonte: https://www.collabora.com/news-and-blog/news-and-events/mesa-on-android-how-we-brought-turnip,-skiavk,-and-cuttlefish-to-ci.html
- Consequência: um zip de adrenotools compilado só com kgsl não funciona num kernel msm (mainline), e vice-versa.
- O Gen8 no Android também precisa de `tu8_kgsl_26.patch`: detecção de UBWC do gralloc, a propriedade `disable_gmem`, registradores mágicos do A8xx e configurações do A810/825/829/830. Fonte: https://github.com/The412Banner/Banners-Turnip

### 2.4 Repositórios de builds de driver

- K11MCH1/AdrenoToolsDrivers: builds do Turnip mais blobs da Qualcomm extraídos (v837 do Quest 3, v840 dos Ray-Ban). Fonte: https://github.com/K11MCH1/AdrenoToolsDrivers/releases
- StevenMXZ/freedreno_turnip-CI: variantes A7xx, A7xx OneUI-glitch e A8xx, com os patches `8g2_ui_glitch.patch`, `tu8_kgsl_26.patch` e `tu_gen8.patch`. Fonte: https://github.com/StevenMXZ/freedreno_turnip-CI
- whitebelyash/freedreno_turnip-CI: builds Mainline (branch gen8) e Stable (26.2). Fonte: https://github.com/whitebelyash/freedreno_turnip-CI/releases
- The412Banner/Banners-Turnip: recompilado automaticamente a cada commit do Mesa. As variantes são A6xx/A7xx padrão, A710/A720/A722 e A8xx. Fonte: https://github.com/The412Banner/Banners-Turnip
- MrPurple666/purple-turnip: releases "Txx" (T19, T24, T28, T30). Não foi possível ler o README. Fonte: https://github.com/MrPurple666/purple-turnip
- Builds Weab-chan: **[NÃO VERIFICADO]**, nenhuma fonte primária encontrada.

---

## 3. Variáveis de ambiente e identificadores

### 3.1 Flags do TU_DEBUG

Separadas por vírgula. Os nomes das flags são literais do `tu_util.cc` no espelho do AOSP: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_util.cc. A documentação do Mesa lista `sysmem, gmem, nobin, forcebin, noubwc, nolrz, flushall, syncdraw, rast_order` como flags para isolar travamentos (https://docs.mesa3d.org/drivers/freedreno.html). A documentação não descreve cada flag, então as descrições abaixo estão **[NÃO VERIFICADO]**: baseiam-se na semântica das flags e no comportamento do código do Mesa como eu o conheço, não em citações.

| Flag | Efeito |
|---|---|
| `sysmem` | Força renderização direta (bypass/sysmem) em todos os render passes. Sem tiling. |
| `gmem` | Força renderização em tiles na GMEM quando possível. |
| `nobin` | GMEM sem o passe de binning do hardware. |
| `forcebin` | Força um passe de binning mesmo quando ele seria pulado. |
| `noubwc` | Desliga a compressão UBWC em todas as imagens. |
| `nolrz` / `nolrzfc` | Desliga o LRZ (rejeição antecipada por Z de baixa resolução) / o fast-clear do LRZ. |
| `flushall` | Faz flush e invalida os caches em volta de cada draw/blit. Lento, mas isola bugs de cache. |
| `syncdraw` | Espera ficar ocioso depois de cada draw. Isola travamentos. |
| `rast_order` | Força o comportamento de ordem de rasterização (ROA). |
| `perf` / `perfc` | Registra avisos de desempenho / ativa os contadores de desempenho. |
| `noconform` | Expõe features mesmo onde não são conformes. No `tu_device.cc` controla os limites de multiview e a apiVersion quando falta multiview em hardware. |
| `startup`, `nir`, `layout`, `bos`, `rd` | Saída de depuração: log de início, dump de NIR, dump do layout das imagens, dump de BOs. `rd` equivale a `FD_RD_DUMP=enable`. |
| `nomultipos`, `push_consts_per_stage`, `unaligned_store`, `log_skip_gmem_ops`, `dynamic`, `3d_load`, `fdm`, `hiprio`, `noconcurrentresolves`, `noconcurrentunresolves` | De nicho ou internas (`hiprio` = fila de alta prioridade). |
| `deck_emu` | Fora do upstream. Um patch nos builds K11MCH1 R7+ e gen8 que "anuncia um Steam Deck para que alguns jogos ativem as configurações correspondentes". Fonte: https://github.com/K11MCH1/AdrenoToolsDrivers/releases |

Variáveis relacionadas:
- `TU_DEBUG_FILE` define o TU_DEBUG a partir de um arquivo, com alternância em tempo de execução. `TU_AUTOTUNE_ALGO` aceita `bandwidth` (padrão), `profiled`, `profiled_imm`, `prefer_sysmem` e `prefer_gmem`. A documentação recomenda `prefer_*` em vez de `TU_DEBUG=sysmem/gmem` para ajuste de desempenho. `TU_AUTOTUNE_FLAGS` e `TU_BREADCRUMBS` também existem. Fonte: https://docs.mesa3d.org/drivers/freedreno.html
- `MESA_VK_ABORT_ON_DEVICE_LOSS=1` está documentada na mesma página. Outras variáveis `MESA_VK_*`, por exemplo `MESA_VK_WSI_PRESENT_MODE` e `MESA_VK_DEVICE_SELECT`, são comuns do Mesa e não específicas do Turnip **[NÃO VERIFICADO para o WSI do Android/kgsl]**.
- `IR3_SHADER_DEBUG` (`nouboopt`, `spillall`, `nopreamble`, `nofp16`) e `FD_RD_DUMP*` (caminho padrão de dump `/data/local/tmp` no Android). Fonte: https://docs.mesa3d.org/drivers/freedreno.html

### 3.2 FD_DEV_FEATURES

- Sobrescreve propriedades de `fd_dev_info` em tempo de execução através de `fd_dev_info_apply_dbg_options()`. Fonte: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/common/freedreno_dev_info.c
- Uso conhecido: `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` corrige a falha da One UI da Samsung. Fonte: https://github.com/K11MCH1/AdrenoToolsDrivers/releases
- A sintaxe exata (separadores para várias propriedades) está **[NÃO VERIFICADO]**. Acredita-se que seja separada por dois-pontos, mas isso não foi confirmado.

### 3.3 Ressalva sobre variáveis de ambiente no Android

As variáveis têm de ser definidas com `setenv()` dentro do processo antes de `adrenotools_open_libvulkan` / `vkCreateInstance`. O Turnip lê o TU_DEBUG uma única vez na inicialização (`tu_env_init_once`). Fonte: o link do tu_util.cc acima.

### 3.4 Identificação do driver

- `VK_DRIVER_ID_MESA_TURNIP = 18` e `VK_DRIVER_ID_QUALCOMM_PROPRIETARY = 8`. Fonte: https://docs.vulkan.org/refpages/latest/refpages/source/VkDriverId.html
- `driverName = "turnip Mesa driver"`. Fonte: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_device.cc

---

## 4. Limitações relevantes para um backend Vulkan derivado do Xenia

### 4.1 maxStorageBufferRange

`MAX_STORAGE_BUFFER_RANGE (1u << 27)` é **128 MiB em todas as gerações**, com o comentário "match the latest Qualcomm driver which is also a hw limit on later gens". Fonte: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_common.h

- Não há diferença entre a6xx e a7xx no Turnip.
- A memória compartilhada do Xenia tem 512 MiB, então ela tem de ser ligada por vários descritores/intervalos, ou por endereçamento ao estilo `VK_EXT_descriptor_buffer`/BDA.
- Outros limites:
  - `maxUniformBufferRange` é 64 KiB.
  - `maxTexelBufferElements` é 128M.
  - `maxImageDimension2D` é 16384.
  - `maxMemoryAllocationSize` é `0xFFFFFFFF`.
- Fonte dos outros limites: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_device.cc

### 4.2 Imagens de formato mutável (views RGBA8 + BGRA8)

Como o `tu_image.cc` decide o tiling e o UBWC (https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_image.cc):
- `format_list_has_swaps()` devolve true se **não** houver lista de formatos, ou se algum formato da lista tiver um swap diferente de WZYX. B8G8R8A8 é um formato com swap.
- Para imagens mutáveis que não são de profundidade/stencil e têm swaps (ou reinterpretação R8G8/R16), o Turnip **força tiling LINEAR e desliga o UBWC**. Sem lista de formatos, ele tem de supor que há swaps.
- Um TODO diz que o tiling ainda seria possível se todos os formatos da lista fossem compatíveis entre si quanto ao swap.
- Uma imagem criada MUTABLE com {R8G8B8A8, B8G8R8A8} deve, portanto, sair correta mas linear, sem UBWC. Isso custa banda e desempenho, sobretudo em render targets.
- `ubwc_all_formats_compatible` ("A750+") deixa o UBWC e o fast-clear sobreviverem a casts entre, por exemplo, R32_UINT e RGBA8. Isso vale para casts compatíveis com UBWC, não para a regra de swap/linear acima. Fonte: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/common/freedreno_dev_info.h

Estado do bug de troca R/B:
- **Não foi encontrado nenhum bug upstream específico do Turnip** em que amostrar uma view R8G8B8A8 de uma imagem mutável que também lista B8G8R8A8 devolva R/B trocados **[NÃO VERIFICADO em nenhum sentido]**.
- Itens relacionados, verificados:
  - Um bug do Turnip em que um destino SNORM comprimido com UBWC se corrompia depois de uma cópia UNORM para SNORM. Corrigido desligando o UBWC para SNORM. Fonte: https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/16534/commits
  - O UBWC em SNORM continua dependente de `ubwc_unorm_snorm_int_compatible` (a740+). Fonte: os links do tu_image.cc e do freedreno_dev_info.h acima.
  - No wrapper do GameNative (Mali, não Turnip), `vkCmdBlitImage` entre views mutáveis RGBA/BGRA troca R/B, enquanto as cópias ficam certas. Fonte: https://github.com/GameNative/mesa/pull/6
- Se o Dragon Burst vir R/B trocados, suspeite de um blit entre views com swaps diferentes, ou do driver de fábrica da Qualcomm. Teste os casos listados na §6.

### 4.3 Regras do UBWC

`ubwc_possible()` recusa UBWC para:
- Formatos comprimidos, E5B9G9R9 e S8_UINT.
- Formatos de 8bpp sem `has_8bpp_ubwc`.
- Formatos SNORM antes do a740.
- Imagens 3D com mips.
- Uso como storage, a menos que haja `a7xx.supports_ibo_ubwc`.
- Profundidade/stencil no 690, por causa do `broken_ds_ubwc_quirk`.

Fonte: tu_image.cc e freedreno_devices.py (links acima). `TU_DEBUG=noubwc` é a chave de diagnóstico.

### 4.4 GMEM vs sysmem e LRZ

- O autotune escolhe GMEM ou sysmem por render pass. Passes pequenos vão para sysmem por padrão. Fonte: https://docs.mesa3d.org/drivers/freedreno.html
- O GMEM do A7xx veio depois do suporte inicial ao A7xx. O GMEM do A710/720/722 está quebrado ou desligado nos builds com patch. O GMEM do A830 mostra page faults. Fontes: links da §1 e https://github.com/whitebelyash/freedreno_turnip-CI/releases
- LRZ é "Low Resolution Z", montado no passe de binning para rejeição antecipada. `nolrz` ainda aloca o LRZ quando é alternado em tempo de execução. Fonte: https://docs.mesa3d.org/drivers/freedreno.html. As regras detalhadas de invalidação do LRZ (`lrz.html` da documentação) não puderam ser obtidas **[NÃO VERIFICADO]**.

### 4.5 Extensões e features

No `tu_device.cc` do espelho (https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_device.cc):
- `KHR_dynamic_rendering`/`dynamicRendering`, `KHR_dynamic_rendering_local_read`, `EXT_shader_stencil_export`, `EXT_robustness2` (com `robustImageAccess2`), `EXT_custom_border_color`, `EXT_depth_clip_enable`, `EXT_provoking_vertex`, `EXT_rasterization_order_attachment_access`, `EXT_extended_dynamic_state3`, `EXT_memory_budget` e `EXT_map_memory_placed` estão **sempre ativas**.
- `textureCompressionBC = true` (BCn nativo). `geometryShader`, `tessellationShader`, `dualSrcBlend`, `logicOp`, `depthBounds`, `fillModeNonSolid`, `shaderStorageImage{Read,Write}WithoutFormat`, `vertexPipelineStoresAndAtomics` e as distâncias de clip/cull são todos true.
- **Faltam:** `EXT_fragment_shader_interlock` (então o caminho de render target FSI/ROV do Xenia não está disponível e tem de ser usado o caminho de host-RT), `EXT_conservative_rasterization`, `shaderFloat64` e `EXT_external_memory_host`.
- `wideLines` só vale quando `line_width_max > 1`. Atômicos de SSBO Int64 são só a7xx. A versão de conformância é 1.4 em chip ≥ 7, senão 1.2.7.1.
- O driver de fábrica da Qualcomm não tem BCn por padrão; o adrenotools pode ativá-lo. Fonte: https://github.com/bylaws/libadrenotools

---

## 5. Emuladores que trazem ou suportam o Turnip

| Emulador | Como expõe o Turnip | Notas e recomendações |
|---|---|---|
| **Dolphin** | Seletor de driver via libadrenotools. https://dolphin-emu.org/blog/6V | "Turnip just works". Menos problemas de Vulkan nos Adreno 6xx. |
| **PPSSPP** (1.17+) | Developer Tools, depois "AdrenoTools Driver Manager", instalar o zip, escolher "Default GPU Driver" para voltar. Só Vulkan, só Adreno. https://www.ppsspp.org/docs/reference/custom-drivers | Tente o Turnip primeiro. Só use um blob da Qualcomm se ele estiver listado para o seu aparelho. |
| **Skyline / Strato** | Origem do adrenotools. https://www.androidpolice.com/how-game-emulators-learned-to-teach-old-smartphone-gpus-new-tricks/ | O Skyline foi descontinuado. O Strato está "in the works". https://github.com/K11MCH1/AdrenoToolsDrivers |
| **Eden** (linhagem yuzu) | Configurações, depois gerenciador de drivers de GPU, com **Fetch** para um driver recomendado. Instalar o zip. **Driver por jogo** com toque longo. https://www.joeysretrohandhelds.com/guides/eden-android-setup-guide/ | A v0.0.4-rc1 melhorou os drivers de fábrica da Qualcomm no 8 Elite. https://www.androidauthority.com/eden-update-snapdragon-8-elite-3610737 Os builds Gen8 mostram "swizzling glitches" no Eden; uma escala de render maior ajuda. https://github.com/whitebelyash/freedreno_turnip-CI/releases Citron, Sudachi e forks do yuzu provavelmente herdam o mesmo gerenciador **[NÃO VERIFICADO]**. |
| **Winlator / Mobox / GameNative / GameHub** | Seletor de Graphics Driver por container, mais uma interface de variáveis de ambiente com caixas de seleção do TU_DEBUG. O Winlator v11 traz o Turnip 26.1.0 com patches do Adreno 8. https://www.androidauthority.com/winlator-v11-stable-release-android-pc-emulator-3657643/ | A710/720: desmarcar `sysmem`, marcar `gmem`. https://github.com/K11MCH1/AdrenoToolsDrivers/releases `WRAPPER_BLIT=1` para os builds A710/720. https://github.com/The412Banner/Banners-Turnip O Mobox está listado pela Igalia (slides da FOSDEM). |
| **Vita3K** | Custom Config por jogo, aba Graphics, Custom GPU Driver. https://www.joeysretrohandhelds.com/guides/vita3k-android-setup-guide/ | "Hit and miss depending on the game." |
| **NetherSX2-Turnip** (fork do AetherSX2) | Um shim com patch (`libvulkad.so`) **escolhe sozinho um build do Turnip por GPU**. https://github.com/nckstwrt/NetherSX2-Turnip | SD865: 24.1.0 R18 a6xx modificado (o original podia reiniciar o aparelho). A710/720: K11MCH1 v25.3.0 R6 Gmem. A610: MrPurple T19. "A810": T24. 8 Elite / Gen 5: StevenMXZ Gen8. Outros: MrPurple T28. |
| **aPS3e** | "Add Custom Driver" no assistente de configuração. https://www.joeysretrohandhelds.com/?p=7825 | Sem orientação por GPU. |
| **aX360e** (port do Xenia, do aenu do aPS3e) | Interface de driver **[NÃO VERIFICADO]**. https://www.androidauthority.com/ax360e-xbox-360-emulator-3625517/ | Beta inicial, dez. 2025. |
| **X360 Mobile** (Xenia Edge + núcleo Canary) | "Custom Vulkan drivers are optional… may improve one title while regressing another". Android 11+. Adreno é a GPU mais testada. https://github.com/Ashnar2602/X360-Mobile---OFFICIAL | Nenhum detalhe sobre o Turnip publicado. |
| **XenDroid** (fork do Xenia Edge) | Settings, Vulkan, Custom Vulkan driver (zip). Configurações por jogo com toque longo. https://www.joeysretrohandhelds.com/?p=9025 | |
| **RPCS3 Android / Cemu Android / XeniOS** | Nenhuma fonte primária encontrada **[NÃO VERIFICADO]**. | |

---

## 6. Recomendações para o Dragon Burst (baseado no Xenia)

São juízos de engenharia construídos sobre os fatos acima, não afirmações com fonte.

### 6.1 Escolha do driver por `SOC_MODEL` e Adreno

> Para os nossos ports vale a [seção 0](#0-regra-otimizar-para-o-turnip-no-adreno): no Adreno o Turnip é o padrão e o alvo das otimizações; o driver do sistema continua como opção.

Detecte a GPU por `VkPhysicalDeviceProperties.deviceName`, que aparece como "Turnip Adreno (TM) 650". Use o `SOC_MODEL` só como pista.

- **a6xx (6xx, SM8150/8250/8350/7325/7450…):** driver de fábrica por padrão. Ofereça o Turnip embutido (uma versão estável do Mesa como a 26.2.x, ou da classe K11MCH1/MrPurple) como opção de um toque. O Turnip é maduro aqui (conforme no Android). No 865/870, prefira um build reconhecidamente bom. O autor do NetherSX2 relata um reinício com um build 24.1.
- **a7xx gen1/gen2/gen3 (730/725/740/735/750; SM8450/8475/7475/8550/8635/8650):** Turnip de um Mesa estável recente (≥ 25.x). Mantenha o de fábrica como reserva.
- **A710/A720/A722 (SM6450/6475/7435/7550/7750):** de fábrica por padrão. Turnip só como "experimental", com `TU_DEBUG=sysmem` (ou `gmem` para o build Gmem do K11MCH1, conforme as notas desse build).
- **A732 / 7xx desconhecido:** só o driver de fábrica.
- **A8xx (810/825/829/830/840; SM6650/7635/8735/8845/8750/8850):** de fábrica por padrão (o Eden melhorou o seu caminho com o driver de fábrica por isso). Ofereça o Turnip gen8 (whitebelyash Stable / StevenMXZ Gen8) como experimental. Aplique `TU_DEBUG=sysmem` automaticamente no A830. Avise que o A810 é lento.
- **Linux mainline (kernel msm do Armada/ROCKNIX):** o Mesa do sistema já é Turnip-msm. Zips de adrenotools (kgsl) não carregam ali.

### 6.2 Contornos automáticos

1. **Memória compartilhada:** nunca suponha `maxStorageBufferRange` ≥ 512 MiB. É 128 MiB no Turnip, em todas as gerações. Divida as ligações no limite informado.
2. **Sem FSI:** condicione o caminho ROV/FSI do Xenia a `fragmentShaderInterlock`. Ele não existe no Turnip, então use por padrão o caminho de render target do host.
3. **Imagens mutáveis RGBA8/BGRA8:** passe sempre `VkImageFormatListCreateInfo`. Sem lista, o Turnip supõe swaps e usa linear/sem UBWC em todas as imagens mutáveis. Evite listar BGRA junto com RGBA a menos que seja mesmo necessário. Prefira um swizzle no shader a uma view BGRA, para que os RTs continuem em tiles + UBWC. Use `vkCmdCopyImage` em vez de `vkCmdBlitImage` entre views com swaps diferentes.
4. **Ramos específicos por driver:** use como chave `driverID == 18` (Turnip) vs `8` (Qualcomm proprietário), mais o número da GPU tirado de `deviceName`. Não use só o `SOC_MODEL`.
5. **Opções do usuário (variáveis antes de criar a instância):**
   - `TU_DEBUG=sysmem`, `noubwc`, `nolrz` e `flushall`/`syncdraw` para depuração.
   - `TU_AUTOTUNE_ALGO=prefer_sysmem` como o ajuste de desempenho preferido.
   - `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` aplicado automaticamente na Samsung (One UI) com A740.
   - Exponha isso por jogo, como fazem o Eden e o Winlator.
6. **Empacotamento:** `useLegacyPackaging=true`. Descompacte o zip do driver em `filesDir`. Valide o `meta.json` (`schemaVersion`, `minApi` vs `SDK_INT`, `libraryName`). Volte ao driver de fábrica automaticamente se `vkEnumeratePhysicalDevices` devolver 0 ou se a criação da instância falhar. Guarde uma flag "o último driver travou" para que um driver ruim não deixe o app num loop de inicialização. Mantenha o driver de fábrica como opção sempre disponível.

### 6.3 O que registrar no início

Grave num log que possa ser compartilhado:
- `Build.SOC_MANUFACTURER/SOC_MODEL` (API 31+), `Build.HARDWARE`, `Build.BOARD`, `MANUFACTURER/MODEL`, SDK_INT e a versão da One UI se for Samsung.
- O palpite do backend de kernel: se `/dev/kgsl-3d0` existe.
- O pacote de driver escolhido: nome no `meta.json`, driverVersion, packageVersion e um sha256 do .so.
- Se o hook do adrenotools carregou, ou seja, se o `driverID`/`driverName` informados batem com o driver pretendido.
- `VkPhysicalDeviceProperties`: deviceName, driverVersion, apiVersion, vendorID/deviceID.
- `VkPhysicalDeviceDriverProperties`: driverID, driverName, driverInfo (contém a versão do Mesa e o hash do git) e conformanceVersion.
- Limites principais: maxStorageBufferRange, maxUniformBufferRange, maxImageDimension2D, maxMemoryAllocationSize, maxBoundDescriptorSets.
- Bits de feature que importam ao Xenia: fragmentShaderInterlock, shaderStencilExport, robustness2/nullDescriptor, BC, dynamicRendering, geometryShader, depthClipEnable, custom border color, float16/int8.
- Heaps/orçamento de memória.
- Todas as variáveis `TU_*`, `FD_*`, `IR3_*` e `MESA_*` definidas.
- Em `VK_ERROR_DEVICE_LOST`: a etiqueta do último command buffer enviado. Opcionalmente, ofereça `TU_DEBUG=rd`/`FD_RD_DUMP` (os dumps vão para `/data/local/tmp`, onde os apps podem não ter permissão de escrita; defina `FD_RD_DUMP_PATH` para a pasta do app) **[NÃO VERIFICADO que o dump rd funcione no kgsl; a documentação diz que a captura rd é só MSM]**. A afirmação de que é só MSM vem de https://docs.mesa3d.org/drivers/freedreno.html

---

## 7. O que o Dragon Burst faz (2026-10-16)

O que o app e o runtime do Dragon Burst fazem hoje com um driver alternativo. Fonte:
https://github.com/dfdx047/Dragon-Burst

1. **Texturas criadas como no Xenia (patch 0077).** No Turnip (`driverID == 18`) as texturas 8888
   são criadas como o Xenia faz, sem `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT` e a lista de formatos
   {R8G8B8A8, B8G8R8A8}. No Retroid Pocket 5 (Adreno 650, Turnip v26.3.0-R6) essa combinação dava
   uma imagem com vermelho e azul trocados, e a imagem saía errada em todos os estados do autoteste.
   Por isso o passo 4 do renderizador nativo (renderizar direto na textura) fica desligado no Turnip
   ([RENDER_NATIVO.md](RENDER_NATIVO.md)).
2. **Tabela por Snapdragon.** `app/src/main/java/com/dfdx047/dragonburst/drivers/TurnipSupport.java`
   mapeia `Build.SOC_MODEL` → Adreno → geração do Turnip → `STABLE` / `EXPERIMENTAL` / `UNSUPPORTED`,
   com os builds da comunidade para cada um, seguindo a tabela da [seção 1.2](#12-tabela-de-socs). O
   launcher a mostra na aba **Drivers**.
3. **Ambiente automático com driver alternativo.**
   - `TU_DEBUG=sysmem` no A830 (SM8750) e nos A710/A720/A722 (SM6450, SM6475, SM7435, SM7550,
     SM7750).
   - `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` em aparelhos Samsung com A740.
   - O storage buffer único de 512 MB e a descompressão de BC ficam só como opções manuais: o Turnip
     informa 128 MB em todas as gerações ([seção 4.1](#41-maxstoragebufferrange)), e o problema de
     cores no RP5 era o corrigido no item 1, não estes.
4. **Proteção contra loop de inicialização.** Se o jogo morrer nos primeiros 30 s depois de abrir com
   um driver alternativo, a próxima abertura usa o driver do sistema, e a aba Drivers avisa disso até
   o usuário escolher um driver de novo.
5. **Linha de log no início.** A cada abertura o logcat recebe uma linha (tag `dbz3`):
   ```
   GPU: SoC <SOC_MODEL> Adreno <n> (<gen>) Turnip <level> [TU_DEBUG=…] kgsl=<true|false> driver=<file.so|sistema>
   ```
   Ela diz que chip foi detectado, o nível da tabela, o `TU_DEBUG` automático, se `/dev/kgsl-3d0`
   existe e que driver foi carregado. Veja [DIAGNOSTICO.md](DIAGNOSTICO.md#24-diagnósticos-de-abertura-e-de-travamento).
6. **Cache de pipelines por driver (patch 0076).** A cache de pipelines do driver é um arquivo por
   driver, `vulkan_driver_pipelines_<driverID>_<version>.bin`, de modo que o driver do sistema e cada
   build do Turnip têm caches separadas.

## 8. Modo bisect do Turnip (2026-10-17)

O Turnip 25.3 (R11) e o 26.3 (R6) têm o mesmo defeito no RP5 (Adreno 650): fundo cor de azeitona,
lutadores com cores de normais; com "resolve sem memória" desligado, as texturas do jogo saem em riscas
(tiling errado). Não depende das otimizações do Dragon Burst. A aba Drivers do launcher tem o
interruptor **Bisect do Turnip**: cada arranque do jogo com driver alternativo aplica um passo de
`TurnipSupport.BISECT` (0 base, 1 sem dynamic rendering / stencil export, 2–4 ir3 nopreamble /
nouboopt / nofp16, 5 sysmem, 6 noubwc + nolrz, 7 BC descomprimido, 8 storage buffer único de 512 MB,
9 sem robustBufferAccess / VK_EXT_robustness2, 10 flushall + syncdraw, 11 depth float32). O passo fica em
`logs/turnip_bisect.txt` e no topo do `autoteste.txt`, por isso cada zip do autoteste diz que passo
correu. O passo em que a imagem fica certa diz qual é a parte que falha.

## 9. O Turnip no Adreno 650 nos três ports (2026-10-21)

**Achado (varreduras do SwordMan, 2026-10-21):** a imagem errada vem do **"resolve sem memória"**
(`dbz3_direct_resolve_skip_memory`). As opções do driver (sysmem, noubwc/nolrz, flushall, buffer único
de 512 MB, opções do ir3) não mudam nada; desligar todos os atalhos resolve→textura desenha; e a
segunda varredura apertou: atalhos ligados **com a memória do guest também escrita** desenham certo,
com ou sem imageStore; com o sem-memória ligado sai lixo. Ou seja, a escrita direta na textura está
certa, mas no Turnip alguém ainda lê esses destinos pela memória do guest. SwordMan 0115: no Turnip
(`driverID == MESA_TURNIP`) a memória é sempre escrita (`swordman_skip_memory_turnip` força o
contrário). Muito provavelmente é também o bug do Dragon Burst no RP5.

O mesmo RP5 (SD865 / Adreno 650) com Turnip, em três ports:

| Port | SDK | Imagem no Turnip | Notas |
|---|---|---|---|
| Dragon Fury (Budokai 3) | ReXGlue v0.10.0 (`f5337cd`) + 0001–0048 | **Certa** desde 2026-10-14 | Texturas erradas e riscas a 13/10; depois dos render targets diretos ("caminho novo") o usuário viu funcionar sem opções do Turnip |
| Dragon Burst (Burst Limit) | fork do iExplosiveRage (`465f9ef`) + 0000–0098 | Errada em todos os estados do autoteste | Fundo cor de azeitona, lutadores com cores do buffer de normais; sem "resolve sem memória" as texturas saem em riscas. Não é a versão (Mesa 25.3 e 26.3) nem o 0077 |
| Project SwordMan (MGR) | o mesmo fork + 0000–0112 | Errada (tela inteira repetida na horizontal, linhas entrelaçadas), depois `VK_ERROR_DEVICE_LOST` no autoteste | Mesa 27.0 R1 (`driverID` MesaTurnip, `maxStorageBufferRange` 128 MB) |

Ou seja, o defeito segue o **fork do SDK**, não o jogo. Entre `f5337cd` e `465f9ef` o fork tem 15
commits de gráficos (substituição de texturas, escala de projeção/interpoladores pelo campo de visão,
render abaixo de 720p, rotação da cena/esconder o HUD); são esses os suspeitos se nenhuma opção do
driver corrigir.

Ferramenta da próxima rodada: **varredura automática do Turnip** (SwordMan, aba Drivers). O jogo abre
sozinho uma vez por passo, roda ~35 s, grava `logs/turnip_sweep_NN.jpg` com os FPS em
`logs/turnip_sweep.txt`, volta ao launcher e abre o passo seguinte; um crash fica anotado e a varredura
continua; no fim o zip dos logs é exportado. Passos: 0–11 como na seção 8 (lado do driver), mais 12 sem
render na textura, 13 sem atalhos resolve→textura, 14 sem render targets diretos, 15 Xenia puro (sem as
otimizações do port), 16 todas as opções do driver juntas (sysmem, noubwc, nolrz, flushall/syncdraw,
buffer único de 512 MB). O passo cuja foto sai certa diz o que falha: um passo do driver pede uma
correção para o Turnip, um passo do jogo é bug do port, nenhum aponta para os commits do fork acima.

Começar um port novo já pelo Turnip (o que se sabe até agora):
1. Registrar o driver de cada sessão no log do app e não confiar num zip de teste sem essa linha.
2. Nunca trocar sozinho para o driver do sistema (seção 0).
3. Conferir a imagem no Turnip num Adreno 6xx antes de qualquer otimização; manter a varredura no launcher.
4. `maxStorageBufferRange` é 128 MB no Turnip: os 512 MB de memória do guest ficam divididos em bindings.
5. Texturas 8888 sem `MUTABLE_FORMAT` no Turnip (0077 do Dragon Burst); render na textura desligado lá.

## 10. Correções de driver do XenDroid (2026-10-21)

O [XenDroid](https://github.com/rfandango/XenDroid) é o emulador de Xbox 360 mais maduro no Android
(Xenia Edge com JIT ARM64). O código da instância Vulkan e o `GAME_COMPAT.md` dele registram
correções para exatamente os sintomas que os ports mostram no Turnip. Ainda não confirmado nos
nossos ports até o autoteste dizer (rodada 10 do SwordMan).

| Correção | Onde no XenDroid | Sintoma que resolve |
|---|---|---|
| `TU_DEBUG=push_consts_per_stage`, automático quando `/sys/class/kgsl/kgsl-3d0/gpu_model` diz Adreno 6xx | `vulkan_instance.cc` | O envio de constantes partilhadas do Turnip está partido no a6xx (a corrida "a650 4-squares", provada com WFI): os shaders leem constantes erradas ou zeros. SwordMan no RP5: ecrã preto, verde liso ou cinza liso, texturas em mosaico, logos invisíveis, menu azul/verde. |
| `depth_float24_convert_in_pixel_shader = true` | `GAME_COMPAT.md`, notas por aparelho | O caminho de transferência da profundidade float24/float32 faz o GPU falhar no kgsl (`VK_ERROR_DEVICE_LOST`, "gpu fault threshold exceeded"). Listado para o Retroid Pocket 5 / Adreno 650 e o Adreno 830. |
| `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` no One UI (Samsung) e HyperOS/MIUI (Xiaomi), detetados pelas propriedades `ro.build.version.oneui` / `ro.mi.os.*` / `ro.miui.*` | `vulkan_instance.cc` | Essas pilhas de framebuffer precisam da dica para o Turnip amostrar bem as imagens desenhadas. |
| `vulkan_dynamic_constant_buffers = false` no driver proprietário da Qualcomm | `vulkan_command_processor.cc` | O driver da Qualcomm (a650/a740/a830) lê zeros pelos descritores uniformes com offset dinâmico. O Turnip lê bem. |
| `turnip_debug = "sysmem"` foi o padrão até 2026-07 | `vulkan_instance.cc` | Esconde artefatos do GMEM e alguns travamentos, a um custo alto; eles levaram as correções para o fluxo de comandos e tiraram o padrão. Usar só como diagnóstico. |
| `vulkan_mid_frame_submission_draws` | `GAME_COMPAT.md` | Enviar a cada N draws evita o GPU parado no kgsl em quadros pesados (1300 num Adreno 830). Desempenho, não correção. |

Notas:

- O XenDroid mira oficialmente o Adreno 740 para cima, mas as correções do a6xx vêm de um Retroid
  Pocket 5 (`docs/gw-gpu-bottleneck-investigation.md`).
- A divisão da memória: o Turnip diz `maxStorageBufferRange` = 128 MB, então a memória do guest usa
  o caminho de 4 bindings. O XenDroid tem `vulkan_clamp_storage_buffer_range` para forçar esse
  caminho noutros drivers em depuração. O buffer único de 512 MB do Dragon Fury (patch 0025) é o
  override oposto.
- No app do SwordMan, o `TU_DEBUG` do a6xx e a dica de UBWC ficam em
  `TurnipSupport.applyAutoEnv`. Um `TU_DEBUG` no `cvars.txt` substitui-os.
