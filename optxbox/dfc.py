"""Leitor de capturas .dfc (formato "DFC1" do DBZ3-Android, patch 0027).

Formato: cabecalho b'DFC1', depois registos  <u32 tipo><u32 tamanho><corpo>:

  1 regs    u32 n, n x (u32 indice, u32 valor)      escritas de registos desde o ultimo registo
  2 draw    u32 prim, u32 index_count, u32 ib_32bit, u32 ib_endian, u32 ib_base, u32 ib_size,
            u64 vs_hash, u64 ps_hash, u32 draw_index
  3 copy    (corpo vazio ou ignorado) resolve com o estado de registos atual
  4 swap    u32 frontbuffer, u32 largura, u32 altura, u32 frame_index
  5 shader  u32 tipo (0 VS, 1 PS), u64 hash, u32 n_dwords, n x u32 ucode (ordem do host)
  6 memory  u32 endereco fisico, u32 n, n bytes  (memoria do guest lida pelo draw seguinte)
  7 text    texto UTF-8 (comentario)

O resolve da Xenos chega como um draw com RB_MODECONTROL = 6 (copy) seguido do registo 3;
aqui esse draw e dobrado no evento Resolve e nao conta como draw.
"""
from __future__ import annotations

import os
import re
import struct
from collections import namedtuple

MAGIC = b'DFC1'
REG_COUNT = 0x5003

# Indices fixos (ver register_table.inc do SDK); load_reg_names() alarga a lista.
REGS = {
    'RB_SURFACE_INFO': 0x2000, 'RB_COLOR_INFO': 0x2001, 'RB_DEPTH_INFO': 0x2002,
    'PA_SC_WINDOW_SCISSOR_TL': 0x2081, 'PA_SC_WINDOW_SCISSOR_BR': 0x2082,
    'PA_CL_VPORT_XSCALE': 0x210F, 'RB_COLOR_MASK': 0x2104, 'RB_DEPTHCONTROL': 0x2200,
    'RB_BLENDCONTROL0': 0x2201, 'RB_COLORCONTROL': 0x2202, 'PA_CL_VTE_CNTL': 0x2206,
    'RB_MODECONTROL': 0x2208, 'RB_COPY_CONTROL': 0x2318, 'RB_COPY_DEST_BASE': 0x2319,
    'RB_COPY_DEST_PITCH': 0x231A, 'RB_COPY_DEST_INFO': 0x231B,
    'SHADER_CONSTANT_FETCH_00_0': 0x4800,
}

PRIMS = {1: 'points', 2: 'lines', 3: 'line_strip', 4: 'tri_list', 5: 'tri_fan', 6: 'tri_strip',
         8: 'rect_list', 13: 'quad_list', 14: 'quad_strip', 15: 'polygon'}
COLOR_FMT = {0: '8_8_8_8', 1: '8_8_8_8_GAMMA', 2: '2_10_10_10', 3: '2_10_10_10_FLOAT', 4: '16_16',
             5: '16_16_16_16', 6: '16_16_FLOAT', 7: '16_16_16_16_FLOAT', 10: '2_10_10_10_AS_10_10_10_10',
             12: '2_10_10_10_FLOAT_AS_16_16_16_16', 14: '32_FLOAT', 15: '32_32_FLOAT'}
TEX_FMT = {2: '8', 4: '5_6_5', 6: '8_8_8_8', 7: '2_10_10_10', 10: '8_8', 15: '4_4_4_4', 16: '10_11_11',
           17: '11_11_10', 18: 'DXT1', 19: 'DXT2_3', 20: 'DXT4_5', 22: '24_8', 23: '24_8_FLOAT', 24: '16',
           25: '16_16', 26: '16_16_16_16', 30: '16_FLOAT', 31: '16_16_FLOAT', 32: '16_16_16_16_FLOAT',
           33: '32', 34: '32_32', 35: '32_32_32_32', 36: '32_FLOAT', 37: '32_32_FLOAT',
           38: '32_32_32_32_FLOAT', 49: 'DXN', 57: '32_32_32_FLOAT', 58: 'DXT3A', 59: 'DXT5A', 60: 'CTX1'}
