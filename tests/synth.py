"""Gera capturas .dfc sinteticas pequenas para os testes (nenhum dado de jogo no repositorio)."""
import struct

CLEAR_VS, CLEAR_PS = 0x1E6883FCCDE1F688, 0xA4A965C189287B99
PASS_VS, COPY_PS, SCENE_PS = 0x1111111111111111, 0x2222222222222222, 0x3333333333333333


def _cf_exec_end(addr, count, seq):
    lo = addr | (count << 12) | (seq << 16)
    hi = 2 << 12  # exec_end
    return [lo, hi & 0xFFFF, 0]  # segundo CF do par = nop


def ucode_vs_pos_uv(slot=95):
    """VS: vfetch posicao xy (32_32_FLOAT, offset 0) + vfetch mini uv (offset 2), stride 4 dwords."""
    ci, sel = divmod(slot, 3)
    a = (ci << 20) | (sel << 25)
    words = _cf_exec_end(1, 2, 0b0101)
    words += [a, 37 << 16, 4 | (0 << 8)]
    words += [a, (37 << 16) | (1 << 30), 0 | (2 << 8)]
    return struct.pack('<%dI' % len(words), *words)


def ucode_ps_tfetch(n=1, slot=0):
    words = _cf_exec_end(1, n, int('01' * n, 2))
    for _ in range(n):
        words += [1 | (slot << 20), 0, 0]
    return struct.pack('<%dI' % len(words), *words)


def ucode_alu_only():
    words = _cf_exec_end(1, 1, 0)
    words += [0, 0, 0]
    return struct.pack('<%dI' % len(words), *words)


class Writer:
    def __init__(self):
        self.buf = bytearray(b'DFC1')
        self.draw_index = 0

    def rec(self, typ, body):
        self.buf += struct.pack('<II', typ, len(body)) + body

    def reg_list(self, pairs):
        self.rec(1, struct.pack('<I', len(pairs)) + b''.join(struct.pack('<II', k, v) for k, v in pairs))

    def shader(self, typ, h, ucode):
        self.rec(5, struct.pack('<IQI', typ, h, len(ucode) // 4) + ucode)

    def mem(self, addr, data):
        self.rec(6, struct.pack('<II', addr, len(data)) + data)

    def draw(self, prim, count, vs, ps):
        self.rec(2, struct.pack('<IIIIIIQQI', prim, count, 0, 0, 0, 0, vs, ps, self.draw_index))
        self.draw_index += 1

    def swap(self, fb, frame):
        self.rec(4, struct.pack('<IIII', fb, 1280, 720, frame))

    def text(self, s):
        self.rec(7, s.encode())

    def save(self, path):
        with open(path, 'wb') as f:
            f.write(bytes(self.buf))


def rt(w, pitch, msaa, cbase, dbase, sw=1280, sh=720):
    w.reg_list([(0x2000, pitch | (msaa << 16)), (0x2001, cbase), (0x2002, dbase),
                (0x2081, 0), (0x2082, sw | (sh << 16))])


def tex0(w, addr, tw=1280, th=720):
    w.reg_list([(0x4800, 2), (0x4801, 6 | addr), (0x4802, (tw - 1) | ((th - 1) << 13)),
                (0x4803, 0), (0x4804, 0), (0x4805, 0)])


def verts(w, addr, vs):
    """Vertices (x, y, u, v) big-endian no slot 95."""
    data = b''.join(struct.pack('>4f', *v) for v in vs)
    w.mem(addr, data)
    w.reg_list([(0x4800 + 95 * 2, addr | 3), (0x4800 + 95 * 2 + 1, ((len(data) // 4) << 2) | 2)])


def resolve(w, src, dest, sw=1280, sh=720):
    w.reg_list([(0x2208, 6), (0x2318, src), (0x2319, dest), (0x231A, sw), (0x231B, 6 << 7),
                (0x2081, 0), (0x2082, sw | (sh << 16))])
    w.draw(8, 3, PASS_VS, COPY_PS)
    w.rec(3, b'')
    w.reg_list([(0x2208, 4)])


IDENTITY = [(0, 0, 0, 0), (1280, 0, 1, 0), (0, 720, 0, 1)]
TRANSFORMED = [(100, 50, 0, 0), (900, 50, 1, 0), (100, 600, 0, 1)]


def dbz3_like(path, frames=2):
    """Um frame com os padroes A, B, C e D, mais um efeito com o PS de copia e vertices transformados."""
    w = Writer()
    w.text('synthetic frames=%d' % frames)
    w.shader(0, CLEAR_VS, ucode_alu_only())
    w.shader(1, CLEAR_PS, ucode_alu_only())
    w.shader(0, PASS_VS, ucode_vs_pos_uv())
    w.shader(1, COPY_PS, ucode_ps_tfetch(1))
    w.shader(1, SCENE_PS, ucode_ps_tfetch(2))
    w.reg_list([(0x2201, 0x00010001), (0x2104, 0xF), (0x2208, 4), (0x2206, 0x300)])
    for f in range(frames):
        # A: Clear() 4x pitch 640 (cor e so profundidade), depois cena a 1x pitch 1280 na mesma base
        rt(w, 640, 2, 0, 100, 8192, 8192)
        w.draw(8, 3, CLEAR_VS, CLEAR_PS)
        w.reg_list([(0x2208, 5)])
        w.draw(8, 3, CLEAR_VS, CLEAR_PS)
        w.reg_list([(0x2208, 4)])
        rt(w, 1280, 0, 0, 100)
        tex0(w, 0x15000000, 256, 256)
        for _ in range(3):
            w.draw(4, 300, PASS_VS, SCENE_PS)
        resolve(w, 4, 0x10000000)       # copia da profundidade
        resolve(w, 0, 0x10400000)       # copia da cor
        rt(w, 560, 0, 0, 100, 512, 512)  # passe 512x512 que no EDRAM pisa o ecra
        w.draw(4, 300, PASS_VS, SCENE_PS)
        resolve(w, 0, 0x10800000, 512, 512)
        # C: restauro identidade da cor
        rt(w, 1280, 0, 0, 100)
        tex0(w, 0x10400000)
        verts(w, 0x1F000000 + f * 0x100, IDENTITY)
        w.draw(8, 3, PASS_VS, COPY_PS)
        # B: profundidade restaurada como cor (color base = depth base)
        rt(w, 1280, 0, 100, 100)
        tex0(w, 0x10000000)
        verts(w, 0x1F000040 + f * 0x100, IDENTITY)
        w.draw(8, 3, PASS_VS, COPY_PS)
        # cena volta; le a silhueta 512
        rt(w, 1280, 0, 0, 100)
        tex0(w, 0x10800000, 512, 512)
        w.draw(4, 300, PASS_VS, SCENE_PS)
        # efeito: mesmo PS de copia, vertices transformados, a ler a copia da cor (nao e restauro)
        tex0(w, 0x10400000)
        verts(w, 0x1F000080 + f * 0x100, TRANSFORMED)
        w.reg_list([(0x2201, 0x00010101)])  # aditivo
        w.draw(8, 3, PASS_VS, COPY_PS)
        w.reg_list([(0x2201, 0x00010001)])
        # D: resolve sobrescrito sem leitor; o segundo vai para o ecra
        resolve(w, 0, 0x10C00000)
        w.draw(4, 30, PASS_VS, SCENE_PS)
        resolve(w, 0, 0x10C00000)
        w.swap(0x10C00000, f)
    w.save(path)
    return path
