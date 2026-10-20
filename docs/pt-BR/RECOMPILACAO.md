# Descompilar e recompilar um jogo de Xbox 360 para Android

[English](../en/RECOMPILATION.md) · **Português (Brasil)**

Esta é a parte que vem antes de qualquer otimização: como um jogo de Xbox 360 vira um APK Android
com a recompilação estática do ReXGlue. Foi escrita a partir do Project SwordMan (Metal Gear Rising:
Revengeance, 10/2026), que usa o mesmo SDK e a mesma série de patches do Dragon Burst (Burst Limit) e
do Dragon Fury (Budokai 3). A estrutura do projeto, as fases e as regras do resto do port estão em
[GUIA_DE_PORT.md](GUIA_DE_PORT.md); este documento é o pipeline em si, passo a passo, com os erros
que custaram tempo.

## Sumário

1. [O que "descompilar" e "recompilar" querem dizer aqui](#1-o-que-descompilar-e-recompilar-querem-dizer-aqui)
2. [Fixar as entradas](#2-fixar-as-entradas)
3. [O SDK e a série de patches](#3-o-sdk-e-a-série-de-patches)
4. [Manifest e overrides](#4-manifest-e-overrides)
5. [Codegen no PC](#5-codegen-no-pc)
6. [O ciclo das funções em falta](#6-o-ciclo-das-funções-em-falta)
7. [Compilar as bibliotecas Android](#7-compilar-as-bibliotecas-android)
8. [O APK e os arquivos do jogo no aparelho](#8-o-apk-e-os-arquivos-do-jogo-no-aparelho)
9. [Um comando só: build.sh](#9-um-comando-só-buildsh)
10. [Primeiro arranque e triagem de crashes](#10-primeiro-arranque-e-triagem-de-crashes)
11. [Checklist](#11-checklist)

---

## 1. O que "descompilar" e "recompilar" querem dizer aqui

Nenhum código-fonte é recuperado. O executável do jogo (`default.xex`, PowerPC) é **analisado** e
**traduzido**:

- **Análise (a parte da "descompilação"):** o `rexglue codegen` decifra e descomprime o XEX, encontra
  as funções (ponto de entrada, grafo de chamadas, tabelas de exceção, ponteiros de função guardados
  em dados), reconstrói as tabelas de salto dos switches e decodifica cada instrução PowerPC.
- **Tradução (a parte da "recompilação"):** cada função do jogo vira uma função C++ que trabalha sobre
  um contexto de CPU do Xbox (registradores, memória do jogo com acesso big-endian). A saída é C++
  comum em `generated/default/` (centenas de `.cpp` mais o `sources.cmake`).
- **Runtime:** o C++ é compilado para arm64 com o NDK e ligado ao runtime do ReXGlue: o kernel do
  Xbox (HLE das exportações de `xboxkrnl`/`xam`), memória, threads, áudio, controles e a **GPU Xenos
  emulada** (o backend Vulkan derivado do Xenia, `librexgpu-xenos.so`).

Ou seja: a CPU roda nativa (sem JIT, sem interpretador) e a GPU continua emulada. É por isso que todo
o trabalho de otimização vai para a GPU ([GUIA_DE_PORT.md, seção 3](GUIA_DE_PORT.md#3-por-que-a-emulação-da-gpu-é-cara-em-celulares)).

## 2. Fixar as entradas

Tudo depende do executável exato, então fixe-o primeiro:

- Use um dump Redump do disco e extraia com `extract-xiso -x <iso> -d assets`. O resultado é
  `assets/default.xex` + `assets/media/` (os dados que o jogo lê enquanto roda).
- Guarde o **SHA-1 do `default.xex`**, o Title ID, o Media ID e a versão em `tools/versions.env`. O
  `codegen.sh` recusa qualquer outro XEX: cada endereço dos overrides e dos hooks só vale para aquele
  executável.
- Fixe o repositório e o commit do SDK no mesmo arquivo.

SwordMan: `XEX_SHA1=2dffd4d4…`, Title ID `4B4E080A`, versão 0.0.0.4, disco
"Metal Gear Rising - Revengeance (USA, Europe)".

## 3. O SDK e a série de patches

- O `tools/setup-sdk.sh` clona o fork do SDK em `external/rexglue-sdk` no commit fixado, só com os
  submódulos que o build usa (sem moltenvk, tracy e catch2), e aplica os patches.
- Os `patches/NNNN-*.patch` são aplicados em ordem pelo `tools/apply-sdk-patches.sh` com `patch -p1`.
  Os nomes aplicados ficam em `external/rexglue-sdk/.swordman-patches`; os já aplicados são pulados,
  então o script pode rodar em todo build.
- **Numeração:** a série compartilhada (0000-0098: Dragon Fury + Dragon Burst, refeitos sobre este
  SDK) vem primeiro; cada jogo começa a sua faixa (MGR: 0100+). Um patch de jogo que se mostra
  genérico passa depois para a série compartilhada.
- **Nunca edite um patch publicado.** O carimbo pularia a versão nova e as árvores dos outros PCs
  ficariam diferentes sem ninguém perceber. Uma correção entra sempre num patch novo (o 0108 do
  SwordMan corrige o 0107).
- **Como fazer um patch:** mantenha um clone de rascunho do SDK no commit base com a série atual
  aplicada e commitada (`git commit -m base`). Edite ali, faça `git diff > patches/NNNN-nome.patch` e
  commite o rascunho de novo para o próximo. O `CMakeLists.txt` do Android recusa compilar se algum
  patch de `patches/` não estiver no carimbo.

## 4. Manifest e overrides

- O `<jogo>_manifest.toml` (criado uma vez pelo `rexglue init`) diz qual é o XEX, a pasta de saída e
  os arquivos incluídos.
- O `<jogo>_overrides.toml` guarda o que a análise não encontra sozinha:
  - `[functions]`: endereços de início de funções que só são alcançadas por ponteiro
    (`0x82542BA0 = {}`). Mantenha esta tabela no fim: o script de coleta acrescenta linhas nela.
  - `[[switch_tables]]`: tabelas de salto que a análise não consegue delimitar.
  - `[[midasm_hook]]`: chamadas para C++ do projeto no meio de uma função do jogo (pontos de pausa,
    contadores de frame, correções específicas do jogo).

## 5. Codegen no PC

O `tools/codegen.sh`:

1. Compila o `rexglue` a partir do **mesmo SDK com os patches**, para o PC, em `external/build-host`
   (`-march=x86-64-v2`: o SDK usa SSSE3/SSE4 nas trocas de bytes). A primeira vez é lenta, depois é
   incremental. Dependendo do `REXGLUE_OUTPUT_DIR`, o binário fica em `external/build-host` ou em
   `external/rexglue-sdk/out/<plataforma>`; procure nos dois.
2. Confere o SHA-1 do XEX.
3. Roda `rexglue codegen <manifest> --scan_data_function_pointers` (patch 0101 do SwordMan). A
   varredura lê as seções de dados procurando valores que apontam para inícios de função plausíveis e
   os acrescenta; a lista sai em `fptr_scan.txt`. Sem ela, o MGR caía numa função não registrada
   atrás da outra. Os cvars na linha de comando são `--nome` / `--no-nome`.
4. `--force` grava a saída mesmo com problemas de validação (preciso enquanto a lista de overrides
   ainda está incompleta).

A saída (`generated/default/`) não vai para o git: é grande e vem do disco.

## 6. O ciclo das funções em falta

Uma função que só é chamada por um ponteiro que a análise não encontrou termina num trap
"UNREGISTERED indirect call: target=0x…" durante o jogo. O ciclo é:

1. Jogue até dar o trap. O runtime (0101 do SwordMan) acrescenta cada alvo em
   `<appdir>/logs/unregistered.txt`. Com `env:DBZ3_COLLECT_UNREGISTERED = 1` no `cvars.txt` ele
   registra e continua em vez de fechar, então uma sessão coleta várias (o jogo pode ficar instável
   depois da primeira).
2. `bash tools/collect-unregistered.sh` (puxa os logs por adb ou lê zips exportados) acrescenta os
   endereços novos em `[functions]`.
3. Codegen de novo, build, teste.

Limpe o `unregistered.txt` entre sessões, senão ele acumula entradas antigas.

## 7. Compilar as bibliotecas Android

O `app/src/main/cpp/CMakeLists.txt` compila, tudo para `arm64-v8a`:

| Biblioteca | Conteúdo |
|---|---|
| `libmain.so` | o jogo recompilado (`generated/default`), o `src/` do projeto, a cola Android (JNI, hooks, watchdog) |
| `librexruntime.so` | runtime do ReXGlue: HLE do kernel, memória, áudio, controles, UI |
| `librexgpu-xenos.so` | a GPU Xenos emulada (Vulkan) |
| `libSDL3.so` | janela, eventos, áudio, controles |

Requisitos e lições:

- NDK **28.2.13676358**, o CMake do sistema (`cmake.dir=/usr` no `local.properties`), clang 20+.
- **Visibilidade de símbolos:** a `librexgpu-xenos` compila com `CXX_VISIBILITY_PRESET hidden`. Uma
  função que o app chama por JNI (por exemplo os contadores de tempo de GPU do autoteste) tem de ser
  marcada `extern "C" __attribute__((visibility("default")))`, senão o link da `libmain.so` falha com
  "undefined symbol" (0108 do SwordMan).
- Os ponteiros de função que o app define para o SDK (`rex_vdswap_hook`, o hook de pausa/frames)
  ficam no runtime e são atribuídos por um inicializador estático no app.
- **Gradle pulando o build nativo:** depois de um patch, o Gradle podia considerar as tarefas do CMake
  atualizadas e empacotar uma `.so` velha. O SwordMan força essas tarefas
  (`tasks.configureEach { if (name.startsWith("buildCMake") || …) outputs.upToDateWhen { false } }`).

## 8. O APK e os arquivos do jogo no aparelho

- A activity do launcher é Android/Compose comum; o `GameActivity` estende `SDLActivity`, define o
  ambiente antes de a biblioteca nativa começar (`REX_APP_DIR`, a pasta do driver para a
  libadrenotools, o modo de compilação de shaders, correções por aparelho) e carrega a `libmain.so`.
- Os arquivos do jogo **não** vão no APK. Ficam em `/sdcard/Android/data/<pacote>/files/game`
  (`default.xex` + `media/`, ~8 GB no MGR): importados da ISO no launcher ou copiados com
  `tools/push-game.sh` (abra o app uma vez antes, para o Android criar a pasta).
- Um `cvars.txt` na mesma pasta muda cvars sem recompilar (`nome = valor`, `env:NOME = valor` para
  variáveis de ambiente).

## 9. Um comando só: build.sh

`bash tools/build.sh [all|cube|rp5|odin|none]`:

1. `git pull --ff-only`.
2. Aplica os patches novos do SDK.
3. Roda o codegen **só quando precisa**: um carimbo (`generated/.codegen-stamp`) é o SHA-1 do
   manifest, dos overrides, de todos os patches e do XEX. O codegen é o passo lento; pulá-lo faz um
   rebuild normal levar minutos.
4. `./gradlew :app:assembleDebug`.
5. `tools/install.sh <alvo>`: instala em todos os aparelhos ligados (`all`) ou nos que batem com um
   modelo, nome de aparelho ou serial.

Instale sempre em **todos** os aparelhos de teste (um Adreno com Turnip, um Mali) e teste nos dois.

## 10. Primeiro arranque e triagem de crashes

- **Sem frames:** veja [GUIA_DE_PORT.md 8.1](GUIA_DE_PORT.md#81-nenhum-frame-o-jogo-trava).
- **Crash nativo:** pegue o tombstone ou o `backtrace` do logcat e rode
  `llvm-addr2line -Cfe <libmain.so|librexgpu-xenos.so sem strip> <pc>` com as bibliotecas de
  `app/build/intermediates/cxx/.../obj/arm64-v8a`. No MGR isso achou `vkCmdEndQuery` na Mali (as
  occlusion queries tiveram de ser desligadas fora do Adreno). Duas teorias anteriores baseadas em
  hashes de shader estavam erradas; olhe o backtrace antes de adivinhar.
- **Crashes que o app tem de aguentar:** leia o `ApplicationExitInfo` no launcher e registre o estado
  da sessão (`STARTING`/`RUNNING`/`ENDED`), para o launcher distinguir crash, arranque falho e driver
  falho, e oferecer "Salvar log" mais o link da comunidade.
- **Corridas no runtime:** um "double free" do Scudo nos nomes de thread vinha do `XThread` lendo o
  `thread_name_` sem o lock (0104 do SwordMan). Os alocadores do celular pegam o que o PC tolera.

## 11. Checklist

- [ ] Disco Redump extraído, SHA-1 do XEX + Title ID fixados no `versions.env`.
- [ ] Fork e commit do SDK fixados; série compartilhada aplicada; faixa do jogo iniciada (0100+).
- [ ] Manifest + overrides; codegen com a varredura de ponteiros de função em dados.
- [ ] Coleta de chamadas não registradas ligada e o ciclo rodado até o jogo passar pelos menus.
- [ ] A `libmain.so` compila; símbolos do SDK usados por JNI exportados; tarefas nativas do CMake
      nunca puladas.
- [ ] Importação do jogo a partir da ISO no launcher; suporte a `cvars.txt`.
- [ ] `build.sh` com o carimbo do codegen e instalação em todos os aparelhos de teste.
- [ ] No Adreno, otimizar para o Turnip; driver do sistema mantido como opção e sugerido depois de 3 arranques falhos no Turnip ([TURNIP.md, seção 0](TURNIP.md#0-regra-otimizar-para-o-turnip-no-adreno)).
- [ ] Diagnóstico, autoteste e Exportar logs desde o primeiro dia ([DIAGNOSTICO.md](DIAGNOSTICO.md)).
