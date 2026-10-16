# Catálogo de padrões

Padrões que o `optxbox analyze` procura numa captura `.dfc`. Os quatro primeiros (A–D) vêm da
biblioteca D3D do XDK ou de como os jogos a usam com o EDRAM de 10 MB da Xenos; todos foram
encontrados à mão no port do Budokai 3 HD (DBZ3-Android) e viraram interruptores (cvars) no
runtime. A expectativa é que se repitam em outros jogos — principalmente o A, que usa shaders
embutidos no próprio XDK.

Cada entrada diz: o que o jogo faz, por que custa caro numa GPU tiler (Adreno, Mali) com a
emulação do Xenia, como a ferramenta detecta, e o interruptor usado no DBZ3 com o resultado
medido.

> Os nomes dos interruptores são os do DBZ3 (`dbz3_*`). Para outro jogo, gere um perfil com
> `optxbox profile > meujogo.json`, troque os nomes e passe `--profile meujogo.json`.

---

## A. `Clear()` do XDK = retângulo 4x MSAA de meia largura (`A_clear_msaa`)

**O que o jogo faz.** O `Clear()` do D3D do XDK não usa um comando de limpeza: desenha um
retângulo (RECTLIST, 3 vértices) com shaders embutidos — VS `1E6883FCCDE1F688` (posição xyz +
cor de vf95, stride 28 B) e PS `A4A965C189287B99` (`oC0 = r0`) — com posições em pixels
(`PA_CL_VTE_CNTL = 0x300`) num render target **4x MSAA de pitch 640**, que no EDRAM ocupa o
mesmo espaço de um alvo 1280 a 1x. Um draw de cor+profundidade e outro só de profundidade
(`RB_MODECONTROL = 5`) com os mesmos vértices. Logo depois o jogo desenha a 1x (pitch 1280) na
mesma base do EDRAM.

**Por que custa.** O Xenia guarda cada configuração de RT numa imagem própria: o clear vai
para uma imagem 4x, e a troca para a 1x obriga a uma transferência 4x → 1x (um passe de cópia
em tela cheia) e a fins de passe extras.

**Detecção.** Hash do VS e do PS do perfil (`xdk_clear_vs` / `xdk_clear_ps`), ou, sem hash, a
forma: RECTLIST de 3 vértices, RT 4x, `PA_CL_VTE_CNTL & 0x300`. Draws seguidos com os mesmos
shaders no mesmo RT contam como uma chamada. Verifica se o draw seguinte é 1x, mesma base de
cor e profundidade, pitch × 2 ("seguido de 1x: sim").

**Correção no DBZ3.** `dbz3_clear_to_1x` (patches 0041/0042): só durante o draw do clear,
escala do viewport × 2 e `RB_SURFACE_INFO` a 1x com pitch × 2; os registos são repostos no fim
(o D3D só reenvia blocos sujos). Cuidado conhecido: o fetch constant dos draws UP declara 48 B,
não confiar no tamanho. Resultado: **transfer 1,6 → 0,12 ms no Adreno 650, 8,7 → 0,8 ms no
Mali-G57**.

## B. Restauro da profundidade desenhado como cor (`B_depth_restore_as_color`)

**O que o jogo faz.** Antes de um passe que no EDRAM real pisa a zona da profundidade (no DBZ3,
a silhueta 512x512 de cada lutador, pitch 560), o jogo copia a profundidade (resolve 24_8) e
depois a desenha de volta **como cor na base da profundidade** (color base = depth base,
PS `ADCA7FBBCBF53B57` no DBZ3).

**Por que custa.** É outra configuração de RT: duas trocas de alvo (entrar e sair) por
ocorrência, mais o resolve da profundidade que só serve para isso. Com render targets diretos
(cada configuração na sua imagem) o passe intermediário nunca toca na imagem da profundidade,
então o restauro é inútil.

