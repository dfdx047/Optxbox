# Guia de Port: Jogos de Xbox 360 Recompilados para Android

[English](../en/PORTING_GUIDE.md) · **Português (Brasil)**

Este guia descreve como portar para Android um jogo de Xbox 360 recompilado estaticamente (ReXGlue
SDK, com o backend de GPU Vulkan derivado do Xenia), de um projeto vazio até um renderizador nativo.
Ele se baseia em dois ports feitos com este método, **Dragon Fury** (Dragon Ball Z Budokai 3 HD,
"DBZ3") e **Dragon Burst** (Dragon Ball Z: Burst Limit, "BL"), e no estudo de outros três ports para
Android. Todos os números vêm de logs gravados em aparelhos reais; o que ainda não foi testado em
aparelho está indicado.

## Sumário

1. [Resumo](#1-resumo)
2. [Ports de referência](#2-ports-de-referência)
3. [Por que a emulação da GPU é cara em celulares](#3-por-que-a-emulação-da-gpu-é-cara-em-celulares)
4. [Como escolher o caminho de render](#4-como-escolher-o-caminho-de-render)
5. [Fase 0: configuração do projeto](#5-fase-0-configuração-do-projeto)
6. [Fase 1: port base](#6-fase-1-port-base)
7. [Fase 2: primeira imagem](#7-fase-2-primeira-imagem)
8. [Fase 3: depurar imagem errada ou preta](#8-fase-3-depurar-imagem-errada-ou-preta)
9. [Fase 4: medir](#9-fase-4-medir)
10. [Fase 5: otimizar o caminho emulado](#10-fase-5-otimizar-o-caminho-emulado)
11. [Fase 6: renderizador nativo](#11-fase-6-renderizador-nativo)
12. [Classes de aparelho](#12-classes-de-aparelho)
13. [Regra fixa de todos os ports](#13-regra-fixa-de-todos-os-ports)
14. [Checklist de um port novo](#14-checklist-de-um-port-novo)
15. [Referências](#15-referências)

Documentos relacionados: [RENDER_NATIVO.md](RENDER_NATIVO.md) (método do renderizador nativo, passo
a passo), [DIAGNOSTICO.md](DIAGNOSTICO.md) (logs e diagnósticos que todo port precisa ter),
[FERRAMENTA.md](FERRAMENTA.md) (como usar o OptXbox), [PADROES.md](PADROES.md) (catálogo de padrões
de GPU conhecidos).

---

## 1. Resumo

1. A CPU não é o problema. O código PowerPC recompilado para ARM64 roda bem mesmo em SoCs
   intermediários.
2. O problema é a GPU. Emular a GPU do Xbox 360 (Xenos) no nível dos registradores e do EDRAM, como
   faz o Xenia, custa muito mais tempo de GPU do que o próprio jogo precisa, e os drivers Android mais
   antigos (Qualcomm nos Adreno 6xx, Mali) penalizam exatamente o que essa emulação faz.
3. Nas GPUs tiler (Adreno, Mali) o custo dominante acabou sendo o **número de passes de render**, e
   não a aritmética dos shaders: cada fim de passe grava e recarrega a cor e a profundidade de
   1280x720.
4. O caminho emulado vai longe com patches direcionados (DBZ3: 60 fps num Snapdragon 865), mas não o
   bastante para GPUs da classe Mali (DBZ3: 22–24 fps num Mali-G57).
5. Os ports que rodam em hardware fraco **não emulam a GPU**: interceptam o jogo acima dela (funções
   da biblioteca D3D do XDK, ou funções do motor) e desenham com um renderizador Vulkan próprio. A
   biblioteca D3D do XDK é a mesma em todos os jogos de Xbox 360 (só mudam a versão e os endereços),
   por isso o nível D3D é o investimento reutilizável.
6. Meça antes de otimizar: capturas de frame, tempo de GPU por draw e por passe, shaders do jogo
   desmontados. Sem isso não há como saber o que otimizar.

---

## 2. Ports de referência

| | Unleashed Android | Skate3-Mobile | RB2-Android | Dragon Fury (DBZ3) | Dragon Burst (BL) |
|---|---|---|---|---|---|
| Base | UnleashedRecomp (XenonRecomp) | ReXGlue (fork próprio) | ReXGlue SDK v0.10 | ReXGlue SDK v0.10 | BL Recompiled, fork do ReXGlue baseado na v0.10 |
| Render | Nativo, nível D3D | Nativo, nível motor + D3D | Emulado (Xenia) + 37 patches | Emulado (Xenia) + patches 0001–0048 | Emulado + patches 0000–0072, troca nativa de passes, passos 1–4 |
| Shaders | Ucode do jogo → HLSL offline (XenosRecomp) → SPIR-V embutido | HLSL escrito à mão (4,1 mil linhas), SPIR-V offline | Tradução do Xenia em tempo de execução | Tradução do Xenia em tempo de execução, especializada (0035) | Tradução do Xenia em tempo de execução, especializada |
| Resolves | A textura aponta para a superfície (sem cópia) | Não existem (render targets próprios) | Resolve fundido em compute | Escrita direta na imagem da textura (0038) | Escrita direta, eliminação de duplicados, desenho direto na textura (passo 4) |
| Alvo mínimo | Adreno 7xx com Turnip; Mali Valhall com Vulkan 1.3 | SD695 / Adreno 619, Mali-G57 | Adreno 7xx/8xx com Turnip | Adreno 650 (driver do sistema), Mali-G57 | Adreno 650 (driver do sistema), Mali-G57 |
| Código de render específico do jogo | ~8,5 mil linhas (`gpu/video.cpp`) | ~35 mil linhas + 4,1 mil de HLSL | nenhum (tudo no SDK) | nenhum (tudo em patches do SDK) | nenhum (tudo em patches do SDK) |

### 2.1 Unleashed Recompiled Android (SansNope)

- **Como desenha:** `UnleashedRecomp/gpu/video.cpp` substitui 42 funções da biblioteca D3D do jogo
  com `GUEST_FUNCTION_HOOK(sub_XXXXXXXX, Função)`: `CreateDevice`, `CreateTexture`,
  `LockTextureRect`/`UnlockTextureRect`, `CreateVertexBuffer`/`Lock`/`Unlock`, `CreateIndexBuffer`,
  `CreateSurface`, `SetRenderTarget`, `SetDepthStencilSurface`, `Clear`, `SetViewport`,
  `SetScissorRect`, `SetTexture`, `SetStreamSource`, `SetIndices`, `SetVertexDeclaration`,
  `CreateVertexShader`/`SetVertexShader`, `CreatePixelShader`/`SetPixelShader`, `DrawPrimitive`,
  `DrawIndexedPrimitive`, `DrawPrimitiveUP`, `StretchRect` (o resolve), `Present`, `GetBackBuffer`,
  `D3DXFillTexture` e outras. O jogo nunca escreve comandos PM4: cada chamada D3D vira um comando numa
  fila (`g_renderQueue`) consumida por uma thread de render que fala com Vulkan/D3D12 pela RHI
  "plume".
- **Shaders:** o ucode Xenos de cada shader é convertido para HLSL no PC, na compilação
  (`tools/XenosRecomp`), compilado com DXC para SPIR-V e DXIL, comprimido com zstd e embutido no
  executável. Em tempo de execução os shaders são procurados pelo hash; nada é traduzido. O README do
  XenosRecomp avisa que outros jogos vão precisar de ajustes (container dos shaders, indexação dinâmica
  de registradores).
- **Resolves (`StretchRect`):** sem cópia. A textura de destino passa a referenciar a superfície de
  origem (`texture->sourceSurface = surface`); só há resolve real com MSAA.
- **Texturas:** criadas no host em `CreateTexture`; os dados chegam no `UnlockTextureRect` ou direto
  dos arquivos DDS do jogo. Sem suporte a BC na GPU (Adreno com Turnip, Mali), transcodificação na CPU.
- **Android:** swapchain RGBA (a WSI do Android não expõe BGRA), swapchain recriado quando o
  `ANativeWindow` muda, `ANativeWindow_setFrameRate` acima de 60 Hz, sem MSAA por padrão, resolução de
  50% por padrão. Drivers Turnip por geração de Adreno (`TU_DEBUG=sysmem,nobin` no 8 Elite: ~12 ms de
  GPU contra ~26 ms no driver da Qualcomm). Mali: só Valhall com Vulkan 1.3.
- **Lição:** o método mais limpo e mais reutilizável. As 42 funções existem em todos os jogos de
  Xbox 360 (mesma biblioteca do XDK); mudam o endereço e alguns detalhes de versão.

### 2.2 Skate3-Mobile (Buku313, renderizador de mchughalex)

- **Como desenha:** hooks em três níveis (`src/skate3_native_render.cpp`, `skate3_native_scene*.cpp`,
  ~35 mil linhas): funções do **motor** do jogo (RenderMesh, lista de draws da cena, registro de
  texturas, matrizes e paletas de ossos), lendo as structs do jogo por offsets descobertos à mão;
  funções **D3D** (`SetPending_AluConstants`, `SetPending_RenderStates`, `SetIndices`,
  `SetStreamSource`, `DrawIndexedVertices`, `DrawVertices`, `Set*Shader`, `SetViewport`, `Swap`); e
  funções de **lógica** (gerenciador "LivingWorld", spin-waits) para economizar CPU.
- O hook sobrepõe a função recompilada:
  `extern "C" REX_FUNC(sub_XXXXXXXX) { ...; __imp__sub_XXXXXXXX(ctx, base); ... }`.
- **Shaders escritos à mão** (`src/native/shaders/*.hlsl`), vários transcritos do ucode do jogo e
  comparados pixel a pixel com um interpretador de ucode; SPIR-V gerado offline (DXC, Vulkan 1.1).
  Constantes de material lidas dos bancos de constantes do jogo a cada frame.
- **Texturas:** untile e troca de endian na CPU a partir dos fetch constants, em threads de trabalho,
  com cache LRU e orçamento de RAM. DXT1/3/5 descomprimidos na CPU para RGBA8 (ou RGB565) onde a GPU não
  tem BC (Mali). Mips de topo descartados em aparelhos com menos de 4 GB.
- **Caminho emulado:** continua existindo, mas com `native_render_suppress_emulated_draws` o command
  processor ignora draws e resolves; fica só para lightmaps, menus com render-to-texture e vídeos.
- **Android:** threads distribuídas por cluster (CP, render e áudio nos núcleos rápidos; XMA, arquivos
  e carregamentos nos lentos), ThinLTO, no máximo 4 descriptor sets (Adreno 619/650), compilação de
  pipelines assíncrona, preset "Performance" para Mali (512x288, sem sombras/SSAO/HDR, metade da
  distância de desenho).
- **Ferramentas de engenharia reversa:** trace de entradas de função (`skate3_guest_trace.cpp`),
  captura de todos os draws com bancos de constantes e snapshots de memória
  (`skate3_native_diagnostics.cpp`), desmontador de ucode, chave nativo/emulado (F5).
- **Lição:** chega ao hardware mais fraco, mas é engenharia reversa do motor de um jogo específico;
  fora a infraestrutura, nada é reutilizável em outro jogo.

### 2.3 RB2-Android (moddedrounds, a partir do port do THP8)

- **Só caminho emulado** (Xenia), com 37 patches ao ReXGlue SDK v0.10. Roda a ~60 fps num
  Snapdragon 8 Gen 2 (Adreno 740, Turnip) com ~12 ms de GPU; o driver da Qualcomm mostra artefatos.
- Patches de maior efeito (ver `patches/rexglue-sdk-android/` nesse repositório):
  - **0002** o presenter recompilava o pipeline final a cada frame (84% da thread da UI);
  - **0009** o armazenamento de shaders/pipelines nunca era lido no Android (`fopen("a+")` começa no
    fim do arquivo na libc do Android);
  - **0003/0007/0010/0020** uploads e cargas de texturas antes do passe (menos passes partidos);
  - **0018** `gpu_implicit_texture_lod` e `gpu_static_texture_signs` (o problema que o patch 0035 do
    DBZ3 resolve com specialization constants em vez de variantes de tradução);
  - **0021/0022** resolve fundido (um compute lê o render target e escreve na memória do guest);
  - **0013/0028/0032** páginas voláteis (comparar com uma cópia em vez de proteger a memória:
    `mprotect` chegava a 36% da thread do CP);
  - **0026/0029** custos de CPU do command processor (mapa de texturas, splice, scratch);
  - **0012** `vkWaitForFences(0)` vira espera sem fim no Turnip/kgsl: queries de conclusão;
  - **0033** vblank do guest sincronizado com o vsync da tela (Choreographer);
  - **0035** áudio 5.1 convertido para estéreo.
- Hooks do jogo: só resolução (render targets de 1280x720 escalados) e o vsync do jogo trocado por um
  sleep. Afinidade de threads e ADPF (`APerformanceHint`) no app.
- **Lição:** é o máximo que o caminho emulado dá. Suficiente em Adreno 7xx/8xx com Turnip,
  insuficiente para Adreno 6xx com o driver da Qualcomm e para Mali.

### 2.4 Dragon Fury (DBZ3): resultados medidos

- Retroid Pocket 5 (Snapdragon 865, Adreno 650), driver do sistema, luta a 1280x720:
  - no início ~39–44 ms de GPU por frame (desenho, transferências, resolves, texturas);
  - depois dos patches 0028–0046 no caminho emulado: **59,9 fps**, GPU ~14,5 ms (desenho ~7,4 ms em
    ~22 passes, resolve ~6,5 ms).
- Anbernic RG Cube (Unisoc T770, Mali-G57), driver do sistema: de 12–14 fps (GPU 70–83 ms) para
  **22–24 fps** em luta (GPU 42–44 ms: desenho ~22,7, resolve 12–14, transfer ~2,1).
- Turnip no Adreno 650: geometria certa só com a memória do guest num único storage buffer de 512 MB
  (fora da especificação); texturas sempre erradas. Abandonado.
- Burst Limit, 2026-10-16 22:22, RP5 com Turnip v26.3.0-R6: o mesmo sintoma (texturas do jogo
  erradas, geometria certa) em todos os estados do autoteste. O que só corre no Turnip dos 6xx:
  memória do guest em 4 storage buffers (128 MB) e texturas BC nativas. O Dragon Burst passou a
  aplicar sozinho, com driver alternativo, o buffer único de 512 MB e, nos Adreno 6xx, BC
  descomprimido. A cache de pipelines do driver passou a ser um ficheiro por driver.
- O frame do jogo: ~400 draws e ~30 shaders; cadeia de brilho 1280 → 320x184 → 160x96 → 80x48;
  silhuetas dos lutadores em 512x512; 15–21 resolves por frame. O jogo inteiro usa ~33 shaders.
- Os draws mais caros são passes de tela cheia (desfoque dependente da profundidade, FXAA), porque
  cada leitura de textura traduzida pelo Xenia carrega ramos por pixel (sinal da textura, gamma,
  amostragem signed) e gradientes explícitos. O patch 0035 especializa isso (1329 → 450 instruções no
  shader de desfoque).
- Nas GPUs tiler o custo dominante foi o **número de passes**: cada fim de passe grava e recarrega a
  cor e a profundidade de 1280x720 (~0,5 ms no G57).

### 2.5 Dragon Burst (BL): resultados medidos

Feito sobre a infraestrutura do Dragon Fury: os 49 patches do Dragon Fury foram refeitos sobre o SDK
do BL, e depois vieram os patches específicos 0049–0072.

| Configuração (RP5, luta, efeitos ligados) | fps | GPU ms | desenho | transfer | resolve | texturas |
|---|---:|---:|---|---|---:|---:|
| Otimizações do Dragon Fury desligadas | 12–16 | 60–80 | 32–49 ms / 25–31 passes | 5–9 ms | 12–15 ms | 8–12 ms |
| Otimizações do Dragon Fury ligadas | 41–57 | 17–23 | 7–11 ms / 21–28 passes | 0 | 8,5–10,5 ms | 0,5 ms |

- As otimizações do Dragon Fury valeram num segundo jogo (RP5 de 25 para 48 fps em luta já na
  primeira rodada de testes).
- No RG Cube (Mali-G57) com as otimizações: 13–17 fps com efeitos, 17–19 sem. Os passos do
  renderizador nativo levaram depois a 21,7 fps (passo 2) e a uma referência de 43,6 ms / 22,4 fps no
  autoteste de 2026-10-16 (ver [RENDER_NATIVO.md](RENDER_NATIVO.md#8-resultados-do-autoteste-2026-10-16)).

---

## 3. Por que a emulação da GPU é cara em celulares

O Xenia emula a Xenos no nível do hardware. No PC sobra GPU; no celular, cada um destes itens custa:

1. **EDRAM e resolves.** A Xenos desenha em 10 MB de EDRAM e copia ("resolve") para a memória
   principal. O Xenia guarda os render targets em imagens do host e, a cada resolve, despeja o render
   target num buffer, converte para o layout em tiles do Xbox na memória do guest, e depois a cache de
   texturas faz o caminho inverso (untile) para o jogo poder ler. São 2 a 3 passes de compute por
   resolve a 1280x720, 15–21 vezes por frame.
2. **Transferências de propriedade.** Quando dois render targets compartilham o mesmo trecho de EDRAM
   (os jogos reaproveitam endereços), o Xenia copia o conteúdo de um para o outro.
3. **Passes partidos.** Nas GPUs tiler (Adreno, Mali), cada fim de passe grava o tile na memória e o
   passe seguinte o carrega de novo. Uploads, barreiras e cópias no meio do frame partem passes. Em
   1280x720 com RGBA8 + D24S8 são ~7,4 MB em cada sentido.
4. **Shaders traduzidos genéricos.** Cada shader é traduzido sem saber o formato das texturas, o
   formato do render target nem que constantes serão usadas: cada leitura de textura leva um `switch`
   por componente, duas amostragens, gamma por partes e gradientes explícitos; a memória do guest é
   lida por storage buffers com troca de endian por vértice; a regra 0 × ∞ = 0 da Xenos custa 3–4
   instruções por multiplicação.
5. **Drivers.** O driver da Qualcomm dos Adreno 6xx (Vulkan 1.1) compila mal shaders grandes, não tem
   `scalarBlockLayout` (o ReXGlue tinha constantes fora do std140) e tem bugs com o caminho do Xenia.
   O Turnip resolve isso nos 7xx/8xx, mas não no 650 no caso do DBZ3. O Mali não tem texturas BC e não
   tem features que o Xenia exige (ver a [seção 12](#12-classes-de-aparelho)).

Um renderizador nativo elimina 1, 2 e 3 (os render targets são do host; o resolve vira "esta textura
é aquela imagem") e 4 (shaders traduzidos para um caso concreto ou escritos à mão), e exige muito
menos do driver.

---

## 4. Como escolher o caminho de render

```
O jogo roda no ReXGlue/Xenia no PC?
 └─ sim → medir no aparelho mais fraco do alvo (Fase 4)
           ├─ GPU por frame ≤ 70% do orçamento (≤ 11 ms a 60 fps) com os patches existentes
           │    → ficar no caminho emulado; aplicar a Fase 5
           └─ acima disso, ou Mali / Adreno 6xx com driver do sistema como alvo
                → trocar passes por código nativo (RENDER_NATIVO.md), depois renderizador no nível D3D
                   ├─ cobre tudo → pronto
                   └─ partes do jogo usam truques de GPU que o nível D3D não vê
                      (memexport, leitura direta do EDRAM, PM4 escrito à mão)
                        → esses casos ficam no caminho emulado, ou hooks do motor (estilo Skate 3)
```

Regra prática: **se o alvo inclui Mali ou Adreno 6xx sem Turnip, planeje o renderizador nativo
cedo.** O DBZ3 precisou dos patches 0028–0046 para chegar a 60 fps no Snapdragon 865 pelo caminho
emulado, e o Mali-G57 ficou em 22–24 fps; o Skate 3, com renderizador nativo, roda num SD695.

---

## 5. Fase 0: configuração do projeto

O objetivo desta fase é um build reproduzível: os mesmos commits e os mesmos patches geram sempre o
mesmo APK. A estrutura abaixo é a usada pelo Dragon Burst e pelo Dragon Fury.

### 5.1 Estrutura do repositório

| Caminho | Conteúdo |
|---|---|
| `tools/versions.env` | Commits fixados do projeto de recompilação original e do SDK dele, mais o SHA-1 do `default.xex` esperado |
| `tools/setup-external.sh` | Clona o projeto original no commit fixado, com os submódulos usados |
| `patches/NNNN-*.patch` | Patches do SDK, aplicados em ordem em `external/<jogo>/thirdparty/rexglue-sdk` |
| `patches/game/NNNN-*.patch` | Patches do jogo, aplicados em `external/<jogo>` |
| `tools/apply-patches.sh` | Aplica os dois conjuntos; pode ser repetido (os patches aplicados ficam marcados) |
| `tools/codegen.sh` | Roda o codegen do ReXGlue no `.iso` ou no `default.xex` do usuário; escreve `generated/` |
| `app/` | App Android: launcher, activity do jogo, JNI, build nativo (`libmain.so`) |

O código gerado e os arquivos do jogo nunca vão para o git.

### 5.2 Passos do build

1. Instale as ferramentas. O Dragon Burst usa o Android Studio ou o SDK de linha de comando com o
   **NDK 28.2.13676358**, JDK 17, clang 20+, cmake 3.25+, ninja e os pacotes de desenvolvimento que a
   ferramenta de codegen do SDK pede no Linux (x11-xcb e wayland-client, via pkg-config).
2. Baixe o projeto original e aplique os patches:

   ```bash
   bash tools/setup-external.sh
   bash tools/apply-patches.sh
   ```

3. Gere o código recompilado a partir da sua cópia do jogo:

   ```bash
   bash tools/codegen.sh ~/Jogos/Jogo.iso
   ```

4. Compile e instale:

   ```bash
   ./gradlew assembleRelease
   bash tools/install.sh
   ```

   `-Pdf.uiOnly=true` compila só o launcher (rápido, sem o jogo).

### 5.3 Regras para os patches

- **Nunca altere um patch já publicado.** O `apply-patches.sh` marca o patch como aplicado, então uma
  versão nova de um patch já aplicado é ignorada sem aviso nas máquinas que aplicaram a antiga. Uma
  correção sempre entra num patch novo (no Dragon Burst, a primeira correção do 0066 se perdeu assim e
  teve de sair como 0067).
- Para mudar de versão do projeto original: troque os commits em `tools/versions.env`, rode
  `setup-external.sh` e `apply-patches.sh` num clone limpo, refaça os patches que não aplicam mais
  (cherry-pick dos commits dos patches sobre a versão nova num repositório de trabalho do SDK e
  exportação de novo com `git diff --full-index -M c~1 c`, um arquivo por commit), rode o `codegen.sh`
  de novo, compile e faça uma rodada de testes.
- Mantenha o prefixo de log (`dbz3: `) e os nomes de cvar `dbz3_*` ao reaproveitar os patches em outro
  jogo: eles são o contrato lido pelo OptXbox. O Dragon Burst os manteve de propósito.

### 5.4 Configuração do runtime sem recompilar

- O `cvars.txt` na pasta do app (`nome = valor`, `#` comenta) vira variáveis `REX_NOME`: dá para testar
  opções do runtime sem um build novo. `env:NOME = valor` define variáveis do driver (por exemplo
  `env:TU_DEBUG = sysmem`).
- Driver Vulkan alternativo (Turnip): o `.so` colocado na pasta de drivers do app é carregado com o
  libadrenotools; apagá-lo volta ao driver do sistema. Snapdragons suportados, builds, variáveis de
  ambiente e limites: [TURNIP.md](TURNIP.md).

---

## 6. Fase 1: port base

Checklist do que já quebrou em pelo menos um dos ports e tem correção conhecida:

- **Compilação:** `-march=armv8.2-a` em tudo (jogo e SDK): atômicos LSE em linha em vez de chamadas
  `__aarch64_cas*`. `-ffp-contract=off` no código recompilado (o clang funde `a*b+c` e muda os
  resultados em relação ao PowerPC). ThinLTO no Release (Skate 3). Evite extensões como CRC sem
  confirmar o SoC (SIGILL em aparelhos antigos).
- **libc do Android:** `fopen("a+")` começa a ler no **fim** do arquivo. Faça seek para 0 antes de ler
  caches de shaders/pipelines, senão tudo é recompilado a cada abertura.
- **Swapchain:** a WSI do Android só expõe formatos RGBA; o Xenia e o Unleashed assumiam BGRA. Recrie o
  swapchain quando o `ANativeWindow` mudar (voltar do segundo plano dá tela preta com áudio).
  `ANativeWindow_setFrameRate` para telas de 90/120 Hz.
- **Tamanho da janela:** a janela do jogo tem de ser tela cheia no Android. No DBZ3 o jogo a criava
  com `fullscreen=false` (para o launcher do PC), o que dava uma superfície de 1920x918 numa tela de
  1920x1080 (0048).
- **Presenter:** guarde o formato do swapchain (senão o pipeline final é recompilado a cada frame).
- **Constantes de shader em std140:** sem `scalarBlockLayout` (driver da Qualcomm, Vulkan 1.1),
  qualquer struct de constantes fora do std140 dá cores ou sinais errados, ou derruba o compilador do
  driver (patch 0026 do DBZ3).
- **Storage buffers:** um `maxStorageBufferRange` de 128 MB divide a memória do guest em 4 buffers e
  põe um `switch` em cada acesso; no Adreno 8xx é um buffer só.
- **Espera em fences:** o Turnip/kgsl pode transformar `vkWaitForFences(0)` numa espera sem fim e
  devolver `VK_TIMEOUT` numa espera infinita: repita em vez de reutilizar buffers.
- **Features obrigatórias:** o Mali-G57 não tem `vertexPipelineStoresAndAtomics` nem
  `fillModeNonSolid`; o caminho emulado nem abre até elas virarem opcionais (patches 0036/0037 do
  DBZ3).
- **Sincronização do guest:** o runtime POSIX tem de reproduzir exatamente a semântica dos eventos do
  NT. No Dragon Burst, o `PulseEvent` perdia o sinal quando a thread estava entre soltar o mutex e
  esperar (0054), e um evento de reset automático usado nos dois sentidos de um aperto de mão thread
  principal ↔ worker deixava a thread principal roubar o próprio sinal (0057). Os dois travavam o jogo
  na abertura com tela preta. Cada correção veio com um teste de estresse do padrão exato.
- **Threads:** CP, render e a thread principal do jogo nos núcleos rápidos, XMA e arquivos nos lentos;
  ADPF (`APerformanceHint`) com a duração do frame; nenhum spin-wait ocupando um núcleo.
- **Áudio:** 5.1 convertido para estéreo (no DBZ3 as vozes estão no canal central); relógio do áudio
  isolado das paradas da saída do Android.
- **Ciclo de vida:** pausar as threads do guest em segundo plano; páginas de 16 KB (Android 15+).
- **Launcher:** importação do jogo com verificação da versão, drivers (adrenotools), controles por
  toque, logs exportáveis sem adb, captura de frames pelo menu do jogo.

---

## 7. Fase 2: primeira imagem

1. Coloque a instrumentação antes do primeiro teste em aparelho. O conjunto mínimo está em
   [DIAGNOSTICO.md](DIAGNOSTICO.md#1-diagnósticos-obrigatórios): linha perf a cada 5 s, fins de passe
   por causa, captura de dois frames, tempo de GPU por draw, Exportar logs. Sem isso o primeiro teste
   não gera dados utilizáveis.
2. Rode o jogo primeiro no aparelho mais fraco do alvo. O Dragon Burst e o Dragon Fury usam um Retroid
   Pocket 5 (Snapdragon 865 / Adreno 650) e um Anbernic RG Cube (Unisoc T770 / Mali-G57).
3. Jogue uma cena fixa (um menu e a cena mais pesada, por exemplo uma luta), tire uma captura em cada
   uma e exporte os logs.
4. Resuma a rodada com `optxbox report` (ver [FERRAMENTA.md](FERRAMENTA.md#4-uma-rodada-de-testes)) e
   anote o resultado no documento de estado do port, com o horário do zip, o aparelho e a configuração.
5. Se a tela estiver preta ou errada, vá para a Fase 3 antes de medir qualquer coisa. Números de
   desempenho de uma imagem errada não são comparáveis.

No Dragon Burst, a rodada 1 já mostrou o formato do trabalho pela frente: o jogo abria nos dois
aparelhos, os menus estavam certos e todas as lutas estavam pretas.

| Zip | Aparelho | Otimizações da GPU | fps luta | GPU ms luta | Fins de passe/f | fps menus |
|---|---|---|---:|---:|---:|---:|
| 19:46 | RP5 | desligadas | 25 | 39,0 | 44 | 54 |
| 19:53 | RP5 | ligadas | 48 | 18,5 | 31 | 58 |
| 20:07 | RG Cube | ligadas | 14 | 70,0 | 24 | 44 |

---

## 8. Fase 3: depurar imagem errada ou preta

Corrija a imagem antes de otimizar. Um renderizador nativo feito sobre uma imagem errada só esconde o
bug. O método abaixo é o que encontrou a luta preta do Dragon Burst em onze rodadas de testes.

### 8.1 Nenhum frame (o jogo trava)

1. Veja se o jogo apresenta alguma coisa: os diagnósticos do runtime escrevem `dbz3: gpu-diag` a cada
   2 s e `dbz3: VdSwap #n` a cada swap (Dragon Burst 0055).
2. Aos 10 s e aos 20 s, liste as threads do guest presas numa espera, com o objeto e quantos sinais ele
   recebeu (0056). Uma thread esperando para sempre por um evento que foi sinalizado aponta para um bug
   de sincronização no runtime, não na GPU.
3. Reproduza o padrão exato num teste de estresse no PC, corrija e confirme que o código antigo falha e
   o novo passa (0054, 0057).

### 8.2 Há frames, mas a imagem sai preta ou errada

Siga estes passos em ordem. Cada um descarta uma classe de causas com evidência.

1. **Descreva o sintoma com precisão.** Que telas estão erradas (no BL: menus 2D certos, lutas pretas),
   em que aparelhos (o Mali também ficava preto, então não era bug do driver do Adreno) e se o
   problema vai e volta.
2. **Faça A/B das otimizações do próprio port.** Desligue todas (launcher ou `cvars.txt`) e confira no
   log que estão mesmo desligadas. No BL a luta ficava preta com tudo desligado, então as otimizações
   não eram a causa. Cuidado: numa rodada posterior, com elas ligadas, também ficou preto e por um
   tempo elas pareceram culpadas; era o mesmo bug, que dependia do que o jogo fazia naquela sessão. Um
   resultado de A/B só é conclusivo quando o bug se reproduz sempre.
3. **Leia de volta o que a GPU desenhou de fato.** No Vulkan os resolves ficam na memória da GPU e
   nunca chegam à memória do guest, então uma captura simples mostra as texturas de 1280x720 zeradas
   mesmo quando a GPU as desenha. Capture com leitura de volta dos resolves (registro 8, Dragon Burst
   0058) e tire um PNG por resolve:

   ```bash
   python3 tools/dfc_textures.py captura.dfc --out pasta --resolves
   ```

   Cada PNG vem com a porcentagem de pixels não pretos. O primeiro resolve que sai preto é o passe onde
   a imagem se perde. No BL a cena estava certa até o alvo 0DE59000, e a composição do brilho depois
   dele saía preta.
4. **Descarte a apresentação.** Registre no log o fetch constant do frontbuffer a cada swap (0060). No
   BL ele era idêntico nos menus e nas lutas, então o presenter não era o problema.
5. **Descarte texturas velhas.** Grave as cargas e invalidações de texturas (registro 9, 0061) e
   confira que a textura lida pelo passe que falha é invalidada pelo resolve e recarregada antes do uso:

   ```bash
   python3 tools/dfc_textures.py captura.dfc --out pasta --eventos --addr 0DE59000
   ```

6. **Descarte draws saltados.** Grave onde cada draw termina em `IssueDraw` (registro 10, 0062):
   desenhado, saltado por um override, HUD escondido, pipeline provisório da compilação assíncrona, sem
   vértices. Teste também `async_shader_compilation = false`. No BL os 254 draws do frame eram todos
   desenhados.
7. **Compare um frame bom com um frame ruim.** Encontre um momento em que o mesmo passe funciona (no BL,
   a cutscene de abertura da luta) e compare todos os registradores, constantes e fetch constants do
   draw que falha. No BL a única diferença era a word 4 do fetch constant 0 (LOD bias −1 na luta, 0 na
   cutscene), presente em todos os draws que falhavam.
8. **Confirme a correlação com uma chave de diagnóstico.** Uma cvar que remove a entrada suspeita
   (`dbz3_ignore_fetch_lod_bias`, 0063) deve fazer a imagem aparecer.
9. **Compare o tradutor com o tradutor de referência.** Leia o caminho do tradutor SPIR-V para essa
   entrada e compare com o tradutor DXBC (usado pelo D3D12 no PC). No BL o tradutor SPIR-V lia o
   `exp_adjust` dos bits 13:18 da word 4 do fetch, que pertencem ao LOD bias; o tradutor DXBC lê a
   word 3. Com LOD bias −1 o expoente virava −16 e cada amostra era multiplicada por 2^−16, ou seja,
   preto. O patch 0064 corrigiu e a chave de diagnóstico voltou a ficar desligada.

Mais duas lições deste caso:

- Confira que backend o autor do projeto original usou de verdade. A "versão Linux" do BL é o build de
  Windows (D3D12) com vkd3d-proton/Wine, então o backend Vulkan do SDK nunca tinha sido usado pelo
  autor, e todas as mudanças do fork em código compartilhado só tinham sido validadas com D3D12.
- Um bug pode ficar escondido num jogo e aparecer no seguinte. O Budokai 3 nunca usa LOD bias, por isso
  o bug do `exp_adjust` nunca apareceu no DBZ3; o Burst Limit o liga em parte da luta, daí o "fica preto
  e depois aparece".

---

## 9. Fase 4: medir

As ferramentas abaixo existem no Dragon Fury e no Dragon Burst e precisam estar em todo port novo. Os
formatos e como ler cada uma estão em [DIAGNOSTICO.md](DIAGNOSTICO.md).

1. **Estatísticas por janela de 5 s** (`dbz3: perf ...`): fps, GPU ms por frame e por categoria
   (desenho, transfer, resolve, texturas, swap), resolves por frame e por tamanho, passes por frame e o
   pior frame da janela.
2. **Fins de passe por causa** (`dbz3: fins de passe N/f | ...`): upload, barreira de imagem por
   destino, mudança de render target. Foi o diagnóstico que fez a diferença no DBZ3.
3. **Captura de frames** (dois frames, `logs/capture/*.dfc`): registradores, draws, resolves, shaders
   (ucode), memória lida pelos draws e, no Dragon Burst, também a leitura de volta dos resolves, os
   eventos de textura e o resultado de cada draw. O `optxbox timeline` imprime o mapa de passes.
4. **Tempo de GPU por draw** durante uma captura (DBZ3 0034): cada draw no seu próprio passe, com
   timestamps; resumo por pixel shader no log e detalhe em `<captura>.dfc.timing.txt`. Os valores são
   inflacionados (cada draw paga um passe), mas comparáveis entre si.
5. **Desmontador de ucode e tradutor no PC:** compile `shader.cpp`, `translator*.cpp`,
   `spirv_translator*.cpp`, `spirv_builder.cpp` e o `SPIRV/` do glslang num executável que lê os
   shaders extraídos de uma captura e escreve o SPIR-V que o aparelho recebe. Valide com `spirv-val` e
   simule o driver com `spirv-opt --set-spec-const-default-value ... --freeze-spec-const -O`. Conte
   instruções, amostragens e ramos antes e depois de cada mudança, sem esperar um build no aparelho.
6. **Autoteste do render no jogo** (Dragon Burst): congela uma luta e desliga cada otimização, uma de
   cada vez, comparando capturas de tela e cruzando com as linhas perf. Ver
   [DIAGNOSTICO.md](DIAGNOSTICO.md#6-autoteste-do-render-no-jogo).

O que procurar numa captura:

- quantos draws e shaders por frame, e quais são de tela cheia;
- a cadeia de resolves (que render target vai para que textura, de que tamanho, quantas vezes, quem lê);
- que shaders dominam o tempo e por quê (leituras de textura, ALU, controle de fluxo).

Meça sempre com a mesma cena no mesmo aparelho, com o log detalhado desligado.

---

## 10. Fase 5: otimizar o caminho emulado

Ordem por ganho medido no DBZ3 (patches do Dragon Fury; números dos patches do RB2 entre parênteses).
Todos valeram também no Burst Limit.

1. **Render targets diretos** (0028/0029, `dbz3_rt_direct`): cada configuração de render target fica
   com a sua imagem; não há transferências entre configurações (o jogo restaura cor e profundidade ele
   mesmo). O maior ganho isolado do port.
2. **Resolve direto na imagem da textura** (0020/0021/0038, `dbz3_direct_resolve_texture`,
   `dbz3_direct_resolve_skip_memory`; RB2 0021/0022): um compute com imageStore escreve a textura; a
   memória do guest é pulada quando ninguém a lê pela CPU.
3. **Shaders especializados** (0035, `dbz3_spec_texture_signs`, `dbz3_tex_implicit_lod`; RB2 0018):
   sinais das texturas como specialization constants e LOD implícito. Desenho de 14 para 9 ms no 865.
4. **`Clear()` do D3D desenhado direto a 1x** (0041/0042, `dbz3_clear_to_1x`): padrão A. Transfer de
   8,7 para 0,8 ms no Mali.
5. **Uploads antes do passe** (`dbz3_hoist_uploads`; RB2 0003) **junto com a transição antecipada das
   texturas resolvidas** (0043/0044, `dbz3_resolve_early_transition`): no Mali, os fins de passe caíram
   de 73 para ~33 por frame e o desenho de 52 para 29 ms. Sozinho, cada um não mostrava ganho: partiam
   os mesmos passes.
6. **Restauros inúteis com render targets diretos** (0045/0046, `dbz3_skip_depth_restore`,
   `dbz3_rt_elide_restores`): padrões B e C.
7. Pipelines e shaders guardados e lidos de volta (correção do `a+`), compilação assíncrona.
8. Resolução interna abaixo de 100% em GPUs fracas, FSR1 ou bilinear no presenter.
9. **Frameskip** (`dbz3_frameskip = 1`): o jogo roda a 60 e desenha 1 frame a cada 2. Só fica liso se a
   GPU desenhar um frame em menos de 33 ms.

Os padrões do XDK por trás dos itens 4 e 6 (A–D) estão em [PADROES.md](PADROES.md). Eles são
detectados pelo `optxbox analyze`. O padrão A foi confirmado num segundo jogo com outros shaders
embutidos: o Burst Limit usa outra versão do XDK, com a mesma estrutura de `Clear()` (Dragon Burst
0059).

Valide visualmente cada chave. No DBZ3, `dbz3_skip_msaa_prepass` (0040) deu tela preta, e um restauro
detectado só pelo hash do shader apagava os especiais (corrigido olhando os vértices, 0046). No Burst
Limit, no Mali, o autoteste mostrou que uma parte dos render targets diretos fazia um lutador sumir
(ver [RENDER_NATIVO.md](RENDER_NATIVO.md#9-lições-aprendidas)).

Limite medido deste caminho no DBZ3: Snapdragon 865 com o driver do sistema ~14,5 ms por frame
(60 fps); Mali-G57 ~42–44 ms.

---

## 11. Fase 6: renderizador nativo

O renderizador nativo é feito em duas etapas.

### 11.1 Etapa 1: trocar passes um de cada vez

Troque partes inteiras do frame do jogo (uma cópia final, um quad de tela cheia, uma cadeia de
resolves) por código escrito para a GPU do aparelho, uma chave por passo, enquanto o resto do frame
continua no caminho emulado. Foi o que o Dragon Burst fez nos passos 1–4. O método, em ordem, está em
[RENDER_NATIVO.md](RENDER_NATIVO.md).

### 11.2 Etapa 2: renderizador no nível D3D (o método reutilizável)

É o alvo definitivo, planejado para o Budokai 3 e descrito aqui para o próximo jogo já começar dele.
Ainda não foi concluído em nenhum dos dois ports.

1. **Encontre as funções D3D no executável.** Todo jogo de Xbox 360 liga estaticamente a biblioteca D3D
   do XDK. As funções a encontrar são as ~42 que o Unleashed substitui (seção 2.1); o Skate 3 encontrou
   as mesmas em outra versão do XDK. Formas de encontrá-las:
   - comparar com um jogo já mapeado: as funções D3D têm a mesma estrutura entre jogos da mesma versão
     do XDK (escritas de pacotes PM4 com os mesmos opcodes, offsets da struct do device);
   - mapa estático do código gerado: `optxbox d3dmap --generated <generated/>` (cópia do
     `tools/d3d_map.py` do DBZ3) segue constantes em registradores até os stores e registra os
     cabeçalhos PM4 type-3 (DRAW_INDX, SET_CONSTANT, EVENT_WRITE, ...), escritas type-0 de
     registradores, imports do kernel (VdSwap, VdInitializeRingBuffer, ...) e o grafo de chamadas, e
     sugere o intervalo da biblioteca e os nomes;
   - trace no aparelho: o `tools/d3d_trace_gen.py` do DBZ3 gera um hook por candidata (chamadas por
     frame e argumentos); com ~400 draws por frame, a função chamada ~400 vezes por frame que escreve
     DRAW_INDX é a `DrawIndexedVertices`;
   - strings e asserts da biblioteca D3D de debug, quando o jogo os tem.

   O resultado é uma tabela `endereço → função D3D` por jogo. É a única parte específica do executável.
2. **Estrutura (como no Unleashed).** Cada função D3D substituída lê os argumentos do guest e põe um
   comando numa fila; uma thread de render consome a fila e fala com o Vulkan; o caminho emulado fica
   desligado para essas chamadas (o jogo deixa de gerar PM4 para elas).
3. **Recursos.**
   - Texturas: criadas no host em `CreateTexture`; dados copiados no `Unlock` (untile e troca de endian
     na CPU, uma vez, em cache). BC nativo quando a GPU tem; senão, descomprimir na CPU (RGBA8, ou
     RGB565 para DXT1 opaco) ou transcodificar para ETC2/ASTC. Descartar mips de topo em aparelhos com
     pouca RAM.
   - Vertex e index buffers: criados no host; no `Unlock`, copiar e trocar o endian (ou decodificar os
     formatos da Xenos para formatos do host). Vertex fetch nativo, não leituras de storage buffer.
   - Render targets e resolves: superfícies do host no tamanho real. `StretchRect`/resolve significa
     que a textura de destino passa a ser a imagem do render target (sem cópia); copiar só se o jogo
     voltar a desenhar no render target enquanto a textura ainda é lida, ou com MSAA.
   - Constantes: os bancos de constantes do device (VS 256 float4, PS 224 float4) num uniform buffer
     por draw; os intervalos sujos que a biblioteca D3D já mantém dizem o que mudou.
4. **Shaders**, por ordem de preferência:
   1. tradução offline (XenosRecomp no Unleashed): extrair todos os shaders (dos arquivos do jogo ou
      das capturas), converter para HLSL/GLSL no PC, compilar para SPIR-V e embutir. O leitor do
      container de shaders precisa ser adaptado ao jogo. Os jogos usam poucos shaders (DBZ3: ~33), então
      dá para revisar os mais pesados à mão;
   2. tradução em tempo de execução com o tradutor do Xenia, mas especializada: formatos das texturas,
      render target e regras de 0 × ∞ conhecidos por pipeline (specialization constants ou variantes),
      LOD implícito, vertex fetch nativo.

   Os shaders mais caros (pós-processamento de tela cheia) podem ser trocados por versões escritas à
   mão, identificadas pelo hash do ucode.
5. **O que fica no caminho emulado:** só o que o nível D3D não cobre (escrita direta de PM4 pelo jogo,
   memexport, leituras do EDRAM sem resolve). Detecte na captura: PM4 que não veio de uma função D3D
   substituída é um desses casos.
6. **Base de driver:** Vulkan 1.1 sem extensões especiais (Mali, Adreno 6xx com o driver da Qualcomm;
   Turnip opcional). Dynamic rendering e synchronization2 onde houver (o Mali-G57 tem Vulkan 1.3);
   render passes clássicos no driver da Qualcomm do Snapdragon 865 (Vulkan 1.1).

---

## 12. Classes de aparelho

### 12.1 Adreno 6xx com o driver da Qualcomm do sistema (por exemplo Snapdragon 865 / Adreno 650)

- Vulkan 1.1, sem `scalarBlockLayout` (std140 estrito), no máximo 4 descriptor sets, compila mal
  shaders grandes, **sem dynamic rendering**.
- O Turnip não funcionou no 650 para o DBZ3 (texturas erradas). Desde 2026-10-20 isso é um bug a
  corrigir: no Adreno as otimizações são feitas para o Turnip, com este driver mantido como opção ([TURNIP.md, seção 0](TURNIP.md#0-regra-otimizar-para-o-turnip-no-adreno)).
- O custo dominante foram os resolves e as quebras de passe que eles forçam (~8 ms de "resolve" em ~20
  resolves por frame). Com `dbz3_resolve_debug = 1` (resolves sem trabalho nenhum) a categoria resolve
  continuou em ~9 ms: o custo é a quebra de passe, não o compute.
- DBZ3: de ~37 fps para 60 fps.

### 12.2 Adreno 7xx/8xx

- Um Turnip recente costuma resolver (RB2-Android: ~12 ms de GPU no 8 Gen 2 só com o caminho emulado;
  Unleashed: `TU_DEBUG=sysmem,nobin` no 8 Elite). Meça com os dois drivers.
- Drivers usados pelos ports de referência: K11MCH1 v26.0.0-rc08 nos 6xx/7xx (RB2), StevenMXZ Gen8 nos
  8xx. O driver da Qualcomm do sistema como reserva. Tabela por Snapdragon e ajustes automáticos:
  [TURNIP.md](TURNIP.md#7-o-que-o-dragon-burst-faz-2026-10-16).

### 12.3 Mali Valhall (por exemplo Mali-G57)

- Driver do sistema (r40p0 no RG Cube), Vulkan 1.3: dynamic rendering, synchronization2, extended
  dynamic state 1/2, scalarBlockLayout, descriptor indexing, timeline semaphores, float16.
- **Não tem:** `vertexPipelineStoresAndAtomics` (exigido pelo Xenia), `textureCompressionBC` (as
  texturas DXT têm de ser descomprimidas na CPU ou transcodificadas), `dualSrcBlend`, `logicOp`,
  `fillModeNonSolid`, `depthBounds`, `shaderClipDistance`.
- Tem D24S8, MSAA 4x, `VK_EXT_multisampled_render_to_single_sampled`, `index_type_uint8`,
  `primitive_topology_list_restart`, anisotrópico 16x. Limites: uniform buffer de 64 KB, storage buffer
  de 256 MB, 7 descriptor sets, push constants de 256 B.
- Os shaders traduzidos pesam muito mais, e **cada fim de passe com a tela tocada custa ~0,5 ms**
  (carga e gravação da cor e da profundidade de 1280x720). É onde cortar passes rende mais.
- As texturas não pesaram no DBZ3 (as DXT pequenas são descomprimidas uma vez para RGBA8); ASTC ou um
  transcodificador de BC não mudaria o tempo de GPU lá.
- DBZ3: de 13 para 22–24 fps.

### 12.4 Mali Bifrost

Não atende aos requisitos.

### 12.5 Opções padrão por classe

Sem MSAA, anisotrópico 4x, resolução por classe de aparelho, FSR1 ou bilinear no presenter. Mali e
Adreno 6xx: resolução interna de 50–60%, sem sombras/AO/HDR extras, distância de desenho reduzida
(Skate 3: 512x288 basta para o G57).

---

## 13. Regra fixa de todos os ports

Todo port com renderizador nativo tem de trazer, no launcher:

1. **Opções gráficas por peso na GPU**, no estilo do Skate3-Mobile. Cada opção corresponde a um passe
   ou efeito medido na captura (tempo por draw do OptXbox), e a interface mostra o custo aproximado
   (leve / médio / pesado) em vez de nomes técnicos. Presets por classe de aparelho (Mali e Adreno 6xx
   = "Desempenho", Adreno 7xx+ = "Qualidade") que só ligam ou desligam essas opções. Exemplos:
   resolução interna, sombras, pós-processamento (brilho, DOF, motion blur, filtro), auras e
   partículas, distância de desenho, filtro anisotrópico.
2. **Modo 120 FPS** (ou o máximo da tela), mesmo que o jogo original não tenha: desbloquear o limite de
   frames do jogo (vblank / intervalo do swap) e corrigir tudo o que depende de um tempo fixo por frame
   (física, animações, temporizadores, lógica por tick). Sem a correção do tempo o jogo roda acelerado,
   então o modo só entra quando a lógica estiver validada.
   Publique como duas opções, que só aparecem em telas de 110 Hz ou mais
   ([TAXA_DE_QUADROS.md](TAXA_DE_QUADROS.md), patch 0092 do Dragon Burst): **120 (nativo)**, o próprio
   jogo a 120 (experimental até o tempo ser validado com cronômetro), e **120 (interpolado)**, o jogo a
   60 com um quadro gerado entre cada dois pelo presenter Vulkan (não depende do jogo: busca de
   movimento na saída do guest, HUD mantido pelos pixels que não mudam, cortes de cena e oclusões caem
   no recurso; cerca de 1-3 ms de GPU e um quadro da tela de latência). A activity do Android tem de
   pedir o modo da tela que corresponde à taxa de saída (pelo id do modo mais `Surface.setFrameRate`),
   nunca 60 Hz fixos, e informar a taxa real ao runtime; a linha perf mostra `game_fps` e
   `presented_fps` lado a lado.
3. **Widescreen / ultrawide** quando for viável. Exige mexer na câmera e no HUD do motor do jogo, por
   isso é por jogo e só quando o custo compensar. Para escalar isso a muitos jogos seria preciso uma
   ferramenta que encontre a matriz de projeção e os layouts de HUD automaticamente (ainda não
   escrita).
4. **Resolução abaixo da nativa** para GPUs fracas (classe Mali-G57): `draw_resolution_percent`
   (patch 0089 do Dragon Burst, Vulkan, mesmo desenho do D3D12 do fork do BL). Os render targets
   ficam com o tamanho de 1x e o jogo é desenhado no canto superior esquerdo, na `percent`: viewport
   e scissor escalados (o scissor para fora), o retângulo do resolve escalado no `GetResolveInfo`
   (destino no mesmo canto), texturas feitas de dados resolvidos criadas e carregadas desse canto no
   tamanho menor, o frontbuffer nesse tamanho (o presenter estica-o, o FSR 1 funciona), o
   `ps_param_gen` devolvido em pixels do guest, amostras de oclusão normalizadas. Mostrar como
   resoluções, não percentagens: 480p = 67%, 540p = 75%, 720p (nativa) e depois as escalas inteiras
   2x (1440p) e 3x (2160p). Não há 1080p (1,5x): acima de 100% os render targets de 1x transbordam e
   o Xenia só escala por inteiros, então a interface diz isso em vez de fingir.
   Passos do render nativo abaixo de 1x (Dragon Burst 0091, [RENDER_NATIVO.md 7.12](RENDER_NATIVO.md#712-os-passos-nativos-abaixo-de-1x-0091)):
   todo tamanho vem das texturas e dos resolves reais (a chave da textura guarda o tamanho do guest;
   o tamanho no host é `DownscaleCeil(tamanho, percent)`), nunca de constantes 1280x720. Os passos que
   copiam o render target texel a texel (atalho resolve → textura, desenho direto na textura) são
   exatos em qualquer percentagem. Os que refazem a amostragem do jogo (imagem final, profundidade
   linear, contorno, brilho) só são exatos onde os tamanhos do host são exatos (75% de 1280x720 e de
   640x360; 67% não), e os deslocamentos em texels do guest passam a percent/100 texels do host (pesos
   bilineares em vez de texels inteiros). Faça um portão por passo com isso, deixe o resto desligado e
   registre uma vez no log do arranque quais ficam ligados e desligados (`dbz3: render nativo: a 75%
   ficam ligados ...; desligados ...`). Em 2x/3x os passos que escrevem texturas resolvidas ficam
   desligados por enquanto; os que não dependem do tamanho (pular resolves repetidos/sem leitor, draws
   nulos, passe sem carregar a cor, efeitos desligáveis) continuam ligados em todo lugar. Prefira
   percentagens que dão tamanhos exatos (540p = 75%; 60% = 768x432) a 480p = 67%.
5. **Presets com os processadores recomendados**: 4-5 presets que só mudam as opções acima
   (resolução, efeitos do jogo, 30/60 FPS, filtro de apresentação/FSR, anisotrópico) e deixam o
   render nativo ligado; cada cartão de preset lista os processadores para que serve, e o launcher
   escolhe o recomendado pelo SoC (Snapdragon: tabela `SOC_MODEL` -> Adreno; MediaTek/Unisoc/Exynos/
   Tensor: `SOC_MODEL`). Uma opção mudada à mão mostra "Personalizado". Os níveis saem das medições:
   o Dragon Burst usa o RP5 (SD865) ~60 FPS a 720p com todos os efeitos (13,5-20 ms de GPU) e o RG
   Cube (Mali-G57 MC4) 22-24 FPS a 720p com efeitos para pôr Mínimo (480p, sem efeitos, 30 FPS),
   Leve (540p, sem efeitos, 30 FPS, FSR 1), Equilibrado (720p, DOF + brilho, 60), Alto (720p, todos
   os efeitos, 60) e Ultra (1440p).

6. **Diagnósticos embutidos, com o autoteste do render como teste principal.** Todo app cujo
   código mexemos leva os diagnósticos de [DIAGNOSTICO.md](DIAGNOSTICO.md#1-diagnósticos-obrigatórios):
   as linhas de log, a captura de dois frames, o autoteste e o zip de **Exportar logs**. O autoteste é
   o teste padrão depois de cada build: uma execução congela a luta, troca cada chave sozinha
   (referência / sem / com), mede a mudança de imagem e o FPS de cada uma e exporta um zip com o log,
   as capturas de tela e o `autoteste.txt`. Substitui a rotina antiga de jogar normalmente e depois
   recolher os logs à parte. O log normal e a captura continuam, porque são eles que encontram o
   problema (desempenho na sessão inteira, mapa do frame, custo por draw); o autoteste é o que prova
   que uma mudança é segura. As opções só para desenvolvedor (chaves de cada passo nativo, captura,
   bisects) podem ficar escondidas da interface normal atrás de um modo desenvolvedor, mas o código e
   as cvars ficam.

7. **Otimizar para o Turnip no Adreno.** As medições e otimizações no Adreno são feitas no Turnip; o
   driver da Qualcomm continua como opção. O jogo nunca troca de driver sozinho: depois de 3
   arranques seguidos sem frames no Turnip, o launcher sugere o driver do sistema (um toque) e pede o
   log. O log do app diz o driver de cada sessão
   ([TURNIP.md, seção 0](TURNIP.md#0-regra-otimizar-para-o-turnip-no-adreno)).

Cada opção nova entra com uma chave no launcher (para A/B com o OptXbox) e com o valor padrão escolhido
pelas medições nos aparelhos mais fracos do alvo (RP5 e RG Cube). O Dragon Burst já tem estes cinco
presets por SoC, resoluções de 480p a 4K e a escolha de 30/60/120 FPS na aba Desempenho.

---

## 14. Checklist de um port novo

1. Recompile o jogo (codegen do ReXGlue) e confirme que ele roda no PC.
2. Configure o projeto (Fase 0): versões fixadas, patches, codegen, build.
3. Traga a casca Android (launcher, drivers, logs, captura, autoteste) e complete a Fase 1.
4. Primeiro teste no aparelho mais fraco do alvo: log de 5 minutos e duas capturas (menu e cena mais
   pesada).
5. Se a imagem estiver errada, Fase 3 até ficar certa em todos os aparelhos do alvo.
6. Mapa do frame (`optxbox timeline`), tempo por draw, shaders desmontados, mapa D3D
   (`optxbox d3dmap`).
7. Ligue os patches genéricos da Fase 5 (itens 1–6) e procure os padrões A–D com `optxbox analyze`.
8. Leia os fins de passe por causa, ataque o maior, repita.
9. Rode o autoteste do render em cada aparelho; nenhuma otimização pode mudar a imagem.
10. Se ainda não bastar: troca nativa de passes ([RENDER_NATIVO.md](RENDER_NATIVO.md)), depois um
    renderizador no nível D3D, com o caminho emulado como reserva.
11. Afine por classe de aparelho (seção 12); meça sempre com a mesma cena no mesmo aparelho.
12. Opções gráficas por peso na GPU, modo 120 FPS e (se viável) widescreen: seção 13, obrigatório.

---

## 15. Referências

- Unleashed Recompiled Android: https://github.com/SansNope/UnleashedRecomp-Android
  (`UnleashedRecomp/gpu/video.cpp`, `tools/XenosRecomp`, `docs/GRAPHICS_DRIVERS.md`, `CHANGELOG.md`).
- Skate3-Mobile: https://github.com/Buku313/Skate3-Mobile
  (`src/skate3_native_*.cpp`, `src/native/shaders/`, `src/skate3_android_defaults.cpp`).
- RB2-Android: https://github.com/moddedrounds/RB2-Android
  (`patches/rexglue-sdk-android/`, `PROGRESS.md`, `ANDROID.md`).
- DBZ Burst Limit Recompiled: https://github.com/iExplosiveRage/DBZ-Burst-Limit-Recompiled
- Dragon Burst: https://github.com/dfdx047/Dragon-Burst (`docs/ESTADO.md`: histórico completo com
  números; `patches/0000–0072`; `tools/dfc_textures.py`).
- Dragon Fury (DBZ3-Android): `docs/ESTADO.md` (histórico com números), `docs/PLANO_RENDER_NATIVO.md`,
  `docs/D3D_MAP.md`, `patches/0001–0048`, `tools/dfc_parse.py`, `tools/d3d_map.py`.