# Formatos de vertice em float que sabemos descodificar: formato -> numero de componentes.
VTX_FLOAT = {36: 1, 37: 2, 57: 3, 38: 4}
EDRAM_MODE = {0: 'ignore', 4: 'color_depth', 5: 'depth', 6: 'copy'}


def load_reg_names(path):
    """Acrescenta nomes de registos de um register_table.inc (opcional)."""
    if not path or not os.path.isfile(path):
        return 0
    n = 0
    with open(path) as f:
        for m in re.finditer(r'XE_GPU_REGISTER\((0x[0-9A-Fa-f]+),\s*\w+,\s*(\w+)\)', f.read()):
            REGS[m.group(2)] = int(m.group(1), 16)
            n += 1
    return n


def f32(v):
    return struct.unpack('<f', struct.pack('<I', v & 0xFFFFFFFF))[0]


class RT(namedtuple('RT', 'pitch msaa cbase cfmt dbase dfmt')):
    """Configuracao de render target (o que o Xenia trata como uma "configuracao" do EDRAM)."""
    __slots__ = ()

    @property
    def samples(self):
        return 1 << self.msaa

    def short(self):
        return 'p%d %dx C@%d D@%d' % (self.pitch, self.samples, self.cbase, self.dbase)

    def describe(self):
        return 'pitch=%d msaa=%dx color@%d %s depth@%d %s' % (
            self.pitch, self.samples, self.cbase, COLOR_FMT.get(self.cfmt, str(self.cfmt)),
            self.dbase, 'D24FS8' if self.dfmt else 'D24S8')


Tex = namedtuple('Tex', 'slot addr w h fmt tiled')
VFetch = namedtuple('VFetch', 'slot addr size endian')


class Draw:
    kind = 'draw'
    __slots__ = ('n', 'frame', 'prim', 'count', 'ib', 'vs', 'ps', 'rt', 'scissor', 'vte', 'mode',
                 'blend', 'colorctl', 'mask', 'depthctl', 'vport', 'tex', 'tex_bound', 'verts', 'ms')

    def __init__(self, **kw):
        for k in self.__slots__:
            setattr(self, k, kw.get(k))

    @property
    def prim_name(self):
        return PRIMS.get(self.prim, str(self.prim))

    @property
    def opaque(self):
        """Sem blending (src=ONE, dst=ZERO para cor e alfa, ou blending desligado)."""
        if self.colorctl is not None and (self.colorctl >> 5) & 1:
            return True
        b = self.blend or 0
        return (b & 0x1FFF) == 0x0001 and ((b >> 16) & 0x1FFF) == 0x0001

    @property
    def covers_target(self):
        """Scissor cobre o alvo todo (largura = pitch do RT a 1x)."""
        x0, y0, x1, y1 = self.scissor
        return x0 == 0 and y0 == 0 and x1 >= self.rt.pitch and y1 > 0


class Resolve:
    kind = 'resolve'
    __slots__ = ('n', 'frame', 'src', 'command', 'clear_color', 'clear_depth', 'dest', 'pitch',
                 'fmt', 'rt', 'scissor', 'ms')

    def __init__(self, **kw):
        for k in self.__slots__:
            setattr(self, k, kw.get(k))

    @property
    def w(self):
        return max(0, self.scissor[2] - self.scissor[0])

    @property
    def h(self):
        return max(0, self.scissor[3] - self.scissor[1])

    @property
    def is_depth(self):
        return self.src == 4

    @property
    def src_name(self):
        return 'depth' if self.src == 4 else 'color%d' % self.src


class Swap:
    kind = 'swap'
    __slots__ = ('frame', 'fb', 'w', 'h')

    def __init__(self, frame, fb, w, h):
        self.frame, self.fb, self.w, self.h = frame, fb, w, h