**Detecção.** Draws com `RB_COLOR_INFO.base == RB_DEPTH_INFO.base`, modo cor+profundidade,
máscara de cor ≠ 0, com pelo menos uma textura e sem ser o PS do clear. Confiança "alta" quando
o grupo lê uma cópia de profundidade resolvida no mesmo frame. A economia em passes considera
os vizinhos: se o RT antes e depois do grupo é o mesmo, os dois passes se juntam (2 fins de
passe a menos).

**Correção no DBZ3.** `dbz3_skip_depth_restore` (0045). Resultado: **fins de passe 37 → 28 por
frame nos dois aparelhos; Adreno 650 56–57 → 59–60 fps; Mali 19–20 → 20–24 fps**.

## C. Cópia da cor + restauro identidade (`C_identity_restore`)

**O que o jogo faz.** Resolve da cor do ecrã → passe em outro RT que aliasa o mesmo EDRAM →
draw de cópia de volta: VS de passagem (`B4ED697CB92C1759` no DBZ3), retângulo
(0,0)-(L,0)-(0,A) com UV 0/1, PS `oC0 = tfetch` (`6E57A6E305D5D69B`).

**Por que custa.** Um passe de tela cheia a mais, o resolve que o alimenta, e fins de passe.
Com render targets diretos é inútil (a imagem do ecrã não foi tocada).

**Armadilha.** Os efeitos de ecrã (brilho, especiais) usam **o mesmo PS** com vértices
transformados. Detectar só pelo hash quebrou os especiais no DBZ3 (ecrã preto). A ferramenta,
como o patch 0046, olha para os vértices.

**Detecção.** Draw opaco, ≤ 6 vértices, cujo VS foi desmontado o bastante para ler os
`vfetch` (slot, stride, offset, formato) e cujos vértices — lidos dos blocos de memória da
captura, com a troca de endian do fetch constant — formam um retângulo de tela cheia com UV
identidade; PS com exatamente 1 `tfetch`; lê uma textura que é destino de um resolve de cor do
mesmo frame vindo da mesma base/pitch/MSAA; e nenhum draw nesse RT entre o resolve e a cópia.
Também conta os draws com o mesmo PS que **não** são restauro (`same_ps_non_restore_draws`):
se for > 0, o interruptor precisa verificar os vértices.

**Correção no DBZ3.** `dbz3_rt_elide_restores` (0032) + `dbz3_rt_restore_identity_only`
(0046). Esperado: −4 resolves de tela cheia e −4 fins de passe por frame na luta.

## D. Resolves sem leitor (`D_unread_resolve`, `D_restore_only_resolve`)

**O que o jogo faz.** Um resolve para um destino que é sobrescrito por outro resolve para o
mesmo destino sem ninguém ler pelo meio; ou um resolve cujos únicos leitores são restauros
B/C (que vão ser saltados).

**Por que custa.** Cada resolve fecha o passe (o tiler grava cor + profundidade) e força a GPU
a esvaziar. No Adreno 650, com `dbz3_resolve_debug = 1` (resolves sem trabalho nenhum), a
categoria "resolve" continuou em ~9 ms: o custo é a quebra de passe, não o compute.

**Detecção.** Para cada resolve, percorre os eventos seguintes (atravessando frames) até o
próximo resolve com o mesmo destino; leitores = draws cujo PS faz `tfetch` de um slot com essa
textura (os slots vêm do ucode, não dos fetch constants velhos) e swaps com esse frontbuffer.
Sem leitores dentro da captura e sem sobrescrita aparece como `D_no_reader_in_capture`
(confiança baixa: pode ser lido pelo CPU ou mais tarde).

**Correção no DBZ3.** A parte de resolves do `dbz3_rt_elide_restores` (0032): decide pelo
frame anterior; se alguém ler de verdade, o resolve volta a ser feito.

---

## E. Cópia final identidade para o frontbuffer (`E_final_copy_identity`) — render nativo

