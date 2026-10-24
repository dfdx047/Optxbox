// Gerado por optxbox hookmap a partir do mapa do MGR (mgr-nx-deko).
#pragma once
#include <cstdint>
namespace renut::gpu::game {
struct GuestCodeGuard { uint32_t address, bytes, fnv32; const char* name; };
inline constexpr GuestCodeGuard kGuestCodeGuards[] = {
  {0x822360E8u, 64u, 0xD4265CA6u, "Direct3D_CreateDevice"},
  {0x82246688u, 64u, 0x28632DCEu, "InitializePresentationParameters"},
  {0x82245CB8u, 64u, 0xCB686184u, "InitializeApiState"},
  {0x82246370u, 64u, 0xD300955Eu, "XenonGpu_Initialize"},
  {0x82246908u, 64u, 0x71B5D0D9u, "HardwareDeviceSetup_reference"},
  {0x822324F0u, 64u, 0xA196FB2Eu, "KickOff"},
  {0x822321B0u, 64u, 0xA178B4A1u, "KickOffSegment"},
  {0x82232728u, 64u, 0x8308A8BFu, "BeginRingBig"},
  {0x82230EE0u, 64u, 0x594660A5u, "RingBufferDeviceAllocate"},
  {0x82231328u, 64u, 0x80D37DC0u, "AllocateInlineData"},
  {0x82231410u, 64u, 0x56A23CAFu, "NewSegment"},
  {0x82232870u, 64u, 0x85229098u, "SetRingBufferParameters"},
  {0x82231110u, 64u, 0xA5D2960Cu, "BlockOnFence"},
  {0x82235918u, 64u, 0x7E519B03u, "CBlocker_Check"},
  {0x82232630u, 64u, 0x27B9895Cu, "IsFencePending"},
  {0x82232818u, 64u, 0xD7C7B270u, "InsertCallback"},
  {0x82238EC0u, 64u, 0xA8271426u, "SynchronizeToPresentationInterval"},
  {0x82239380u, 64u, 0xAEC68820u, "Swap_shared"},
  {0x8223BF08u, 64u, 0x14AD5F78u, "DrawIndexedVertices_shared"},
  {0x8223BA00u, 64u, 0xA6C485F3u, "BeginVertices"},
  {0x8223AD40u, 64u, 0x23C41D21u, "ClearF"},
  {0x8223DF08u, 64u, 0x99D48D0Fu, "Resolve"},
  {0x82233F98u, 64u, 0x0CDB82C4u, "XGRegisterVertexShader"},
  {0x82233680u, 64u, 0xDFF86C8Au, "XGRegisterPixelShader"},
  {0x82233BE0u, 64u, 0xCEF02F60u, "CreateVertexDeclaration"},
  {0x82234F80u, 64u, 0x87ED86B2u, "D3DResource_Destroy"},
  {0x8222D4A8u, 64u, 0x63F8EDDCu, "WindowScissor"},
};
}
