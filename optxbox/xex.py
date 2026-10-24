"""Informacao e imagem PE de uma XEX2 de varejo (Xbox 360).

  optxbox xex info default.xex              titulo, nome original, XDK (versao das bibliotecas)
  optxbox xex image default.xex out.img     imagem PE (desencriptada, compressao basica)

Serve para o mapa de hooks (`optxbox hookmap --image`) e para olhar bytes do jogo
sem recompilar. Compressao "normal" (LZX) nao e suportada: o ReXGlue le essas.
Precisa do pacote Python `cryptography`.
"""

from __future__ import annotations

import argparse
import struct
import sys

RETAIL_KEY = bytes.fromhex("20B185A59D28FDC340583FBB0896BF91")


def _headers(d: bytes) -> dict[int, int]:
    n = struct.unpack(">I", d[20:24])[0]
    out = {}
    for i in range(n):
        k, v = struct.unpack(">II", d[24 + i * 8:32 + i * 8])
        out[k] = v
    return out


def _ver(v: int) -> str:
    return "%d.%d.%d.%d" % ((v >> 28) & 0xF, (v >> 24) & 0xF, (v >> 8) & 0xFFFF, v & 0xFF)


def info(d: bytes) -> dict:
    if d[:4] != b"XEX2":
        raise ValueError("nao e uma XEX2")
    h = _headers(d)
    res = {"base": h.get(0x00010201, 0x82000000), "entry": h.get(0x00010100, 0)}
    if 0x000183FF in h:
        o = h[0x000183FF]
        n = struct.unpack(">I", d[o:o + 4])[0]
        res["original_name"] = d[o + 4:o + 4 + n].split(b"\0")[0].decode(errors="replace")
    if 0x00040006 in h:
        o = h[0x00040006]
        media, version, base_version, title = struct.unpack(">IIII", d[o:o + 16])
        res["title_id"] = "%08X" % title
        res["media_id"] = "%08X" % media
    libs = []
    if 0x000103FF in h:
        o = h[0x000103FF]
        _size, strsz, cnt = struct.unpack(">III", d[o:o + 12])
        names = [s.decode() for s in d[o + 12:o + 12 + strsz].split(b"\0") if s]
        p = o + 12 + strsz
        for _ in range(cnt):
            lsize = struct.unpack(">I", d[p:p + 4])[0]
            _lid, lver, lmin, nidx, ncnt = struct.unpack(">IIIHH", d[p + 24:p + 40])
            libs.append({"name": names[nidx] if nidx < len(names) else str(nidx),
                         "version": _ver(lver), "min": _ver(lmin), "imports": ncnt})
            p += lsize
    res["libraries"] = libs
    o = h[0x000003FF]
    _fs, enc, comp = struct.unpack(">IHH", d[o:o + 8])
    res["encrypted"], res["compression"] = enc, comp
    return res


def image(d: bytes) -> bytes:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    h = _headers(d)
    pe_off = struct.unpack(">I", d[8:12])[0]
    sec = struct.unpack(">I", d[16:20])[0]
    fo = h[0x000003FF]
    fsize, enc, comp = struct.unpack(">IHH", d[fo:fo + 8])
    data = d[pe_off:]
    if enc == 1:
        e = Cipher(algorithms.AES(RETAIL_KEY), modes.ECB()).decryptor()
        key = e.update(d[sec + 0x150:sec + 0x160]) + e.finalize()
        c = Cipher(algorithms.AES(key), modes.CBC(b"\0" * 16)).decryptor()
        data = c.update(data) + c.finalize()
    if comp == 0:
        return bytes(data)
    if comp != 1:
        raise ValueError("compressao %d (LZX) nao suportada" % comp)
    out = bytearray()
    p = 0
    for i in range((fsize - 8) // 8):
        ds, zs = struct.unpack(">II", d[fo + 8 + i * 8:fo + 16 + i * 8])
        out += data[p:p + ds]
        out += b"\0" * zs
        p += ds
    return bytes(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="optxbox xex", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("info")
    p.add_argument("xex")
    p = sub.add_parser("image")
    p.add_argument("xex")
    p.add_argument("out")
    a = ap.parse_args(argv)
    d = open(a.xex, "rb").read()
    if a.cmd == "info":
        i = info(d)
        for k, v in i.items():
            if k == "libraries":
                for lib in v:
                    print("  %-14s %s (min %s), %d imports" % (lib["name"], lib["version"], lib["min"], lib["imports"]))
            elif k in ("base", "entry"):
                print("%s: %08X" % (k, v))
            else:
                print("%s: %s" % (k, v))
        return 0
    img = image(d)
    open(a.out, "wb").write(img)
    print("%s: %d bytes" % (a.out, len(img)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
