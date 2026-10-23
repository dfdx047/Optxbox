# Renderizador ao nível do Direct3D (o caminho Renut)

[English](../en/D3D_RENDERER.md) · **Português (Brasil)**

O segundo caminho para um renderizador nativo, decidido em 23/10/2026 para o Project SwordMan (Metal Gear Rising).
Em vez de emular a GPU do Xbox 360 (Xenia: anel PM4, EDRAM, resolves) e depois trocar os passes mais caros um a
um ([RENDER_NATIVO.md](RENDER_NATIVO.md)), as funções de Direct3D do próprio jogo são interceptadas e desenhadas
por um renderizador do host. Não há EDRAM, nem resolve, nem cópia de volta para a memória emulada.

Origem: [mgr-nx-deko](https://github.com/tuancapoo/mgr-nx-deko), de tuancapoo (MGR no Nintendo Switch), cujo
renderizador vem do reNut, de masterspike52, passando pelo banjo-nx e pelo sa2-nx. Os autores autorizaram o uso
com créditos e código aberto (23/10/2026). Todo port que o usa é GPL-3.0 e mantém os créditos.

## Sumário

1. [Quando escolher](#1-quando-escolher)
2. [Como funciona](#2-como-funciona)
3. [Passos](#3-passos)
4. [Particularidades do Android](#4-particularidades-do-android)
5. [O que deixa de funcionar](#5-o-que-deixa-de-funcionar)
6. [Situação nos ports](#6-situação-nos-ports)

---

## 1. Quando escolher

| | GPU emulada + passes nativos | Renderizador ao nível do Direct3D |
|---|---|---|
| Custo fixo por quadro | EDRAM, resolves, cópias (MGR no RP5: 4–8 ms de 15–27 ms) | nenhum |
| Exatidão | alta (o Xenos é emulado) | depende dos hooks e da tradução dos shaders |
| Trabalho por jogo | passes achados por captura, um de cada vez | as funções de Direct3D da versão do XDK do jogo (29 no MGR) e os shaders dele |
| Mali | funciona (lento) | precisa de descompressão das texturas BC e de não usar geometry shaders: um segundo port |

Escolha-o quando o jogo é limitado pela GPU e o caminho emulado tem um custo fixo que as otimizações não tiram.
Motivo medido no MGR: o Switch roda-o a 40–52 FPS a 360p com este renderizador, numa GPU cerca de três vezes mais
fraca que o Adreno 650, que ficou em 40–46 FPS no combate no caminho emulado mesmo a 540p.

## 2. Como funciona

- **Hooks:** as funções de Direct3D do XDK no `default.xex` (criação do device, anel, `KickOff`, `Swap`,
  `DrawVertices`/`DrawIndexedVertices`, `ClearF`, `Resolve`, registo de shaders e declarações,
  `D3DResource_Destroy`, scissor, fences) ganham definições em C++ que substituem os `sub_X` recompilados. O
  recompilador gera `sub_X` fracos, por isso o renderizador é uma biblioteca OBJECT (uma estática não seria ligada).
- **Guardas de código:** para cada endereço interceptado, 64 bytes da imagem original e o FNV-32 deles
  (`mgr_hook_map.h`, gerado por um script a partir da XEX). Uma XEX diferente é recusada no arranque em vez de
  crashar.
- **Shaders:** os contentores de shaders do jogo (MGR: 1.202 em `media/data000.cpk`) → XenosRecomp → HLSL → DXC →
  SPIR-V, feitos no PC numa cache. Shaders são dados do jogo: nunca no git, nunca num binário distribuído; a build
  de lançamento carrega um pacote feito a partir dos arquivos do próprio jogador.
- **Host:** plume (backends Vulkan, D3D12, Metal, deko3d), uma thread de render, apresentador próprio, ritmo de
  quadros no intervalo de apresentação do jogo.
- **Opções:** reais, porque o renderizador conhece os alvos: resolução do mapa de sombras, resolução do SSAO,
  anisotrópico, precisão do pós-processamento, resolução de render.

## 3. Passos

Marcos como planeados no SwordMan (`docs/RENUT_ANDROID.md` e `docs/renut-port-analysis.md` lá, com ficheiros e
linhas).

**M1. Compila, escolhido por cvar (2–4 dias)**
1. Fixar a origem (submódulo git) e manter o ficheiro de créditos.
2. Cache de shaders no PC: extrair os contentores, traduzi-los com um XenosRecomp do host e o DXC (há versões para
   Linux), gravar a cache como um ficheiro C++ passado ao build. Um carimbo evita refazê-la.
3. Um CMake enxuto: o renderizador como biblioteca OBJECT ligada à app; tirar as partes só da consola (deko3d,
   NVK, uam, SPIRV-Cross, blocos de LTO), a exigência de X11 e o ImGui próprio do renderizador se o SDK já tiver
   um; nunca compilar o XenosRecomp com a toolchain do alvo.
4. Guardar ou tirar os diagnósticos que usam cabeçalhos de outro fork do SDK.
5. Uma cvar do renderizador (padrão: a GPU emulada); no modo renderizador não forçar o plugin de GPU `xenos`.
6. Confirmar que cada endereço interceptado existe no código gerado (os que faltarem vão para o TOML de
   overrides; a ligação também os mostra como `__imp__sub_X` indefinidos).

**M2. Abre até ao título (cerca de uma semana)**
1. Janela: o identificador da janela da plataforma para o plume (Android: o `ANativeWindow` do SDL).
2. Driver: carregar o driver Vulkan alternativo (adrenotools) também no carregador do plume.
3. Chamar o hook de quadro do port (pausa, watchdog, contagem de quadros) a partir do `Swap` do renderizador.
4. Verificação de funções: os shaders traduzidos precisam de buffer device address, inteiros de 64 bits,
   descriptor indexing (8.192 texturas), BC1–BC5 e D32S8. Se faltar uma, volta à GPU emulada com uma linha no log.
5. Perda da superfície e rotação.

**M3. Gameplay (semanas)**
- Cobertura de shaders (captura em tempo real dos que faltam), caminhos sem geometry shaders (listas de
  retângulos e point sprites expandidos no vertex shader ou na CPU), Mali (descompressão BC), desempenho no
  Adreno, um pacote de shaders distribuível gerado a partir dos arquivos do jogador.

## 4. Particularidades do Android

- O plume já cria superfícies `VK_KHR_android_surface`; o código de janela do renderizador precisa de um ramo
  para Android.
- O Turnip nos Adreno 6xx mantém o ambiente do [TURNIP.md](TURNIP.md) (`push_consts_per_stage`).
- Geometry shaders: opcionais no renderizador, mas sem eles as listas de retângulos desenham metade e os point
  sprites um pixel; trocá-los como fez o caminho emulado (SwordMan 0154).
- Mali-G57: sem texturas BC. Valhall com drivers antigos: ver as regras de driver do ARMSX2 em
  [LICOES_EMULADORES.md §1.5](LICOES_EMULADORES.md).

## 5. O que deixa de funcionar

Tudo o que vive na GPU emulada: os efeitos do apresentador dela (FSR, CAS), a interpolação de quadros, a
repetição de imagem congelada, saltar draws por pixel shader, o autoteste que troca interruptores do emulador,
as capturas do fluxo PM4. Cada um tem de ser refeito no renderizador ou sair do launcher nesse modo.

## 6. Situação nos ports

| Port | Situação |
|---|---|
| Project SwordMan (MGR) | 23/10/2026: plano e análise feitos, branch `renut-android` com a origem como submódulo; M1 a seguir |
| Dragon Burst, Dragon Fury | não começado (precisa dos endereços de Direct3D da XEX deles e dos shaders) |
