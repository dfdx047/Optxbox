# Roteiro do port: Xbox 360 → Android, em ordem

[English](../en/ROADMAP.md) · **Português (Brasil)**

Este é o ponto de entrada. Um port passa pelas fases abaixo **nesta ordem**; cada fase diz o que
ler, o que fazer e o que precisa estar valendo antes de seguir. Os outros documentos são o
detalhe de uma fase cada. Escrito a partir do Dragon Fury (Budokai 3), do Dragon Burst (Burst Limit)
e do Project SwordMan (Metal Gear Rising), mais o que os emuladores XenDroid e XenDroid Plus já
resolveram (2026-10-21).

## Sumário

- [Como trabalhar](#como-trabalhar-24102026)
- [Fase 0. Fixar as entradas e configurar o projeto](#fase-0-fixar-as-entradas-e-configurar-o-projeto)
- [Fase 1. Recompilar (descompilar + traduzir)](#fase-1-recompilar-descompilar--traduzir)
- [Fase 2. Port base: inicia, roda, sem crashes](#fase-2-port-base-inicia-roda-sem-crashes)
- [Fase 3. Diagnóstico desde o primeiro dia](#fase-3-diagnóstico-desde-o-primeiro-dia)
- [Fase 4. Imagem correta em todos os drivers](#fase-4-imagem-correta-em-todos-os-drivers)
- [Fase 5. Medir](#fase-5-medir)
- [Fase 6. Otimizar o caminho emulado](#fase-6-otimizar-o-caminho-emulado)
- [Fase 7. Renderizador nativo](#fase-7-renderizador-nativo)
- [Fase 8. Taxa de quadros, apresentação e lançamento](#fase-8-taxa-de-quadros-apresentação-e-lançamento)
- [Regras para todas as fases](#regras-para-todas-as-fases)
- [Registro de achados e becos sem saída](#registro-de-achados-e-becos-sem-saída)
- [Mapa dos documentos](#mapa-dos-documentos)

---

## Como trabalhar (24/10/2026)

**O Claude Code no terminal (Android Studio), no PC com os aparelhos no adb, é o método padrão.** Ele compila,
instala, joga, lê os logs e corrige sozinho, em minutos; ninguém exporta zips. O Project SwordMan foi de "o Renut
não compila" a 59 FPS no combate no RP5 numa noite assim.

1. Comece cada port pelo [`templates/port/CLAUDE.md`](../../templates/port/CLAUDE.md): aparelhos, build, como medir
   e validar, regras de driver e de licença. O Claude Code lê-o sozinho em cada sessão.
2. SDK: o SDK único de [`sdk/`](../../sdk/README.md) (uma série de patches para todos os ports).
3. Dê marcos, não passos ("faça o M2 no RP5"); peça tabela antes/depois e validação a cada mudança.
4. Uma conversa sem os aparelhos serve só para o que não precisa deles: estudar outros projetos, planear um marco
   grande, escrever o Optxbox. O [loop automático](AUTOTESTE.md) é opcional, para quando ninguém está no PC.

## Fase 0. Fixar as entradas e configurar o projeto

**Ler:** [RECOMPILACAO.md §2–4](RECOMPILACAO.md), [GUIA_DE_PORT.md §5](GUIA_DE_PORT.md#5-fase-0-configuração-do-projeto).

**Fazer:**

1. Disco Redump → `extract-xiso`; fixar o SHA-1 do XEX, o Title ID, o Media ID e a versão em
   `tools/versions.env`.
2. Fixar o fork e o commit do SDK; aplicar a série de patches compartilhada (0000–0098), começar a
   faixa própria do jogo (MGR: 0100+).
3. Copiar o esqueleto do app do port mais recente (hoje: SwordMan) — launcher, gerenciador de
   drivers, relatórios de crash, Exportar logs, autoteste do render, ferramentas de autoteste — em
   vez de partir do exemplo do SDK. Renomear o pacote e a tag de log.

**Pronto quando:** `tools/setup-sdk.sh` e `tools/build.sh none` rodam num PC limpo.

## Fase 1. Recompilar (descompilar + traduzir)

**Ler:** [RECOMPILACAO.md §5–9](RECOMPILACAO.md).

**Fazer:** codegen com a varredura de ponteiros de função nos dados; rodar o ciclo das funções em
falta (`unregistered.txt` → overrides → codegen) até o jogo chegar ao gameplay; compilar as quatro
bibliotecas; fazer o `build.sh` pular o codegen quando só os patches de GPU mudaram.

**Pronto quando:** o jogo chega aos menus sem nenhuma trap "UNREGISTERED indirect call".

## Fase 2. Port base: inicia, roda, sem crashes

**Ler:** [RECOMPILACAO.md §10](RECOMPILACAO.md#10-primeiro-arranque-e-triagem-de-crashes),
[GUIA_DE_PORT.md §6](GUIA_DE_PORT.md#6-fase-1-port-base).

**Fazer:** crashes nativos por backtrace + `llvm-addr2line` (nunca adivinhar a partir de hashes de
shader); condições de corrida do runtime (o Scudo pega o que o PC tolera); áudio, controles, saves;
o launcher lê o `ApplicationExitInfo` e distingue crash / boot falho / driver falho.

**Pronto quando:** 30 minutos de jogo nos dois aparelhos de teste (um Adreno, um Mali) sem crash.

## Fase 3. Diagnóstico desde o primeiro dia

**Ler:** [DIAGNOSTICO.md](DIAGNOSTICO.md), [AUTOTESTE.md](AUTOTESTE.md).

**Fazer:** linha perf a cada 5 s, passes terminados por causa, estatísticas da GPU (clock, % ocupada,
temperatura), amostrador de CPU por thread, o driver de cada sessão no log do app, Exportar logs, o
autoteste do render no jogo (replay congelado de um frame + fase de efeitos + chaves), captura de
frames (`.dfc`).
Opcional, mas recomendado: o ciclo de autoteste sem supervisão ([AUTOTESTE.md](AUTOTESTE.md)).

**Pronto quando:** um botão (ou um comando) gera um zip que responde "em que a GPU gasta o tempo, e
a imagem está correta" sem ninguém descrever a tela.

## Fase 4. Imagem correta em todos os drivers

**Ler:** [TURNIP.md §0 e §10](TURNIP.md), [LICOES_EMULADORES.md §1](LICOES_EMULADORES.md),
[GUIA_DE_PORT.md §8](GUIA_DE_PORT.md#8-fase-3-depurar-imagem-errada-ou-preta).

Corrigir a imagem **antes** de otimizar: uma otimização medida numa imagem quebrada não vale nada
(o SwordMan perdeu um dia de números do autoteste do render por causa de uma tela de transição branca
e de um frame preto no Turnip).

**Fazer, nesta ordem:**

1. **Padrões de driver que outros emuladores já provaram** (aplicar de uma vez, depois verificar):
   - Adreno 6xx + Turnip: `TU_DEBUG=push_consts_per_stage` (corrida das constantes compartilhadas →
     frames pretos, verde ou cinza lisos, texturas em mosaico).
   - Turnip no Adreno 6xx: memória do guest em **um storage buffer de 512 MB**
     (`REX_DBZ3_VK_MAX_STORAGE_BUFFER_RANGE_MB=512`). Sem isso o SwordMan no RP5 ficava preto;
     com isso apareceu o primeiro gameplay no Turnip (o Dragon Fury chegou ao mesmo em 2026-10).
   - Falhas de GPU no kgsl (`VK_ERROR_DEVICE_LOST`, "submit failed: Protocol error"):
     `depth_float24_convert_in_pixel_shader=true`; diagnosticar com `TU_DEBUG=sysmem`.
   - One UI / HyperOS: `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1`.
   - Tradutor de shaders: teste de zero das multiplicações nos bits no Turnip (o ir3 não compila
     `fmadz`); chavear o cache de pipelines do driver por `TU_DEBUG`/`IR3_*`/`FD_DEV_FEATURES`.
2. **Comparar drivers:** a mesma cena no driver da Qualcomm e no Turnip. Se a Qualcomm está certa
   e o Turnip não, o bug está num caminho só do Turnip (formatos, extensões, divisão do storage
   buffer, dynamic rendering) — desligar um de cada vez com o autoteste.
3. **Comparar com o Mali** (a outra GPU tile-based) para bugs comuns aos tilers.
4. Bugs genéricos de emulação que parecem bugs de driver (menus azuis/verdes lisos, vídeos
   transparentes, imagens desbotadas): ver [LICOES_EMULADORES.md §1.3](LICOES_EMULADORES.md).

**Pronto quando:** logos, vídeos, menus e gameplay estão corretos no Turnip, no driver da Qualcomm
e no Mali, e 10 execuções seguidas do autoteste não têm `DEVICE_LOST`.

## Fase 5. Medir

**Ler:** [FERRAMENTA.md](FERRAMENTA.md), [DIAGNOSTICO.md §6](DIAGNOSTICO.md#6-autoteste-do-render-no-jogo),
[LICOES_EMULADORES.md §3](LICOES_EMULADORES.md).

**Fazer:** uma cena fixa (o caminho do autoteste), os ms de GPU de referência do autoteste do render,
a fase de efeitos (custo de cada pixel shader), os tempos dos frames desenhados. Proteger cada
número: cache de pipelines quente (segunda execução), a chave confirmada no log, o aparelho
resfriado, o driver fixado, a cena realmente em gameplay (olhar a foto).

**Pronto quando:** você sabe os ms de GPU por frame em cada aparelho e os cinco passes ou shaders
mais caros.

## Fase 6. Otimizar o caminho emulado

**Ler:** [PADROES.md](PADROES.md), [FERRAMENTA.md §6](FERRAMENTA.md#6-o-ciclo-de-otimização),
[LICOES_EMULADORES.md §2](LICOES_EMULADORES.md).

**Fazer, do mais barato ao mais caro:**

1. Chaves que já estão na série do SDK (dedupe de resolves, pular draws nulos, render direto na
   textura, resolves diretos, uploads antecipados, clears em 1x, render targets diretos) — conferir
   cada uma com o autoteste do render, manter as que têm diferença de imagem zero.
2. Padrões A–D do XDK do PADROES.md (quebras de passe: clears em 4x, restauros de profundidade/cor,
   resolves sem leitor).
3. Otimizações portadas do upstream/emuladores, ordenadas no LICOES_EMULADORES.md §2 (untiling de
   texturas, pular transferências, 4x como 1x, R11G11B10 para 7e3, matemática de shader relaxada,
   divisão de envios).
4. Cortes por jogo: pular efeitos que custam tempo de GPU e não mudam a imagem (SwordMan: os pixel
   shaders do blur do glow).
5. Resolução (% interna e de saída), MSAA, modo de taxa de quadros por classe de aparelho.

**Pronto quando:** a meta é atingida (exemplo: RP5 720p 60 fps, Mali-G57 ≥ 30 fps desenhados) ou o
custo restante está em passes que precisam do renderizador nativo.

## Fase 7. Renderizador nativo

**Ler:** [RENDER_NATIVO.md](RENDER_NATIVO.md), [PADROES.md E–F](PADROES.md).

Substituir os passes mais caros por Vulkan nativo, um passo de cada vez, cada um validado pelo
autoteste do render contra o passe emulado.

**Ou o renderizador inteiro ao nível do Direct3D** ([RENDERIZADOR_D3D.md](RENDERIZADOR_D3D.md)): as funções de
Direct3D do jogo interceptadas e desenhadas por um renderizador do host (Renut, do mgr-nx-deko), sem EDRAM e sem
resolves. Escolha-o quando o caminho emulado tem um custo fixo que as otimizações não tiram (MGR, 23/10/2026).

## Fase 8. Taxa de quadros, apresentação e lançamento

**Ler:** [TAXA_DE_QUADROS.md](TAXA_DE_QUADROS.md), [GUIA_DE_PORT.md §12–14](GUIA_DE_PORT.md).

Apresentação FIFO, modo da tela, modo de 30 fps como frameskip com os tempos dos frames desenhados
no overlay, 120 / interpolação opcionais, classes de aparelho, a checklist de lançamento.

---

## Regras para todas as fases

1. **Turnip primeiro no Adreno; o driver do sistema continua sendo uma opção** ([TURNIP.md §0](TURNIP.md)):
   nada de fallback silencioso; depois de 3 boots falhos no Turnip, sugerir o driver do sistema com
   Salvar log + Discord.
2. **Toda mudança atrás de uma chave** (cvar ou env), lida em tempo de execução quando possível, com
   uma linha de log quando muda. Os diagnósticos não custam nada quando desligados.
3. **Nenhum ganho é declarado sem dados do aparelho**, e nenhuma correção entra sem reprodução.
   Manter três estados separados: compila, funciona no aparelho, benefício medido.
4. **Dois aparelhos, toda rodada:** um Adreno (Turnip) e um Mali. Instalar nos dois.
5. **Nunca editar um patch do SDK já publicado**; correções vão num patch novo.
6. **Ler o zip antes de adivinhar**: backtrace para crashes, a foto para afirmações sobre a imagem,
   a linha do driver para afirmações sobre o driver.

## Registro de achados e becos sem saída

Manter um por port (`docs/FINDINGS.md` no repositório do port) com três listas, para ninguém testar
de novo o que já está resolvido:

- **Estabelecido** (com a execução que prova).
- **Refutado — não revisitar sem um fato novo.**
- **Execuções inválidas — não devem ser contadas** (cena errada, cache frio, driver diferente do
  pretendido).

Entradas entre ports já conhecidas:

| Situação | Achado | Fonte |
|---|---|---|
| Estabelecido | O Turnip no Adreno 650 precisa da memória do guest num buffer único de 512 MB | DBZ3 2026-10-13; SwordMan rodada 9 |
| Estabelecido | A precisão relaxada `fp16` nos pixel shaders quebra o MGR (Raiden / cena brancos) | SwordMan 0114/0116 |
| Estabelecido | "Resolve sem memória" dá lixo no Turnip no MGR (escrita na memória forçada ali) | SwordMan 0115 |
| Estabelecido | O MGR no Mali-G57 é limitado pela GPU, não pela CPU (nenhuma thread perto de 100%) | SwordMan CpuSampler |
| Refutado | Trocar só a versão do Turnip corrige a imagem no RP5 (27 R1, 26 R8 normal/Sysmem, Purple T26) | SwordMan rodadas 7–8 |
| Refutado | A memória compartilhada esparsa está envolvida (nenhum driver a usa) | SwordMan rodada 8 |
| Inválido | Números do autoteste do render num frame de transição branco (tudo "0.00% image") | SwordMan rodadas 5–6 |

## Mapa dos documentos

| Fase | English | Português |
|---|---|---|
| 0–1 | [RECOMPILATION.md](../en/RECOMPILATION.md), [PORTING_GUIDE.md](../en/PORTING_GUIDE.md) | [RECOMPILACAO.md](RECOMPILACAO.md), [GUIA_DE_PORT.md](GUIA_DE_PORT.md) |
| 3 | [DIAGNOSTICS.md](../en/DIAGNOSTICS.md), [AUTOTEST.md](../en/AUTOTEST.md) | [DIAGNOSTICO.md](DIAGNOSTICO.md), [AUTOTESTE.md](AUTOTESTE.md) |
| 4 | [TURNIP.md](../en/TURNIP.md), [EMULATOR_LESSONS.md](../en/EMULATOR_LESSONS.md) | [TURNIP.md](TURNIP.md), [LICOES_EMULADORES.md](LICOES_EMULADORES.md) |
| 5–6 | [TOOL.md](../en/TOOL.md), [PATTERNS.md](../en/PATTERNS.md), [EMULATOR_LESSONS.md](../en/EMULATOR_LESSONS.md) | [FERRAMENTA.md](FERRAMENTA.md), [PADROES.md](PADROES.md), [LICOES_EMULADORES.md](LICOES_EMULADORES.md) |
| 7 | [NATIVE_RENDERER.md](../en/NATIVE_RENDERER.md) | [RENDER_NATIVO.md](RENDER_NATIVO.md) |
| 7 (nível do Direct3D) | [D3D_RENDERER.md](../en/D3D_RENDERER.md) | [RENDERIZADOR_D3D.md](RENDERIZADOR_D3D.md) |
| 8 | [FRAME_RATE.md](../en/FRAME_RATE.md) | [TAXA_DE_QUADROS.md](TAXA_DE_QUADROS.md) |
| Histórico | [BURST_LIMIT_SUMMARY.md](../en/BURST_LIMIT_SUMMARY.md) | [RESUMO_BURST_LIMIT.md](RESUMO_BURST_LIMIT.md) |
| SDK | [SDK_MERGE.md](../en/SDK_MERGE.md) | [FUSAO_SDK.md](FUSAO_SDK.md) (série do XenDroid Plus, `sdk-patches/`) |