**O que o jogo faz.** No fim do frame, Clear 4x + um quad que copia a imagem pronta (já com o
HUD) para o render target, multiplicada por uma cor constante, e um resolve para o frontbuffer.
No Burst Limit: VS `4666C5A9092B03DD`, PS `EC9B52789DD888F2` (`oC0 = tex · VS c5`).

**Por que custa.** Um passe de tela inteira + um resolve de 1280x720 só para mover a imagem; no
Mali, 14% do frame.

**Detecção.** Último quad do frame antes do resolve para o frontbuffer, textura do tamanho do
ecrã, cor constante = (1,1,1,1).

**Troca nativa.** Saltar o quad e o resolve e apresentar a textura direto (passo 1 em
[RENDER_NATIVO.md](RENDER_NATIVO.md)). Com a cor ≠ branco (fades), caminho normal.

## F. Profundidade linear num quad (`F_linear_depth_quad`) — render nativo

**O que o jogo faz.** Lê a profundidade resolvida num quad de tela inteira e escreve a
profundidade de vista (`A / (A - d·B)`, A/B nas constantes) num RT de 32 bits float, que é
resolvido para uma textura lida pelos efeitos (DOF, motion blur, glow).

**Por que custa.** Passe de tela inteira + resolve + a troca de formato do RT (transferência no
Xenia); no Mali, 22% do frame.

**Detecção.** Quad com textura `24_8` do tamanho do ecrã a escrever num RT `32_FLOAT`, seguido de
um resolve `32_FLOAT`.

**Troca nativa.** Um compute que lê o RT de profundidade e escreve a fórmula na textura do destino
(passo 2 em [RENDER_NATIVO.md](RENDER_NATIVO.md)).

## Achados genéricos

| id | o que é | como é detectado | interruptor DBZ3 |
|---|---|---|---|
| `rt_aliasing` | trocas entre configurações de RT que partilham a base do EDRAM | passes consecutivos com RT diferente e alguma base igual | `dbz3_rt_direct` (0028/0029) — o maior ganho do port |
| `resolve_cost` | custo base dos resolves | todos os resolves; estimativa = ¼ de fim de passe cada | `dbz3_direct_resolve_texture`, `dbz3_direct_resolve_skip_memory`, `dbz3_resolve_early_transition` |
| `heavy_fullscreen_shaders` | passes de tela cheia com ≥ 4 `tfetch` | vértices de tela cheia + contagem de `tfetch` no ucode | `dbz3_spec_texture_signs`, `dbz3_tex_implicit_lod` (0035: desenho ~14 → ~9 ms no 865) |
| `fx_*` | efeitos conhecidos (DOF, FXAA, brilho) | hash do PS no perfil (`effects`); sem hash, cadeia de resolves reduzidos com a proporção do ecrã | `dbz3_fx_dof`, `dbz3_fx_fxaa`, `dbz3_fx_bloom` (opcionais: mudam a imagem) |

`pass_breaks` (`dbz3_hoist_uploads`) não sai da captura: uploads e barreiras não estão no
`.dfc`. Veja a linha "fins de passe" com `optxbox perf`.

## Estimativas

- **Fins de passe poupados** são contados no modelo mínimo de passes da captura (um passe =
  draws seguidos no mesmo RT sem resolve pelo meio). O runtime real tem mais passes (uploads,
  barreiras), por isso o número real é igual ou maior.
- **ms estimados** = fins de passe poupados × custo por fim de passe do aparelho (`--device`:
  `mali` 0,5 ms medido no G57; `adreno6xx` 0,4 ms derivado no 650; `generic` 0,3 ms sem
  medição), escalado pela área do alvo. Subestima transferências 4x → 1x (padrão A: o modelo
  dá ~1 ms/f; no Mali o ganho medido foi ~8 ms/f).
- **ms captura** = soma do tempo por draw do `.timing.txt`, onde cada draw roda no seu próprio
  passe: inflacionado, serve para comparar entre achados, não para somar.
- Os achados **não somam**: B, C e D muitas vezes removem os mesmos passes.
