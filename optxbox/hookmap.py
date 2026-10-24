"""Mapa de hooks do Direct3D (caminho Renut) para outra XEX, a partir do mapa do MGR.

O Renut intercepta 29 funcoes da biblioteca D3D do XDK no MGR (XDK 21173), cada uma
reconhecida por instrucoes que fixam a interface e o layout do device (offsets do
device, constantes). Jogos com um XDK proximo tem as mesmas instrucoes noutros
enderecos. Este comando le o codigo gerado pelo ReXGlue (a desmontagem fica em
comentario: "// 0x8208000C: li r4,1") e procura, para cada funcao do mapa, as
funcoes do jogo que tem todas as instrucoes de prova. As provas "bl 0x..." do MGR
viram "chama a funcao do mapa com esse papel", resolvidas em varias passagens.

Uso:
  optxbox hookmap --generated <jogo>/generated/default [--out mapa.md] [--json mapa.json]
                  [--image default.xex.img --base 0x82000000 --header renut_hook_map.h]

Com --image (a imagem PE ja desencriptada/descomprimida, ver `optxbox xex`), escreve
tambem o cabecalho de guardas de codigo (64 bytes + FNV-32 de cada funcao), no formato
do mgr_hook_map.h do mgr-nx-deko.
Origem do mapa: tools/mgr_renut_hooks.py do mgr-nx-deko (GPL-3.0, tuancapoo).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# (endereco no MGR, papel, instrucoes de prova) - mgr-nx-deko tools/mgr_renut_hooks.py
MGR_MAP = [
    (0x826B2418, "Direct3D_CreateDevice", ["li r3,24704", "cmpwi cr6,r29,2", "stw r30,24392(r31)"]),
    (0x826C0C48, "InitializePresentationParameters", ["stw r3,15232(r29)", "stw r5,15236(r29)", "addi r3,r29,13948"]),
    (0x826C0278, "InitializeApiState", ["lwz r25,14000(r3)", "stw r23,13088(r31)", "stw r10,13084(r31)"]),
    (0x826C0930, "XenonGpu_Initialize", ["std r11,11008(r3)", "stw r3,11016(r31)", "stw r3,17136(r31)"]),
    (0x826C0EC8, "HardwareDeviceSetup_reference", ["addi r3,r3,15348", "addi r3,r31,15376", "stfs f13,21996(r31)"]),
    (0x826B5688, "KickOff", ["lwz r11,13600(r31)", "bl 0x826b5348", "lwz r3,48(r31)"]),
    (0x826B5348, "KickOffSegment", ["lwz r30,15332(r3)", "stw r10,48(r31)", "bl 0x826b45a8"]),
    (0x826B58C0, "BeginRingBig", ["rlwinm r30,r4,2,0,29", "bl 0x826b5688", "bl 0x826b45a8"]),
    (0x826B4078, "RingBufferDeviceAllocate", ["lwz r11,0(r5)", "stw r11,0(r29)", "lwz r11,15320(r3)"]),
    (0x826B44C0, "AllocateInlineData", ["rlwinm r11,r4,2,0,29", "lwz r3,13920(r31)", "bl 0x826b4078"]),
    (0x826B45A8, "NewSegment", ["stw r11,48(r31)", "stw r10,56(r31)", "stw r11,52(r31)"]),
    (0x826B5A08, "SetRingBufferParameters", ["bl 0x826b5938", "stw r30,15308(r31)"]),
    (0x826B42A8, "BlockOnFence", ["lwz r10,11036(r3)", "lwz r11,11024(r3)", "bl 0x826b1c88"]),
    (0x826B1C88, "CBlocker_Check", ["lwz r29,0(r3)", "lwz r11,11024(r29)", "lwz r11,11016(r29)"]),
    (0x826B57C8, "IsFencePending", ["lwz r11,11036(r31)", "bl 0x826b5688", "lwz r11,11024(r31)"]),
    (0x826B59B0, "InsertCallback", ["mr r30,r4", "mr r29,r5", "mr r28,r6", "bl 0x826b4d38"]),
    (0x826B3050, "SynchronizeToPresentationInterval", ["lwz r11,14000(r31)", "ori r11,r11,16", "stb r11,11069(r31)"]),
    (0x826B3510, "Swap_shared", ["lwz r11,16968(r31)", "stw r30,11056(r31)", "addi r26,r31,15408"]),
    (0x826BC928, "DrawVertices_shared", ["mr r23,r5", "bl 0x826cb580", "ori r11,r11,8705"]),
    (0x826BCD40, "DrawIndexedVertices_shared", ["bl 0x826cb580", "lwz r24,12812(r31)"]),
    (0x826BC468, "BeginVertices", ["mullw r9,r5,r6", "stb r10,12904(r3)", "stw r11,13844(r31)"]),
    (0x826BC260, "ClearF", ["lwz r7,12816(r3)", "lwz r11,12832(r3)", "bl 0x826bbbe0"]),
    (0x826BB0D0, "Resolve", ["lwz r30,260(r1)", "lwz r29,252(r1)", "bl 0x826b9f78"]),
    (0x826ACD00, "XGRegisterVertexShader", ["li r5,872", "stw r30,32(r31)", "lwz r11,872(r31)"]),
    (0x826AC3D8, "XGRegisterPixelShader", ["li r10,7", "stw r4,24(r3)"]),
    (0x826AC938, "CreateVertexDeclaration", ["cmplwi cr6,r9,255", "mulli r11,r11,12", "bl 0x826ac848"]),
    (0x826AAF80, "D3DResource_Destroy", ["clrlwi r10,r11,28", "bl 0x826b42a8", "bl 0x82715a90"]),
    (0x826B5FC8, "WindowScissor", ["mr r25,r4", "mr r24,r5", "mr r23,r6", "mr r22,r7", "ori r11,r11,8320"]),
    (0x826B2FC0, "EngineSwapProgress_reference", ["lwz r11,16968(r3)", "lwz r11,16976(r3)", "stw r11,8(r4)"]),
]

FUNC_RE = re.compile(r"^DEFINE_REX_FUNC\(sub_([0-9A-F]+)\) \{(.*?)(?=^DEFINE_REX_FUNC|\Z)", re.M | re.S)
INSN_RE = re.compile(r"^\s*// (?:0x[0-9A-Fa-f]+: )?([a-z][a-z0-9.+-]* ?.*?)\s*$", re.M)


def listings(folder: Path) -> dict[int, list[str]]:
    found: dict[int, list[str]] = {}
    for path in sorted(folder.glob("*_recomp*.cpp")):
        text = path.read_text(encoding="utf-8", errors="replace")
        for m in FUNC_RE.finditer(text):
            found[int(m[1], 16)] = [s.strip() for s in INSN_RE.findall(m[2])]
    return found


def calls(insns: list[str]) -> set[int]:
    out = set()
    for s in insns:
        m = re.match(r"bl 0x([0-9a-f]+)$", s)
        if m:
            out.add(int(m[1], 16))
    return out


def fnv32(data: bytes) -> int:
    value = 2166136261
    for byte in data:
        value = ((value ^ byte) * 16777619) & 0xFFFFFFFF
    return value


def match(funcs: dict[int, list[str]]):
    role_of = {addr: role for addr, role, _ in MGR_MAP}
    result: dict[str, list[int]] = {}
    plain = {}
    for addr, role, ev in MGR_MAP:
        plain[role] = [e for e in ev if not e.startswith("bl 0x")]
        result[role] = [va for va, ins in funcs.items() if all(e in ins for e in plain[role])] if plain[role] else []
    # Provas "bl": a funcao tem de chamar o candidato unico do papel chamado.
    for _ in range(4):
        changed = False
        for addr, role, ev in MGR_MAP:
            need = [role_of.get(int(e[5:], 16)) for e in ev if e.startswith("bl 0x")]
            targets = []
            for r in need:
                if r and len(result.get(r, [])) == 1:
                    targets.append(result[r][0])
            if not targets:
                continue
            base = result[role] if plain[role] else list(funcs)
            cand = [va for va in base if all(t in calls(funcs[va]) for t in targets)]
            if cand != result[role]:
                result[role] = cand
                changed = True
        if not changed:
            break
    # A biblioteca D3D do XDK e ligada contigua: os candidatos fora do intervalo dos
    # papeis ja unicos (com folga) saem; um endereco ja dado a outro papel tambem.
    uniq = [c[0] for c in result.values() if len(c) == 1]
    if uniq:
        lo, hi = min(uniq) - 0x8000, max(uniq) + 0x8000
        for _ in range(3):
            taken = {c[0] for c in result.values() if len(c) == 1}
            for addr, role, ev in MGR_MAP:
                c = result[role]
                if len(c) > 1:
                    c2 = [va for va in c if lo <= va <= hi and va not in taken]
                    if c2:
                        result[role] = c2
        # Varios candidatos: o mais perto da posicao prevista pela ordem do MGR (a funcao
        # unica mais proxima no MGR e o mesmo deslocamento).
        mgr_of = {role: addr for addr, role, _ in MGR_MAP}
        for addr, role, ev in MGR_MAP:
            c = result[role]
            if len(c) <= 1:
                continue
            anchors = [(abs(mgr_of[r] - addr), mgr_of[r], v[0]) for r, v in result.items()
                       if len(v) == 1 and r != role]
            if not anchors:
                continue
            _, a_mgr, a_game = min(anchors)
            want = a_game + (addr - a_mgr)
            best = min(c, key=lambda va: abs(va - want))
            if abs(best - want) < 0x200:
                result[role] = [best]
                relaxed.add(role)
        # Nao encontrados: tentar sem uma das provas (dentro do intervalo), marcado "provavel".
        for addr, role, ev in MGR_MAP:
            if result[role] or len(plain[role]) < 2:
                continue
            taken = {c[0] for c in result.values() if len(c) == 1}
            for drop in range(len(plain[role])):
                ev2 = [e for i, e in enumerate(plain[role]) if i != drop]
                c = [va for va, ins in funcs.items()
                     if lo <= va <= hi and va not in taken and all(e in ins for e in ev2)]
                if len(c) == 1:
                    result[role] = c
                    relaxed.add(role)
                    break
    return result


relaxed: set[str] = set()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="optxbox hookmap", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--generated", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--json", type=Path)
    ap.add_argument("--image", type=Path)
    ap.add_argument("--base", type=lambda x: int(x, 0), default=0x82000000)
    ap.add_argument("--header", type=Path)
    a = ap.parse_args(argv)
    funcs = listings(a.generated)
    if not funcs:
        print("nenhuma funcao encontrada em", a.generated, file=sys.stderr)
        return 1
    res = match(funcs)
    lines = [f"# Mapa de hooks do Direct3D ({a.generated})", "",
             f"{len(funcs)} funcoes lidas. Provas do MGR (XDK 21173, mgr-nx-deko).", "",
             "| Papel | MGR | Encontrado | Situacao |", "|---|---|---|---|"]
    ok = 0
    for addr, role, _ in MGR_MAP:
        c = res[role]
        if len(c) == 1:
            st, ok = ("provavel" if role in relaxed else "unico"), ok + 1
        elif not c:
            st = "nao encontrado"
        else:
            st = f"{len(c)} candidatos"
        lines.append(f"| {role} | {addr:08X} | {' '.join('%08X' % v for v in c[:6])} | {st} |")
    lines += ["", f"**{ok} de {len(MGR_MAP)} com candidato unico.**"]
    md = "\n".join(lines) + "\n"
    if a.out:
        a.out.write_text(md)
    else:
        print(md)
    if a.json:
        a.json.write_text(json.dumps({role: ["%08X" % v for v in c] for role, c in res.items()}, indent=1))
    if a.image and a.header:
        img = a.image.read_bytes()
        rows = []
        for addr, role, _ in MGR_MAP:
            c = res[role]
            if len(c) != 1:
                continue
            off = c[0] - a.base
            data = img[off:off + 64]
            rows.append(f'  {{0x{c[0]:08X}u, 64u, 0x{fnv32(data):08X}u, "{role}"}},')
        a.header.write_text(
            "// Gerado por optxbox hookmap a partir do mapa do MGR (mgr-nx-deko).\n#pragma once\n#include <cstdint>\n"
            "namespace renut::gpu::game {\nstruct GuestCodeGuard { uint32_t address, bytes, fnv32; const char* name; };\n"
            "inline constexpr GuestCodeGuard kGuestCodeGuards[] = {\n" + "\n".join(rows) + "\n};\n}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
