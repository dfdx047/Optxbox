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

## Marcos do MGR PC (go/no-go)

| Marco | Data | Resultado | Prova |
|---|---|---|---|
| M0 — Linux até ao título (DXVK) | 2026-11-19 15:41 | **GO**: logo + "PRESS ANY KEY", 120 s sem crash, ~24 fps a -O0 (PC, headless) | `PCPorts/ports/mgr-pc/DIARIO.md`; capturas em `ProjectSwordMan/build/lab/pc/report/` |
| M1 — Android Odin 2 Mini até ao título | 2026-11-19 16:05 | **GO** com Turnip v27 (perfil sd480p, título 17–20 fps a -O1); driver Qualcomm corrompe a imagem | `PCPorts/ports/mgr-pc/DIARIO.md`, `PROBLEMAS.md` #12 |
| M2 — jogável | 2026-11-19 17:14 | **GO**: menus, save (persiste), combate, game over → restart, cutscene USM com legendas, bancos do Wwise carregam; por comando e por toque | `PCPorts/ports/mgr-pc/DIARIO.md` |
| M3 — desempenho no perfil 480+ | 2026-11-19 18:30 | **parcial**: combate do prólogo nas opções padrão 10,5 → 15,4 fps (wake-ups do lock e das esperas); comparação com o 360 no mesmo aparelho bloqueada (sem espaço interno) | `PCPorts/gargalos/README.md` |

O que bloqueou e como saiu: ver `PCPorts/ports/mgr-pc/PROBLEMAS.md` (#5–#9). Pendente do dono: verificação do Steam
(o jogo fecha sem `SteamAPI_Init`), ver `PCPorts/drm-legal/README.md`.