class Frame:
    def __init__(self, index):
        self.index = index
        self.events = []

    @property
    def draws(self):
        return [e for e in self.events if e.kind == 'draw']

    @property
    def resolves(self):
        return [e for e in self.events if e.kind == 'resolve']


class Shader:
    __slots__ = ('type', 'hash', 'ucode', 'tex_slots', 'vfetch', 'n_tfetch')

    def __init__(self, typ, h, ucode):
        self.type, self.hash, self.ucode = typ, h, ucode
        self.tex_slots, self.vfetch, self.n_tfetch = parse_fetches(ucode)

    @property
    def stage(self):
        return 'vs' if self.type == 0 else 'ps'


def parse_fetches(ucode):
    """Le o ucode Xenos (dwords na ordem do host) e devolve os fetch constants usados:
    (conjunto de slots de textura, [(slot de vertice, stride_dwords, offset_dwords, formato)],
    numero de instrucoes tfetch). Devolve (None, None, 0) se o ucode nao fizer sentido."""
    n = len(ucode) // 4
    if n < 3:
        return None, None, 0
    dw = struct.unpack('<%dI' % n, ucode[:n * 4])
    tex, vtx = set(), []
    execs = []
    end_seen = False
    pair = 0
    first_instr = n // 3
    while not end_seen and pair * 3 + 2 < n and pair * 2 < first_instr:
        d0, d1, d2 = dw[pair * 3:pair * 3 + 3]
        for lo, hi in ((d0, d1 & 0xFFFF), ((d1 >> 16) | ((d2 << 16) & 0xFFFFFFFF), d2 >> 16)):
            op = (hi >> 12) & 0xF
            if op in (1, 2, 3, 4, 5, 6, 13, 14):
                addr, count, seq = lo & 0xFFF, (lo >> 12) & 7, (lo >> 16) & 0xFFF
                execs.append((addr, count, seq))
                first_instr = min(first_instr, addr)
                if op in (2, 4, 6, 14):
                    end_seen = True
        pair += 1
    stride = {}
    ntf = 0
    for addr, count, seq in execs:
        for i in range(count):
            if not (seq >> (i * 2)) & 1:
                continue  # ALU
            k = (addr + i) * 3
            if k + 2 >= n:
                return None, None, 0
            a, b, c = dw[k], dw[k + 1], dw[k + 2]
            op = a & 0x1F
            if op == 0:  # vfetch
                slot = ((a >> 20) & 0x1F) * 3 + ((a >> 25) & 3)
                mini = (b >> 30) & 1
                if not mini:
                    stride[slot] = c & 0xFF
                off = (c >> 8) & 0x7FFFFF
                if off & 0x400000:
                    off -= 0x800000
                vtx.append((slot, stride.get(slot, 0), off, (b >> 16) & 0x3F))
            elif op == 1:  # tfetch
                tex.add((a >> 20) & 0x1F)
                ntf += 1
    return tex, vtx, ntf


def _textures(regs):
    out = []
    base = REGS['SHADER_CONSTANT_FETCH_00_0']
    for i in range(32):
        d = regs[base + i * 6: base + i * 6 + 6]
        if d[0] & 3 != 2:
            continue
        fmt = d[1] & 0x3F
        out.append(Tex(i, ((d[1] >> 12) & 0xFFFFF) << 12, (d[2] & 0x1FFF) + 1, ((d[2] >> 13) & 0x1FFF) + 1,
                       TEX_FMT.get(fmt, str(fmt)), (d[0] >> 31) & 1))
    return out


def _vfetch(regs, slot):
    base = REGS['SHADER_CONSTANT_FETCH_00_0']
    d0, d1 = regs[base + slot * 2], regs[base + slot * 2 + 1]
    if d0 & 3 != 3:
        return None
    return VFetch(slot, d0 & 0xFFFFFFFC, ((d1 >> 2) & 0xFFFFFF) * 4, d1 & 3)


