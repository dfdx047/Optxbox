# {{JOGO}} — instruções para o Claude Code

<!-- Modelo do Optxbox (templates/port/CLAUDE.md). Copie para a raiz do port e preencha os {{...}}.
     O Claude Code lê este ficheiro sozinho em cada sessão: é o que o deixa trabalhar sem explicações. -->

Port de **{{JOGO}}** (Xbox 360, {{TITULO_ID}}, XDK {{XDK}}) para Android por recompilação estática (ReXGlue SDK).
App Kotlin em `app/`, código do jogo gerado (nunca no git). Método: [Optxbox](https://github.com/dfdx047/Optxbox),
roteiro em `docs/pt-BR/ROTEIRO.md` de lá.

## Como falar com o utilizador
- Responder em português do Brasil. Comandos git e mensagens de commit em inglês, curtos.
- Horas sempre na hora de Portugal (Europe/Lisbon).
- Ir direto ao ponto: fazer, medir, mostrar números. Comandos para ele copiar sempre em bloco de código.
- Trabalhar sozinho: compilar, instalar, testar nos aparelhos, ler os logs e corrigir sem pedir zips. Só parar
  para decisões que mudam o jogo ou a release.

## Aparelhos (adb, ligados neste PC)
| Aparelho | Serial | GPU | Meta |
|---|---|---|---|
| Retroid Pocket 5 | `<SERIAL_RP5>` | Adreno 650 (SD865), Turnip | {{META_RP5}} |
| RG Cube | `<SERIAL_CUBE>` | Mali-G57 | {{META_CUBE}} |

- Pasta do app no aparelho: `/sdcard/Android/data/{{PACOTE}}/files` (jogo em `game/`, `cvars.txt` sobrepõe cvars,
  logs em `logs/`). `cvars.txt`: linhas `nome = valor`; `env:NOME = valor` para variáveis do driver. Repor no fim.
- Testes longos: aparelho na tomada (carregador de parede); bateria baixa estrangula a GPU e invalida números.
- Captura de tela: `adb -s <serial> exec-out screencap -p > foto.png`.

## Build
- SDK único: `bash <optxbox>/sdk/setup.sh external/rexglue-sdk` (série de patches do Optxbox; nunca editar um
  patch publicado, criar o próximo número no Optxbox). Patches só deste jogo: `patches/game/`.
- `bash tools/build.sh` — pull, SDK, codegen se preciso, compila, instala em todos os aparelhos
  (`rp5` / `cube` instala só num; `none` não instala). Outro branch: `PULL=0 bash tools/build.sh`.

## Medir e validar
- `tools/fight-bench.sh` (ou o equivalente do jogo): repete a mesma cena e resume fps de jogo, GPU ms, draws.
- Cada mudança de desempenho: tabela antes/depois na mesma cena, 3 corridas.
- Cada mudança que mexe no código do jogo (codegen, hooks): validar título, menus, carregar save, uma cutscene
  inteira, uma luta, game over + continue. Nada pode travar, mudar de posição ou de tempo.
- Travamentos da GPU: contar pelo `dmesg` (`kgsl: GPU hang detected`), não pelo fps.

## Relatórios
- Ao fim de cada sessão longa (noite, dia, ou mais de 3 itens), publique o relatório como Artifact (página privada
  no claude.ai) no formato do relatório de 27/10: tabela-resumo por item, fotos ao lado de cada item, antes/depois,
  drivers, pendências e commits. Mande o link no fim.
- O mesmo relatório também vai em docs/ como .md (sem as fotos).
- No terminal, só um resumo de 5 linhas e o link.

## Regras do driver
- Otimizar para o Turnip; o driver Qualcomm continua opção. Nada de troca silenciosa de driver.
- No Turnip em Adreno 6xx a app põe sozinha `TU_DEBUG=push_consts_per_stage` e o buffer único de 512 MB
  (`TurnipSupport.applyAutoEnv`). Regras por driver do ARMSX2 no SDK (`vulkan_driver_quirks`).

## Licença
- GPL-3.0, código aberto. Créditos em `CREDITS.md` (mgr-nx-deko/reNut se usar o Renut, XenDroid, ARMSX2, ReXGlue,
  Xenia). Arquivos do jogo e shaders traduzidos nunca no git nem num APK distribuído.

## Estado e trabalho em curso
{{ESTADO}}
