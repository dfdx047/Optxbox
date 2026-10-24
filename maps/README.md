# Mapas de hooks do Direct3D (caminho Renut)

Gerados com `optxbox hookmap` a partir do mapa do MGR (mgr-nx-deko, XDK 21173): para cada função de Direct3D que
o Renut intercepta, as funções do jogo com as mesmas instruções de prova. Ver
[docs/en/D3D_RENDERER.md](../docs/en/D3D_RENDERER.md) / [docs/pt-BR/RENDERIZADOR_D3D.md](../docs/pt-BR/RENDERIZADOR_D3D.md).

| Jogo | XEX | XDK | Resultado (24/10/2026) |
|---|---|---|---|
| DBZ Budokai (HD Collection) | `yae1_xenon.xex` (SHA-1 0fd98cd1…) | 21119 | 27 de 29 (InsertCallback provável); DrawVertices não encontrado; EngineSwapProgress é do motor do MGR |
| DBZ Budokai 3 (HD Collection) | `yae3_xenon.xex` (SHA-1 781fbc6d…) | 21119 | igual ao Budokai 1 |
| DBZ Burst Limit | `default.xex` USA (SHA-1 aec598f8…) | 6683 | o mapa do MGR não serve (XDK muito mais antigo: offsets do device diferentes). Ponto de partida: `dbz-burst-limit/d3d_map.md` (`optxbox d3dmap`, pelos pacotes PM4 e imports): Swap `820B64C0`, KickOff `820AE690`, draws `820A8538`/`820A8A20`/`820A8E10`, CreateDevice `820AEAF0`; biblioteca D3D em `820ADFB0–820BF280` |

- Os `*_hook_map.h` têm as guardas de código (64 bytes + FNV-32) para o Renut recusar uma XEX diferente.
- Só 4 guardas coincidem em bytes com o MGR: as outras funções têm chamadas `bl` relativas no início, e o
  deslocamento muda com o endereço. A correspondência é pelas instruções, não pelos bytes.
- Como refazer:
  ```
  optxbox xex image yae3_xenon.xex yae3.img
  rexglue codegen yae3_manifest.toml           # gera generated/default com a desmontagem
  optxbox hookmap --generated generated/default --image yae3.img --header yae3_hook_map.h
  ```