def _rt(regs):
    si, ci, di = regs[0x2000], regs[0x2001], regs[0x2002]
    return RT(si & 0x3FFF, (si >> 16) & 3, ci & 0xFFF, (ci >> 16) & 0xF, di & 0xFFF, (di >> 16) & 1)


def _scissor(regs):
    tl, br = regs[0x2081], regs[0x2082]
    return (tl & 0x7FFF, (tl >> 16) & 0x7FFF, br & 0x7FFF, (br >> 16) & 0x7FFF)


def _swap(raw, endian):
    """Troca de endian da Xenos: 0 nenhuma, 1 8in16, 2 8in32, 3 16in32."""
    if endian == 1:
        return b''.join(raw[i + 1:i + 2] + raw[i:i + 1] for i in range(0, len(raw) - 1, 2))
    if endian == 2:
        n = len(raw) // 4
        return struct.pack('<%dI' % n, *struct.unpack('>%dI' % n, raw[:n * 4]))
    if endian == 3:
        n = len(raw) // 4
        return struct.pack('<%dI' % n, *[((v >> 16) | (v << 16)) & 0xFFFFFFFF
                                         for v in struct.unpack('<%dI' % n, raw[:n * 4])])
    return raw


class Memory:
    """Blocos de memoria do guest pela ordem em que chegaram (o mais recente ganha)."""

    def __init__(self):
        self.blocks = []
        self.total = 0

    def add(self, addr, data):
        self.blocks.append((addr, data))
        self.total += len(data)

    def read(self, addr, n):
        for base, data in reversed(self.blocks):
            if base <= addr and addr + n <= base + len(data):
                return data[addr - base:addr - base + n]
        return None


MAX_VERTS = 6  # so se descodificam vertices de draws pequenos (retangulos de ecra inteiro)


def _decode_verts(regs, mem, vs, count, ib):
    """Vertices (lista por vertice de atributos float) de um draw pequeno, a partir do VS."""
    if vs is None or not vs.vfetch or count == 0 or count > MAX_VERTS:
        return None
    if ib:
        base, size, is32, endian = ib
        raw = mem.read(base, count * (4 if is32 else 2))
        if raw is None:
            return None
        raw = _swap(raw, endian)
        idx = struct.unpack('<%d%s' % (count, 'I' if is32 else 'H'), raw)
    else:
        idx = range(count)
    verts = []
    for v in idx:
        attrs = []
        for slot, stride, off, fmt in vs.vfetch:
            ncomp = VTX_FLOAT.get(fmt)
            fc = _vfetch(regs, slot)
            if not ncomp or fc is None or stride == 0:
                continue
            raw = mem.read(fc.addr + (v * stride + off) * 4, ncomp * 4)
            if raw is None:
                return None
            raw = _swap(raw, fc.endian)
            attrs.append(tuple(round(x, 4) for x in struct.unpack('<%df' % ncomp, raw)))
        if not attrs:
            return None
        verts.append(attrs)
    return verts


