# Recompilação de jogos de PC (Windows x86) para Android

Resumo. O detalhe (método, ferramentas, GPU, Win32, DRM, gargalos, referências, estado de cada port) está na base de
conhecimento **`~/AndroidStudioProjects/PCPorts`** (repositório git local, pt-BR): comece pelo `README.md` de lá.

- **Recompilador**: pcrecomp (https://github.com/sp00nznet/pcrecomp, MIT) fixado em `35548b8` com os 14 patches de
  `codepdbh/nfsu2-recompiled` — o mesmo conjunto que liftou NFSU2 (27.742 funções, 0 falhas).
- **Runtime Win32**: próprio, memória guest de 4 GB, IAT sintética, threads serializadas; mesmo código em Linux (M0) e Android (M1).
- **GPU**: D3D9 → ponte COM 32→64 → dxvk-native (1.9.2b com a receita Android do codepdbh; 2.7.1 compila em Linux) → Vulkan.
  gl4es **não** serve para D3D9 SM3 (sem MRT nem leitura de depth); plano B é D3D9→GLES 3 próprio com MojoShader.
- **Distribuição**: código do jogo só em `libgame` encriptado com chave do executável do jogador; DRM só identificado.
- **Primeiro port**: Metal Gear Rising: Revengeance PC → `PCPorts/ports/mgr-pc/`.
