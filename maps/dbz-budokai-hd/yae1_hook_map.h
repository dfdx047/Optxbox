// Gerado por optxbox hookmap a partir do mapa do MGR (mgr-nx-deko).
#pragma once
#include <cstdint>
namespace renut::gpu::game {
struct GuestCodeGuard { uint32_t address, bytes, fnv32; const char* name; };
inline constexpr GuestCodeGuard kGuestCodeGuards[] = {
  {0x821C5228u, 64u, 0xD4265CA6u, "Direct3D_CreateDevice"},
  {0x821D57C8u, 64u, 0x28632DCEu, "InitializePresentationParameters"},
  {0x821D4DF8u, 64u, 0x9433D160u, "InitializeApiState"},
  {0x821D54B0u, 64u, 0x7DED2F1Du, "XenonGpu_Initialize"},
  {0x821D5A48u, 64u, 0xF81F8A95u, "HardwareDeviceSetup_reference"},
  {0x821C1630u, 64u, 0xA196FB2Eu, "KickOff"},
  {0x821C12F0u, 64u, 0xA178B4A1u, "KickOffSegment"},
  {0x821C1868u, 64u, 0x8308A8BFu, "BeginRingBig"},
  {0x821C0020u, 64u, 0x594660A5u, "RingBufferDeviceAllocate"},
  {0x821C0468u, 64u, 0x80D37DC0u, "AllocateInlineData"},
  {0x821C0550u, 64u, 0x56A23CAFu, "NewSegment"},
  {0x821C19B0u, 64u, 0x1436D4D8u, "SetRingBufferParameters"},
  {0x821C0250u, 64u, 0xA5D2960Cu, "BlockOnFence"},
  {0x821C4A58u, 64u, 0x7E519B03u, "CBlocker_Check"},
  {0x821C1770u, 64u, 0x206B867Bu, "IsFencePending"},
  {0x821C1958u, 64u, 0xD7C7B270u, "InsertCallback"},
  {0x821C8000u, 64u, 0xA8271426u, "SynchronizeToPresentationInterval"},
  {0x821C84C0u, 64u, 0x4AF8D996u, "Swap_shared"},
  {0x821CB048u, 64u, 0x14AD5F78u, "DrawIndexedVertices_shared"},
  {0x821CAB40u, 64u, 0xA6C485F3u, "BeginVertices"},
  {0x821C9E80u, 64u, 0x23C41D21u, "ClearF"},
  {0x821CD048u, 64u, 0x99D48D0Fu, "Resolve"},
  {0x821C30D8u, 64u, 0x0CDB82C4u, "XGRegisterVertexShader"},
  {0x821C27C0u, 64u, 0xDFF86C8Au, "XGRegisterPixelShader"},
  {0x821C2D20u, 64u, 0xCEF02F60u, "CreateVertexDeclaration"},
  {0x821C40C0u, 64u, 0x47BEA6D3u, "D3DResource_Destroy"},
  {0x821BC5E8u, 64u, 0x63F8EDDCu, "WindowScissor"},
};
}