class Capture:
    def __init__(self, path, timing=None):
        self.path = path
        self.frames = []
        self.shaders = {}
        self.memory = Memory()
        self.texts = []
        self.n_draws = 0
        self._parse()
        self.timing = self._load_timing(timing if timing is not None else path + '.timing.txt')

    # -- leitura ------------------------------------------------------------
    @staticmethod
    def records(path):
        with open(path, 'rb') as f:
            data = f.read()
        if data[:4] != MAGIC:
            raise ValueError('%s: nao e uma captura DFC1' % path)
        off = 4
        while off + 8 <= len(data):
            typ, size = struct.unpack_from('<II', data, off)
            off += 8
            yield typ, data[off:off + size]
            off += size

    def _parse(self):
        regs = [0] * REG_COUNT
        frame = Frame(0)
        self.frames.append(frame)
        pending_copy_draw = None
        for typ, body in self.records(self.path):
            if typ == 1:
                n = struct.unpack_from('<I', body)[0]
                for i, v in struct.iter_unpack('<II', body[4:4 + n * 8]):
                    if i < REG_COUNT:
                        regs[i] = v
            elif typ == 2:
                prim, ic, ib32, ibe, ibb, ibl, vsh, psh, di = struct.unpack_from('<IIIIIIQQI', body)
                self.n_draws += 1
                mode = regs[REGS['RB_MODECONTROL']] & 7
                if mode == 6:
                    pending_copy_draw = di
                    continue
                vs, ps = self.shaders.get(vsh), self.shaders.get(psh)
                bound = _textures(regs)
                used = [t for t in bound if ps.tex_slots is None or t.slot in ps.tex_slots] if ps else bound
                ib = (ibb, ibl, ib32, ibe) if ibb else None
                frame.events.append(Draw(
                    n=di, frame=frame.index, prim=prim, count=ic, ib=ib, vs=vsh, ps=psh, rt=_rt(regs),
                    scissor=_scissor(regs), vte=regs[REGS['PA_CL_VTE_CNTL']], mode=mode,
                    blend=regs[REGS['RB_BLENDCONTROL0']], colorctl=regs[REGS['RB_COLORCONTROL']],
                    mask=regs[REGS['RB_COLOR_MASK']], depthctl=regs[REGS['RB_DEPTHCONTROL']],
                    vport=tuple(round(f32(regs[REGS['PA_CL_VPORT_XSCALE'] + k]), 3) for k in range(6)),
                    tex=used, tex_bound=bound, verts=_decode_verts(regs, self.memory, vs, ic, ib)))
            elif typ == 3:
                cc = regs[REGS['RB_COPY_CONTROL']]
                fmt = (regs[REGS['RB_COPY_DEST_INFO']] >> 7) & 0x3F
                frame.events.append(Resolve(
                    n=pending_copy_draw, frame=frame.index, src=cc & 7, command=(cc >> 20) & 3,
                    clear_color=(cc >> 8) & 1, clear_depth=(cc >> 9) & 1,
                    dest=regs[REGS['RB_COPY_DEST_BASE']], pitch=regs[REGS['RB_COPY_DEST_PITCH']] & 0x3FFF,
                    fmt=TEX_FMT.get(fmt, str(fmt)), rt=_rt(regs), scissor=_scissor(regs)))
                pending_copy_draw = None
            elif typ == 4:
                fb, w, h, fi = struct.unpack_from('<IIII', body)
                frame.events.append(Swap(frame.index, fb, w, h))
                frame = Frame(fi + 1)
                self.frames.append(frame)
            elif typ == 5:
                st, h, n = struct.unpack_from('<IQI', body)
                self.shaders[h] = Shader(st, h, body[16:16 + n * 4])
            elif typ == 6:
                addr, n = struct.unpack_from('<II', body)
                self.memory.add(addr, body[8:8 + n])
            elif typ == 7:
                self.texts.append(body.decode('utf-8', 'replace'))
        self.frames = [f for f in self.frames if f.events]

    def _load_timing(self, path):
        """<captura>.dfc.timing.txt (patch 0034): ms por draw, indexado pelo draw_index."""
        if not path or not os.path.isfile(path):
            return None
        ms = {}
        with open(path) as f:
            for line in f:
                p = line.split()
                if len(p) >= 5 and not line.startswith('#'):
                    ms[int(p[0])] = (float(p[1]), float(p[2]), p[3].upper(), p[4].upper())
        for fr in self.frames:
            for e in fr.events:
                if e.kind in ('draw', 'resolve') and e.n in ms:
                    e.ms = ms[e.n][1]  # acima do minimo (o minimo e o custo fixo de um passe)
        return ms

    # -- utilitarios --------------------------------------------------------
    def frame(self, index):
        for f in self.frames:
            if f.index == index:
                return f
        raise KeyError(index)

    def complete_frames(self):
        """Frames terminados por um swap (o ultimo pode estar vazio/incompleto)."""
        return [f for f in self.frames if f.events and f.events[-1].kind == 'swap'] or self.frames
