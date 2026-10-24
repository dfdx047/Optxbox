# Mapa D3D (gerado por optxbox d3dmap / tools/d3d_map.py)

Funcoes analisadas: 14137; sementes (PM4/Vd*/ancoras): 51.

Intervalo mais denso (biblioteca D3D provavel): **0x820ADFB0–0x820BF280** (38 sementes; usar --max-gap para o alargar).

Outros grupos de sementes (fora do intervalo), do maior para o menor:

- 0x820A8538–0x820A9C38: 6 sementes
- 0x824075F0–0x824079A8: 3 sementes
- 0x820A1CE8–0x820A1FD0: 2 sementes

Legenda: *pub* = chamada de fora do intervalo (API publica); PM4 = pacotes type-3 escritos; SETC = dword de SET_CONSTANT; REG = escritas type-0.

| funcao | tam | chamadores (fora/dentro) | pub | PM4 | SETC / REG | imports | chama | sugestao |
|---|---|---|---|---|---|---|---|---|
| sub_820A1CE8 | 460 | 1/0 |  | IM_LOAD_IMMEDIATEx2, INVALIDATE_STATE |  |  |  | carga de shader (Set*Shader pending); invalidate state |
| sub_820A1FD0 | 408 | 0/1 |  | DRAW_INDX_2 |  |  |  | DrawVerticesUP / quad (Clear, Resolve) |
| sub_820A8538 | 1184 | 1/0 |  | DRAW_INDXx2, EVENT_WRITE_EXT, EVENT_WRITE |  |  | sub_820AF960, sub_820B06F8, sub_820AF228, sub_820AF5C0, sub_820AF800… | Draw(Indexed)Vertices; fence / evento |
| sub_820A8A20 | 1004 | 4/0 |  | DRAW_INDXx2, EVENT_WRITE_EXT, EVENT_WRITE |  |  | sub_820AF960, sub_820B06F8, sub_820AF228, sub_820AF5C0, sub_820AF800… | Draw(Indexed)Vertices; fence / evento |
| sub_820A8E10 | 1112 | 5/0 |  | DRAW_INDXx2, EVENT_WRITE, EVENT_WRITE_EXT |  |  | sub_820AF960, sub_820B06F8, sub_820AF228, sub_820AF5C0, sub_820AF800… | Draw(Indexed)Vertices; fence / evento |
| sub_820A9468 | 652 | 1/0 |  | WAIT_REG_MEM |  |  | sub_820AE790, sub_820AE690 | espera da GPU (BlockOnFence?) |
| sub_820A9930 | 324 | 1/0 |  | WAIT_REG_MEM |  |  | sub_820AE690 | espera da GPU (BlockOnFence?) |
| sub_820A9C38 | 736 | 3/2 |  | SET_CONSTANTx2 | REGISTERS:0x2080, REGISTERS:0x2081 |  | sub_820AE690 |  |
| sub_820ADFB0 | 424 | 0/3 |  | INDIRECT_BUFFER |  |  |  | command buffer / kickoff |
| sub_820AE158 | 496 | 0/2 |  | WAIT_REG_MEMx2 |  |  |  | espera da GPU (BlockOnFence?) |
| sub_820AE348 | 232 | 0/1 |  | EVENT_WRITE_SHDx2, INVALIDATE_STATE |  |  |  | fence / evento; invalidate state |
| sub_820AE430 | 388 | 0/1 |  |  |  |  | sub_820AE348, sub_820AE5B8 |  |
| sub_820AE5B8 | 212 | 0/3 |  |  |  | KfAcquireSpinLock, KfReleaseSpinLock | sub_820ADFB0 |  |
| sub_820AE690 | 252 | 11/30 | pub |  |  |  | sub_820AE158, sub_820AE5B8, sub_820AE430, sub_820AE790 |  |
| sub_820AE790 | 212 | 5/7 | pub |  |  |  | sub_820AE690, sub_820B10E8, sub_820B1028 |  |
| sub_820AE868 | 340 | 1/3 | pub |  |  |  |  |  |
| sub_820AE9C0 | 184 | 0/0 |  |  |  | KeAcquireSpinLockAtRaisedIrql, KeReleaseSpinLockFromRaisedIrql | sub_820B3770, sub_820B5CF8 |  |
| sub_820AEA78 | 120 | 0/6 |  |  |  |  | sub_820AE690, sub_820AE790 |  |
| sub_820AEAF0 | 1148 | 0/2 |  | ME_INIT |  | VdSetSystemCommandBufferGpuIdentifierAddressx2, MmGetPhysicalAddress, VdInitializeRingBuffer, VdEnableRingBufferRPtrWriteBack | sub_820AEA78, sub_820B1340, sub_820AE690 | CreateDevice; CreateDevice / init |
| sub_820AEF70 | 184 | 0/4 |  |  |  |  | sub_820AE690 |  |
| sub_820AF028 | 512 | 0/1 |  | EVENT_WRITE |  |  | sub_820AE690 | fence / evento |
| sub_820AF228 | 916 | 3/4 | pub | SET_CONSTANTx5 | REGISTERS:0x2203x3, ALUx2, REGISTERS:0x2000, REGISTERS:0x2104 |  | sub_820AE690 | constantes ALU (SetVertex/PixelShaderConstantF pending) |
| sub_820AF5C0 | 192 | 3/3 | pub |  |  |  | sub_820AEF70 |  |
| sub_820AF680 | 380 | 3/0 | pub | WAIT_REG_MEM |  |  | sub_820AE690, sub_820AEF70 | API PUBLICA (so chamada pelo jogo); espera da GPU (BlockOnFence?) |
| sub_820AF800 | 352 | 3/0 | pub |  |  |  | sub_820AEF70, sub_820AE690 | API PUBLICA (so chamada pelo jogo) |
| sub_820AF960 | 348 | 3/0 | pub |  |  |  | sub_820AEF70 | API PUBLICA (so chamada pelo jogo) |
| sub_820AFAC0 | 1552 | 0/3 |  |  |  |  |  |  |
| sub_820B00D0 | 204 | 0/1 |  |  |  |  |  |  |
| sub_820B01A0 | 184 | 0/1 |  |  |  |  |  |  |
| sub_820B0258 | 320 | 0/1 |  |  |  |  | sub_820B00D0, sub_820B01A0 |  |
| sub_820B0398 | 364 | 0/1 |  | INVALIDATE_STATE |  |  | sub_820B1340, sub_820B0258, sub_820AFAC0 | invalidate state |
| sub_820B0508 | 176 | 0/1 |  | LOAD_ALU_CONSTANT |  |  | sub_820AE690 | constantes ALU (SetVertex/PixelShaderConstantF pending) |
| sub_820B05B8 | 320 | 0/1 |  |  |  |  | sub_820AFAC0 |  |
| sub_820B06F8 | 2068 | 3/0 | pub | IM_LOADx5, SET_CONSTANTx3 | REGISTERS:0x2208, ALU, REGISTERS:0x2001, FETCH |  | sub_820AF028, sub_820B0508, sub_820AE690, sub_820B05B8, sub_820B0398 | API PUBLICA (so chamada pelo jogo); carga de shader (Set*Shader pending); constantes ALU (SetVertex/PixelShaderConstantF pending); fetch constants (SetTexture/SetStreamSource pending) |
| sub_820B0F10 | 276 | 5/0 | pub |  |  |  | sub_820AFAC0 | API PUBLICA (so chamada pelo jogo) |
| sub_820B1028 | 192 | 2/4 | pub |  |  |  |  |  |
| sub_820B10E8 | 212 | 2/4 | pub |  |  |  | sub_820B3EC0 |  |
| sub_820B11C0 | 384 | 0/1 |  |  |  |  |  |  |
| sub_820B1340 | 160 | 6/5 | pub |  |  |  |  |  |
| sub_820B13E0 | 176 | 0/1 |  |  |  |  |  |  |
| sub_820B1490 | 696 | 0/2 |  |  |  | VdGetCurrentDisplayGamma | sub_820B13E0 | SetGammaRamp |
| sub_820B1748 | 152 | 1/3 | pub |  |  |  | sub_820B1490 |  |
| sub_820B17E0 | 320 | 1/3 | pub |  |  |  | sub_820B1490 |  |
| sub_820B1920 | 224 | 0/1 |  | COND_WRITE |  |  |  |  |
| sub_820B1A00 | 240 | 0/1 |  | COND_WRITE |  |  |  |  |
| sub_820B1AF0 | 112 | 0/1 |  |  |  |  | sub_820AE690 |  |
| sub_820B1B60 | 1544 | 0/1 |  |  |  |  | sub_820AE690 |  |
| sub_820B2168 | 5640 | 0/1 |  | REG_TO_MEMx120 |  |  | sub_820AE790 |  |
| sub_820B3770 | 96 | 0/5 |  |  |  |  |  |  |
| sub_820B37D0 | 16 | 0/0 |  |  |  |  |  |  |
| sub_820B37E0 | 20 | 0/0 |  |  |  |  |  |  |
| sub_820B37F8 | 128 | 0/3 |  |  |  |  | sub_820B3770 |  |
| sub_820B3878 | 616 | 0/1 |  |  |  |  | sub_820B37F8 |  |
| sub_820B3AE0 | 172 | 0/1 |  |  |  |  | sub_820B37F8 |  |
| sub_820B3B90 | 812 | 0/1 |  |  |  |  | sub_820B37F8, sub_820B3878, sub_820B3AE0 |  |
| sub_820B3EC0 | 260 | 0/1 |  |  |  |  | sub_820B3770, sub_820B3B90 |  |
| sub_820B3FC8 | 252 | 0/1 |  |  |  |  |  |  |
| sub_820B40C8 | 232 | 0/1 |  |  |  |  |  |  |
| sub_820B41B0 | 560 | 0/2 |  |  |  |  |  |  |
| sub_820B43E0 | 1092 | 0/1 |  |  |  |  |  |  |
| sub_820B4828 | 412 | 0/1 |  |  |  |  | sub_820B40C8 |  |
| sub_820B49C8 | 248 | 0/1 |  |  |  |  | sub_820B41B0 |  |
| sub_820B4AC0 | 1504 | 0/1 |  |  |  |  | sub_820B3FC8, sub_820B49C8, sub_820B41B0, sub_820B4828 |  |
| sub_820B50A0 | 732 | 0/1 |  |  |  |  | sub_820B4AC0, sub_820B43E0 |  |
| sub_820B5380 | 1352 | 0/1 |  |  |  | VdQueryVideoMode | sub_820B50A0 | QueryVideoMode |
| sub_820B58C8 | 292 | 0/2 |  |  |  | VdQueryVideoFlags |  | QueryVideoMode |
| sub_820B59F0 | 460 | 0/1 |  |  |  | VdInitializeScalerCommandBuffer | sub_820B58C8, sub_820B5380 | CreateDevice/ResetDevice |
| sub_820B5BC0 | 312 | 0/1 |  |  |  | VdCallGraphicsNotificationRoutines | sub_820B58C8 | CreateDevice/ResetDevice |
| sub_820B5CF8 | 252 | 0/1 |  |  |  | KfAcquireSpinLock, KfReleaseSpinLock |  |  |
| sub_820B5DF8 | 404 | 0/0 |  |  |  | KfAcquireSpinLock, KeQueryPerformanceFrequency, KfReleaseSpinLock |  |  |
| sub_820B5F90 | 424 | 1/3 | pub | WAIT_REG_MEMx2 |  |  | sub_820B9FE8, sub_820BA438, sub_820AE690, sub_820AE868 | espera da GPU (BlockOnFence?) |
| sub_820B6138 | 160 | 0/2 |  | REG_RMW |  |  | sub_820AE690 |  |
| sub_820B61D8 | 272 | 0/1 |  |  |  |  | sub_820B17E0, sub_820B1748, sub_820B1A00, sub_820B1920 |  |
| sub_820B62E8 | 472 | 0/1 |  | WAIT_REG_MEMx2 |  |  | sub_820B5F90, sub_820AE690, sub_820B59F0, sub_820B6138, sub_820B61D8 | espera da GPU (BlockOnFence?) |
| sub_820B64C0 | 1688 | 1/1 | pub | EVENT_WRITE_SHDx2, REG_TO_MEMx2, REG_RMW |  | VdGetSystemCommandBuffer, VdSwap, VdSetDisplayMode, VdGetCurrentDisplayInformation | sub_820AE690, sub_820BE5E0, sub_820B62E8, sub_820B5F90, sub_820B6138… | physical free (resource release); display info; CreateDevice/Swap; PersistDisplay; SetDisplayMode; Swap/Present; fence / evento |
| sub_820B6B58 | 732 | 0/1 |  |  |  |  | sub_820B1AF0 |  |
| sub_820B6E38 | 692 | 0/1 |  |  |  | VdQueryVideoMode | sub_820B5BC0 | QueryVideoMode |
| sub_820B70F0 | 156 | 0/1 |  |  |  |  | sub_820BD8B0, sub_820AEA78 |  |
| sub_820B7190 | 88 | 0/2 |  |  |  |  | sub_820B7190 |  |
| sub_820B71E8 | 32 | 0/0 |  |  |  |  |  |  |
| sub_820B7208 | 40 | 0/0 |  |  |  | VdShutdownEngines |  | Release device |
| sub_820B7230 | 544 | 1/0 | pub |  |  | VdInitializeEngines, VdSetGraphicsInterruptCallback, VdIsHSIOTrainingSucceeded | sub_820AEAF0, sub_820B8DC0, sub_820B7670, sub_820B6E38, sub_820B6B58… | API PUBLICA (so chamada pelo jogo); CreateDevice; EDRAM |
| sub_820B7450 | 544 | 2/0 | pub |  |  | VdSetSystemCommandBufferGpuIdentifierAddress, KeSetEvent, VdSetGraphicsInterruptCallback, VdShutdownEngines | sub_820B11C0, sub_820AEA78, sub_820BD8B0, sub_820B9F30, sub_820B70F0… | API PUBLICA (so chamada pelo jogo); CreateDevice; Release device |
| sub_820B7670 | 464 | 0/1 |  | REG_RMWx2 |  |  | sub_820AE690 |  |
| sub_820B7840 | 116 | 0/3 |  |  |  |  |  |  |
| sub_820B78B8 | 620 | 0/1 |  | EVENT_WRITE_SHD |  |  | sub_820ADFB0, sub_820B10E8, sub_820B1028 | fence / evento |
| sub_820B7B28 | 184 | 0/1 |  |  |  |  |  |  |
| sub_820B7BE0 | 200 | 0/1 |  |  |  |  |  |  |
| sub_820B7CA8 | 312 | 0/1 |  |  |  |  |  |  |
| sub_820B7DE0 | 244 | 0/1 |  |  |  |  |  |  |
| sub_820B7ED8 | 260 | 0/1 |  |  |  |  | sub_820B1340 |  |
| sub_820B7FE0 | 868 | 0/1 |  |  |  |  | sub_820B7B28, sub_820ADFB0, sub_820B78B8, sub_820B7BE0, sub_820B7CA8… |  |
| sub_820B8348 | 420 | 0/1 |  |  |  | KfReleaseSpinLockx2, KfAcquireSpinLock | sub_820B7840, sub_820B10E8, sub_820B1028 |  |
| sub_820B84F0 | 788 | 0/1 |  |  |  |  | sub_820B7840, sub_820B8348, sub_820B7FE0 |  |
| sub_820B8808 | 380 | 0/0 |  |  |  | KeWaitForSingleObjectx2, KeResetEvent | sub_820B5F90, sub_820B64C0, sub_820B84F0 |  |
| sub_820B8988 | 136 | 0/0 |  |  |  | KeSetEvent | sub_820B7840 |  |
| sub_820B8A10 | 496 | 0/1 |  |  |  |  | sub_820AE690 |  |
| sub_820B8C00 | 444 | 0/1 |  |  |  |  | sub_820AE158, sub_820AE868, sub_820AE5B8 |  |
| sub_820B8DC0 | 380 | 0/1 |  |  |  |  |  |  |
| sub_820B8F40 | 16 | 0/0 |  |  |  |  |  |  |
| sub_820B8F50 | 372 | 0/2 |  |  |  |  | sub_820AE690, sub_820AE790, sub_820B1340 |  |
| sub_820B90C8 | 108 | 0/1 |  |  |  |  |  |  |
| sub_820B9138 | 100 | 0/1 |  |  |  |  |  |  |
| sub_820B91A0 | 1100 | 0/1 |  |  |  |  | sub_820B9138, sub_820B8F50 |  |
| sub_820B95F0 | 1224 | 0/1 |  |  |  |  | sub_820B8F50, sub_820B90C8 |  |
| sub_820B9AB8 | 4 | 0/0 |  |  |  |  | sub_820AEA78 |  |
| sub_820B9AC0 | 276 | 0/1 |  |  |  |  | sub_820B91A0 |  |
| sub_820B9BD8 | 164 | 0/0 |  |  |  |  | sub_820BC390 |  |
| sub_820B9C80 | 444 | 0/0 |  |  |  |  | sub_820B95F0, sub_820AE690 |  |
| sub_820B9E40 | 240 | 0/1 |  |  |  |  |  |  |
| sub_820B9F30 | 180 | 0/1 |  |  |  |  |  |  |
| sub_820B9FE8 | 220 | 0/1 |  | EVENT_WRITE_SHD, REG_TO_MEM |  |  | sub_820AE690 | fence / evento |
| sub_820BA0C8 | 880 | 0/1 |  |  |  | VdEnableDisableClockGatingx2 | sub_820AEA78, sub_820B1340, sub_820B1B60, sub_820B2168, sub_820B9AC0 | power |
| sub_820BA438 | 364 | 0/2 |  |  |  |  | sub_820AE690 |  |
| sub_820BA5A8 | 1184 | 2/0 | pub | EVENT_WRITE |  |  | sub_820B8A10, sub_820AE690 | API PUBLICA (so chamada pelo jogo); fence / evento |
| sub_820BAA48 | 844 | 1/0 | pub |  |  |  | sub_820BA438, sub_820AE690, sub_820AE868, sub_820B8C00 | API PUBLICA (so chamada pelo jogo) |
| sub_820BAD98 | 248 | 0/1 |  |  |  |  |  |  |
| sub_820BAE90 | 1204 | 0/2 |  |  |  |  |  |  |
| sub_820BB348 | 3852 | 3/0 | pub | EVENT_WRITEx4, WAIT_REG_MEMx2, SET_CONSTANT, INVALIDATE_STATE, IM_LOAD_IMMEDIATE | REGISTERS:0x2319 |  | sub_820BAD98, sub_820BAE90, sub_820AF228, sub_820AF5C0, sub_820AE690 | API PUBLICA (so chamada pelo jogo); carga de shader (Set*Shader pending); fence / evento; espera da GPU (BlockOnFence?); invalidate state |
| sub_820BC258 | 20 | 0/0 |  |  |  |  |  |  |
| sub_820BC270 | 20 | 0/0 |  |  |  |  |  |  |
| sub_820BC288 | 52 | 0/0 |  |  |  |  |  |  |
| sub_820BC2C0 | 84 | 0/0 |  |  |  |  |  |  |
| sub_820BC318 | 72 | 0/0 |  |  |  |  |  |  |
| sub_820BC360 | 20 | 0/0 |  |  |  |  |  |  |
| sub_820BC378 | 20 | 0/0 |  |  |  |  |  |  |
| sub_820BC390 | 704 | 0/1 |  |  |  |  |  |  |
| sub_820BC650 | 268 | 0/1 |  |  |  | MmFreePhysicalMemoryx3 |  | physical free (resource release) |
| sub_820BC760 | 3308 | 0/1 |  |  |  | MmAllocatePhysicalMemoryExx2 |  | physical alloc (resource create) |
| sub_820BD450 | 184 | 0/2 |  |  |  |  |  |  |
| sub_820BD508 | 932 | 0/1 |  |  |  | VdGetCurrentDisplayInformation | sub_820BD8B0, sub_820B3770, sub_820BC760 | display info |
| sub_820BD8B0 | 1056 | 0/4 |  |  |  | VdGetCurrentDisplayInformation, KeQueryPerformanceFrequency | sub_820AE790, sub_820BD450, sub_820B17E0, sub_820B1748, sub_820BC650 | display info |
| sub_820BDCD0 | 2320 | 0/1 |  | INVALIDATE_STATE, IM_LOAD_IMMEDIATE, DRAW_INDX_2, EVENT_WRITE |  |  | sub_820AF228, sub_820AF5C0, sub_820AE690, sub_820B17E0, sub_820B1748… | DrawVerticesUP / quad (Clear, Resolve); carga de shader (Set*Shader pending); fence / evento; invalidate state |
| sub_820BE5E0 | 232 | 0/1 |  |  |  |  | sub_820BD508, sub_820BD8B0, sub_820BDCD0 |  |
| sub_820BE6C8 | 232 | 0/2 |  |  |  | VdRetrainEDRAMx2, KeEnterCriticalRegion, VdRetrainEDRAMWorker, KeLeaveCriticalRegion | sub_820AEA78 | EDRAM |
| sub_820BE7B0 | 748 | 0/1 |  | DRAW_INDX_2 |  |  | sub_820AE690 | DrawVerticesUP / quad (Clear, Resolve) |
| sub_820BEAA0 | 592 | 0/1 |  |  |  |  | sub_820BE7B0 |  |
| sub_820BECF0 | 1420 | 0/1 |  |  |  |  | sub_820AE690, sub_820AF228, sub_820BAE90, sub_820BEAA0 |  |
| sub_820BF280 | 1680 | 1/0 | pub | IM_LOAD_IMMEDIATEx2, INVALIDATE_STATE |  |  | sub_820AF228, sub_820AF5C0, sub_820AE690, sub_820BECF0 | API PUBLICA (so chamada pelo jogo); carga de shader (Set*Shader pending); invalidate state |
| sub_820C4C28 | 320 | 1/0 |  | EVENT_WRITE_SHDx3 |  |  |  | fence / evento |
| sub_821E27B8 | 1252 | 1/0 |  | IM_LOAD, WAIT_REG_EQ, COND_EXEC |  |  |  | carga de shader (Set*Shader pending); espera da GPU (BlockOnFence?) |
| sub_824075F0 | 472 | 0/0 |  | SET_STATE |  |  |  |  |
| sub_824077C8 | 476 | 0/0 |  | SET_STATE, IM_LOAD |  |  |  | carga de shader (Set*Shader pending) |
| sub_824079A8 | 984 | 0/0 |  | SET_STATE, IM_LOAD |  |  |  | carga de shader (Set*Shader pending) |
