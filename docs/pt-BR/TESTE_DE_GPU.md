# Teste de GPU: o diagnóstico que o jogador roda, em todo port

[English](../en/GPU_TEST.md) · **Português (Brasil)**

Um port encontra GPUs e drivers que não temos: as issues vêm de Mali-G615, Mali-G710/G720/G925,
PowerVR BXM, Adreno 7xx no driver da Qualcomm e Xclipse, muitas vezes com um log que acaba num crash
ou não diz nada. O teste de GPU faz de cada um desses jogadores um testador. Leva cerca de 3 minutos,
roda pelo launcher, sobrevive a crashes do driver e grava um zip que um script transforma numa tabela
por GPU.

A implementação de referência é a Zandatsu v1.2.1 (branch `hotfix/1.2.1`, 04/11/2026). Copie-a; este
documento diz o que manter e o que cada port muda.

## Conteúdo

1. [O que o jogador vê](#1-o-que-o-jogador-vê)
2. [Regras de desenho](#2-regras-de-desenho)
3. [Arquitetura](#3-arquitetura)
4. [Os testes](#4-os-testes)
5. [O zip e o summary.json](#5-o-zip-e-o-summaryjson)
6. [Ler os resultados: diag-analyze.py](#6-ler-os-resultados-diag-analyzepy)
7. [Levar para outro jogo](#7-levar-para-outro-jogo)
8. [Validação](#8-validação)
9. [Resultados de referência](#9-resultados-de-referência)

---

## 1. O que o jogador vê

- **Onde:** launcher, Sistema ▸ Diagnóstico ▸ Rodar o teste de GPU. Para qualquer GPU.
- **Aviso no arranque** nas famílias com problema conhecido (lista em `GpuFamily.kt`):
  "Detectamos <GPU>. Ajude a melhorar o jogo no seu aparelho: rode o teste de GPU (cerca de 3 min)."
  Botões: Rodar agora / Depois / Não mostrar de novo. Deixa de aparecer depois de um teste completo.
- **Antes de começar:** uma tela com o que vai no arquivo (e que nada de fora da pasta do app vai).
- **Durante:** uma linha por teste: na fila / rodando / passou / falhou / fechou / tempo esgotado. O
  jogo abre e fecha sozinho algumas vezes.
- **No fim:** passou/falhou por teste, o nome e o tamanho do arquivo, a lista do que está no zip e
  três botões:
  - **Partilhar o arquivo:** menu de partilha do Android (FileProvider, `external-files-path diag/`).
  - **Abrir issue no GitHub:** `…/issues/new?title=…&body=…` com a GPU, o aparelho, o driver, o
    resumo do Vulkan e uma tabela dos resultados, e a instrução para anexar o zip (a URL do GitHub
    não leva arquivos).
  - **Enviar no Discord:** abre o convite do Discord do projeto.
- Textos em pt, en e es.

## 2. Regras de desenho

1. **Um teste por processo.** Um driver que fecha só leva aquele processo. O runner (processo do
   launcher) vê a morte, regista `fechou em <teste>/<passo>` e roda o teste seguinte.
2. **Progresso no disco antes de cada passo arriscado.** Cada teste nativo escreve `<teste>.progress`
   (linha 1: o passo atual) com `fsync`; um handler de sinal junta `signal=N`. Se o processo morre,
   o último passo diz onde.
3. **Os shaders do próprio jogo, no processo do jogo.** Pipelines sintéticos não acham o shader que
   derruba o compilador da Mali-G615. O processo do jogo ganha um modo só de compilar (uma cvar) que
   cria os pipelines do jogo e sai, e as posições do compile guard dizem qual pipeline estava a meio.
4. **Verificação automática, nunca "olhe esta imagem".** Cada teste de imagem lê os pixels de volta e
   compara com o retângulo esperado ou com a referência da CPU. Os PNG vão no zip só como prova.
5. **Nada pessoal.** Só os arquivos que o teste escreveu, os logs do jogo dessas corridas e os dados
   do aparelho que o Android dá a qualquer app. Nenhum save, foto ou conta, nada de fora da pasta do app.
6. **Roda sem save e sem toque.** O desempenho usa uma cena a que o jogo chega sozinho (o menu do
   título no MGR:R).
7. **Falha com calma.** Jogo não importado: os testes do jogo ficam `skip`. Se o render nativo fecha
   no teste de desempenho: repete no emulado e regista `fallbackFrom`.

## 3. Arquitetura

```
Processo do launcher                  processo :diag (um por teste)        processo :game
DiagRunner (corrotina) ──start─────▶ DiagService ─▶ libzdiag.so run(teste)
  espera <teste>.json                 escreve <teste>.progress / .json, sai
  ou a morte do processo ───────────▶ "crash", passo do .progress
  ───────────────start GameActivity (extras diag, diag_cvars, diag_log)──────▶ jogo, modo de compilar
  espera <teste>.json ou a morte ───────────────────────────────────────────▶ crash: posição do compile guard
  ───────────────start GameActivity (perf) ─────────────────────────────────▶ menu do título 75 s, morto
  lê as linhas de desempenho de 10 s do log
summary.json + zip
```

| Peça | Arquivo na Zandatsu |
|---|---|
| Micro-testes nativos (C++, loader de Vulkan próprio, SPIR-V próprio) | `app/src/main/cpp/diag/` (`libzdiag.so`, ~400 KB) |
| Entrada JNI: `tests()`, `run(teste, outDir, nativeLibDir, driverDir, driverName, opções)` | `app/src/main/cpp/diag/jni.cpp`, `diag/DiagNative.kt` |
| Serviço em `android:process=":diag"` (carrega o driver próprio ativo como o jogo) | `diag/DiagService.kt` |
| Runner: ordem, tempos-limite, deteção de crash, dados do aparelho, resumo, zip | `diag/DiagRunner.kt` |
| Família da GPU e lista de problema conhecido | `diag/GpuFamily.kt` |
| UI: secção em Configurações, teste em tela cheia, aviso no arranque | `ui/screens/DiagnosticsScreen.kt` |
| Lado do jogo: extras do diagnóstico (cvars, log próprio, sem registo de crash) | `game/GameActivity.java` (`applyDiagMode`) |
| Lado do jogo: modo só de compilar | `patches/renut/0037-gpu-test-compile-mode.patch` |
| Os mesmos testes pela linha de comandos (Linux/shell do Android) | `tools/zdiag-cli/` |
| Analisador | `tools/diag-analyze.py` |

Os arranques do jogo em modo de diagnóstico não podem mexer no registo de crashes (estado da sessão,
contadores de "driver não arrancou", log da última sessão), ou o próximo arranque normal mostra um
aviso de crash falso.

Atalhos por adb (para nós, não para os jogadores):
`am start -n <pkg>/.LauncherActivity -a <pkg>.DIAG [--es diag_options force_crash=<teste>/<passo>] [--ez prompt true]`.

## 4. Os testes

| Id | Processo | O que faz | Problema de campo que apanha |
|---|---|---|---|
| `info` | :diag | Todo o Vulkan: propriedades da instância e do aparelho, features (1.1–1.3 e extensões), extensões, limites, as propriedades de todos os formatos (BC, ASTC, ETC2 incluídos), driverID, nome/info do driver, versão do driver decodificada, heaps de memória, filas | Identidade do driver pelo `driverID`, não pelo nome; falta de BC |
| `pipelines_serial` | :diag | 96 pipelines gráficos de estado variado, um de cada vez | Custo base de compilar |
| `pipelines_parallel` | :diag | O mesmo em 4 threads, duas rondas (com e sem cache de pipelines) | Corrida da PowerVR no `vulkan.mtk.so` (crash ao abrir o Nativo) |
| `game_shaders_serial` | :game | Os pipelines reais do jogo, os conhecidos por derrubar primeiro (da lista do compile guard), 1 thread, até 40 s | Crash da Mali-G615 em `cmpbe_v2_compile_multiple_shaders` |
| `game_shaders_parallel` | :game | O mesmo em 4 threads | O mesmo, mais corridas do driver |
| `viewport_scissor` | :diag | 17 variantes: viewport/scissor dentro do passe, antes do begin, noutro command buffer, dynamic rendering, render area igual ao scissor, viewports pequenos, retângulos ímpares; leitura dos pixels | Tela cortada e minimapa na tela toda nas Mali de 3 dígitos |
| `clear_loadop` | :diag | `vkCmdClearAttachments`, `vkCmdClearColorImage`, loadOp CLEAR/LOAD, clears na render area, clears de profundidade; leitura | Áreas pretas ou com restos |
| `bc_decode` | :diag | BC1–BC5 decodificados por compute contra a referência da CPU, mais a amostragem BC nativa onde há | Cores erradas em GPUs sem BC (o port decodifica o BC sozinho) |
| `timestamps` | :diag | Uma carga de compute medida pelos timestamps da GPU contra o tempo da CPU | Se o GPU ms dos logs de desempenho merece confiança |
| `cpu_cores` | app | Por núcleo, com a thread presa a ele: frequência efetiva (cadeia de somas), latência de memória, leitura com troca de bytes; o tempo de acordar entre todos os pares de núcleos (condvar ida e volta); o atraso de um sleep de 1 ms | Núcleo lento ou limitado, acordar caro entre clusters, sleep impreciso |
| `perf` | :game | 60 s do menu do título no render nativo, com o perfil de CPU ligado; se fechar ou não chegar ao título em 2 min, no emulado. Abaixo de 29,5 fps repete 45 s três vezes: thread principal solta (`swordman_renut_cores = 0`), nos núcleos grandes sem núcleo fixo (`= 1`), sem ADPF | fps, ms por frame, GPU ms, ms das threads; o que mudar de variante para variante diz a causa |

O `cpu_cores` corre no processo do app (em primeiro plano durante o teste): o `:diag` fica no cpuset de
fundo, que no RP5 só tem os núcleos 0–3.

**Perfil de CPU** (`profiler.cpp`, na libzdiag carregada pelo jogo com o extra `diag_profile`): uma thread
que escreve, a cada 1 s, por thread, `/proc/self/task/<tid>/{stat,schedstat,status}` (tempo a correr, na
fila, fatias, trocas de contexto voluntárias e forçadas, page faults, núcleo, máscara); a cada 100 ms a
frequência de cada núcleo e o limite; e pilhas a 200 Hz das 8 threads do guest mais ocupadas e das
`Main XThread`, por `SIGPROF` com `rt_tgsigqueueinfo` (o handler guarda pc, lr e a cadeia de frame
pointers dentro dos limites da pilha da thread, lidos de `[anon:stack_and_tls:<tid>]`). As pilhas são
separadas pelo estado no momento (R = a correr ou na fila, S/D = bloqueada) e agregadas a partir de 10 s
depois do título.

Opções dos testes nativos (texto `options`): `force_crash=<teste>/<passo>` (levanta SIGSEGV nesse
passo, para provar que o runner continua), `inject_bug=1` (faz as verificações falharem), `bc_tol`,
`threads`, `png_scale`, `fsync`.

Tempos-limite: 2 min por teste nativo, 2,5 min por teste do jogo, 2 min para chegar ao título. Uma
corrida completa leva 2 min 10 s numa Adreno 650/830 e 3 min 10 s numa Mali-G57.

## 5. O zip e o summary.json

`zandatsu-diag_<família>_<aaaammdd-HHMM>.zip`, em `<pasta do app>/diag/` (ficam os 3 últimos):

| Entrada | Conteúdo |
|---|---|
| `summary.json` | esquema 1, abaixo |
| `aparelho.txt` | o mesmo relatório do aparelho do Exportar logs (`getprop` gráfico, arquivos do jogo, opções) |
| `tests/<id>.json` | o resultado completo de cada teste: `{id, status, durationMs, message, crashedAt?, steps[{name,status,ms,info}], details}` |
| `logs/<teste>.log` | o log do jogo em cada corrida do jogo (os últimos 2 MB) |
| `logs/renut_bad_pipelines.txt` | a lista do compile guard, se houver |
| `logs/prof_<variante>/` | o perfil de CPU de cada corrida de desempenho: `threads.csv`, `cpufreq.csv`, `stacks.txt` (endereços módulo+offset e o build-id de cada módulo), `process_*.txt`, `sched_<tid>_*.txt` |
| `logs/app.log` | as linhas do registo do app desde o início do teste (ADPF, launcher) |
| `images/*.png` | as imagens lidas de volta |

O esquema do `summary.json` está em [GPU_TEST.md §5](../en/GPU_TEST.md#5-the-zip-and-summaryjson)
(os nomes dos campos são em inglês e iguais em todos os ports: o analisador lê zips de todos).

## 6. Ler os resultados: diag-analyze.py

```
python3 tools/diag-analyze.py a.zip b.zip pasta/ [--json] [--csv saida.csv]
```

Tira relatórios repetidos, imprime uma linha por relatório (GPU, aparelho, SoC, Android, driver, app,
✔/✘/💥 por teste, desempenho fps / GPU ms / ms da thread principal) e depois um bloco por família de
GPU com quantos passaram, falharam e fecharam em cada teste e os passos onde fecharam. Um zip
quebrado é reportado e saltado. Dados de teste: `tools/diag-fixtures/make_fixtures.py`.

```
python3 tools/diag-profile.py a.zip [--symbols pasta] [--threads 10] [--stacks 12]
```

O perfil de CPU: por variante, a tabela das threads (corre / fila / dorme em %, trocas por segundo,
núcleos), as frequências e as pilhas da thread principal, da de render e das mais ocupadas, simbolizadas
com o `llvm-symbolizer` do NDK sobre as `.so` sem strip com o mesmo build-id (as do build e
`out/release-*/symbols/`; guardar as da release que se publica). Mais a matriz de acordar e o sleep do
`cpu_cores`.

## 7. Levar para outro jogo

Fica igual: a `libzdiag` (sem código do jogo), o `DiagService`, a lógica de processos e crashes do
runner, o formato do zip, o esquema, o analisador, a UI e os textos.

Muda por port:

| O quê | Zandatsu | Cada port |
|---|---|---|
| Famílias com problema conhecido | `GpuFamily.kt` (G615, G710/G720/G925, G57 MC2 pelo SoC, PowerVR, Adreno 7xx no driver do sistema, Xclipse) | as famílias das issues desse port |
| Modo de compilar do jogo | Renut `0037` (`swordman_diag_compile`, `swordman_diag_out`, `swordman_diag_compile_seconds`) | as mesmas três cvars na cache de pipelines desse port; em ports só com Xenia, compilar os pipelines da cache de shaders |
| Posição do crash | compile guard `cache/renut_compiling.bin` (16 × 96 bytes) | o guard do port, ou nenhum (aí só a última linha do log) |
| Cena de desempenho e o seu marcador de "pronto" | menu do título, `Title_Alpha` no log | uma cena a que o jogo chega sem save e sem toque |
| Linhas de desempenho lidas | `[renut] 10.0 s: … fps … GPU … ms`, `game thread, …`, Xenia `dbz3: perf fps=…` | as linhas periódicas do port |
| Pacote, prefixo do arquivo, URL das issues, link do Discord | `com.dfdx047.zandatsu`, `zandatsu-diag_` | os do port |

Depois, nas notas de versão do port: "rode o teste de GPU e mande o arquivo se o seu aparelho tem
problema".

## 8. Validação

Antes de publicar, em pelo menos uma Adreno e uma Mali:

1. Uma corrida completa: todos os testes passam, o zip abre, o `diag-analyze.py` lê-o.
2. **Crash forçado:** `--es diag_options force_crash=viewport_scissor/minimap/area_full`. Esperado:
   `viewport_scissor` = fechou, "fechou em viewport_scissor/minimap/area_full", e todos os testes
   seguintes rodam.
3. O APK de release (não só o debug): a biblioteca nativa vai no APK, a parte do jogo desencripta, o
   driver próprio carrega no `:diag`.
4. Menu de partilha, URL do GitHub (título e corpo preenchidos) e o aviso (`--ez prompt true` mostra-o
   em qualquer GPU).
5. Depois, um arranque normal do jogo não mostra aviso de crash.

## 9. Resultados de referência

Zandatsu 1.2.1, 04/11/2026:

| Aparelho | GPU / driver | Testes | Shaders do jogo 1 / 4 threads | Desempenho (menu do título, nativo) | Corrida |
|---|---|---|---|---|---|
| Retroid Pocket 5 | Adreno 650, Turnip (PurpleVK 25.1) | 10/10 | 776 em 7,0 s / 4,3 s | 30 fps, GPU 13,5 ms | 2 min 11 s |
| AYN Odin 3 | Adreno 830, Qualcomm 512.891.7 (APK de release) | 10/10 | 971 em 12,2 s / 5,0 s | 30 fps, GPU 11,3 ms | 2 min 11 s |
| RG Cube | Mali-G57, r40p0 | 10/10 | 653 de 889 em 40 s (limite) / 889 em 19,8 s | 30 fps, GPU 24,6 ms | 3 min 11 s |
| RG Cube, crash forçado | o mesmo | 9/10, `viewport_scissor` fechou em `minimap/area_full`, os 4 seguintes rodaram | — | — | 3 min 11 s |

O menu do título do MGR:R tem pacing de 30 fps. Nos Snapdragon a thread do jogo trabalha 13–15 ms e espera; numa POCO X7 Pro (Mali-G720) trabalha 30 ms e só chega a 33,6 fps, com a GPU a 11 ms. Leia o GPU ms e o ms da thread do jogo juntos.
