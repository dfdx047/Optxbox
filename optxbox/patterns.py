"""Deteccao de padroes numa captura .dfc e estimativa do custo em fins de passe.

Padroes do D3D do XDK vistos no DBZ3 (ver docs/pt-BR/PADROES.md):
  A  Clear() = retangulo 4x MSAA de meia largura, seguido de draws a 1x no mesmo EDRAM
  B  restauro da profundidade desenhado como cor (color base == depth base)
  C  copia da cor + restauro identidade (resolve -> passe noutro RT -> copia de volta)
  D  resolves sem leitor antes de serem sobrescritos
Mais estatisticas genericas: mudancas de configuracao de RT, aliasing do EDRAM, resolves por
tamanho, passes de ecra inteiro, shaders por numero de draws, candidatos a pos-processamento.

Tudo e deterministico: a mesma captura da sempre o mesmo resultado (listas ordenadas).
"""
from __future__ import annotations

from collections import Counter, defaultdict

from .profile import device_cost

FULL_AREA = 1280 * 720


def hx(v):
    return '%016X' % v


def _near(a, b, tol):
    return abs(a - b) <= tol


def rect_info(d):
    """Classifica os vertices de um draw pequeno.
    Devolve None (sem vertices) ou dict(full=bool, identity=bool, pos=i, uv=j)."""
    if not d.verts:
        return None
    w = d.scissor[2] - d.scissor[0]
    h = d.scissor[3] - d.scissor[1]
    if w >= 8192:
        w = d.rt.pitch
    if h >= 8192:
        h = None
    nattr = min(len(v) for v in d.verts)
    for pi in range(nattr):
        if len(d.verts[0][pi]) < 2:
            continue
        xs = [v[pi][0] for v in d.verts]
        ys = [v[pi][1] for v in d.verts]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        pix = _near(x0, 0, 0.6) and _near(x1, w, 0.6) and _near(y0, 0, 0.6) and (h is None or _near(y1, h, 0.6))
        half = _near(x0, -0.5, 0.01) and x1 > 0 and _near(y0, -0.5, 0.01)  # posicoes de pixel com meio texel
        ndc = _near(x0, -1, 0.01) and _near(x1, 1, 0.01) and _near(abs(y0), 1, 0.01) and _near(abs(y1), 1, 0.01)
        if not (pix or half or ndc):
            continue
        ident = False
        uvi = None
        for ui in range(nattr):
            if ui == pi or len(d.verts[0][ui]) < 2:
                continue
            ok = True
            for v in d.verts:
                u, vv = v[ui][0], v[ui][1]
                if x1 == x0 or y1 == y0:
                    ok = False
                    break
                eu = (v[pi][0] - x0) / (x1 - x0)
                ev = (v[pi][1] - y0) / (y1 - y0)
                if ndc and y0 > y1:
                    ev = 1 - ev
                if not (_near(u, eu, 0.01) and _near(vv, ev, 0.01)):
                    ok = False
                    break
            if ok:
                ident, uvi = True, ui
                break
        return dict(full=True, identity=ident, pos=pi, uv=uvi)
    return dict(full=False, identity=False, pos=None, uv=None)


def _area(rt, h=720):
    return max(1, rt.pitch * h * rt.samples)


def _pass_cost(rt, ms_full, h=720):
    return ms_full * min(4.0, _area(rt, h) / FULL_AREA)


def _height(d):
    h = d.scissor[3] - d.scissor[1]
    return h if 0 < h < 8192 else 720


def passes(frame):
    """Modelo minimo de passes: um passe = sequencia de draws no mesmo RT sem resolve pelo meio.
    Devolve lista de dicts (rt, draws[], ended_by)."""
    out, cur = [], None
    for e in frame.events:
        if e.kind == 'draw':
            if cur is None or cur['rt'] != e.rt:
                if cur is not None:
                    cur['ended_by'] = 'rt_switch'
                cur = {'rt': e.rt, 'draws': [], 'ended_by': None}
                out.append(cur)
            cur['draws'].append(e)
        else:
            if cur is not None:
                cur['ended_by'] = e.kind
            cur = None
    return out


def _neighbours(events, i0, i1):
    """RT do draw antes de events[i0] e depois de events[i1] (None se houver resolve/swap pelo meio)."""
    prev = events[i0 - 1] if i0 > 0 else None
    nxt = events[i1 + 1] if i1 + 1 < len(events) else None
    return (prev.rt if prev is not None and prev.kind == 'draw' else None,
            nxt.rt if nxt is not None and nxt.kind == 'draw' else None)


def _removal_saving(events, i0, i1, rt):
    """Fins de passe poupados ao remover events[i0..i1] (todos draws no mesmo rt)."""
    prev_rt, next_rt = _neighbours(events, i0, i1)
    saved = 0
    if prev_rt != rt:
        saved += 1  # o grupo deixa de abrir um passe proprio
        if prev_rt is not None and prev_rt == next_rt:
            saved += 1  # os vizinhos juntam-se num so passe
    return saved


class Analysis:
    def __init__(self, cap, prof, device=None):
        self.cap = cap
        self.prof = prof
        self.frames = cap.complete_frames()
        self.nf = max(1, len(self.frames))
        self.dev_key, self.pass_ms, self.dev_note = device_cost(device)
        self.restore_draws = set()  # n dos draws de restauro (B e C)
        self.findings = []
        self.tags = defaultdict(set)  # n do draw/resolve -> {'A', 'B', ...} (para a linha do tempo)
        self.readers = {}  # n do resolve -> [n dos draws que o leem] (ou 'swap')

    # ------------------------------------------------------------------
    def run(self):
        self.stats = self._stats()
        self._rt_aliasing()
        self._pattern_a()
        self._pattern_b()
        self._pattern_c()
        self._pattern_d()
        self._resolve_cost()
        self._fullscreen_and_effects()
        self.findings.sort(key=lambda f: (-f['est_ms_per_frame'], -(f['timing_ms_per_frame'] or 0), f['id']))
        return self.to_dict()

    def _finding(self, fid, title, occ, saved, est_ms, timing_ms, confidence, evidence, details=None,
                 switch_key=None):
        self.findings.append({
            'id': fid, 'title': title,
            'occurrences_per_frame': round(occ / self.nf, 2),
            'pass_breaks_saved_per_frame': round(saved / self.nf, 2),
            'est_ms_per_frame': round(est_ms / self.nf, 2),
            'timing_ms_per_frame': round(timing_ms / self.nf, 2) if timing_ms is not None else None,
            'confidence': confidence,
            'evidence': evidence[:8],
            'details': details or {},
            'switch_key': switch_key or fid,
        })

    def _tms(self, items):
        if self.cap.timing is None:
            return None
        return sum((e.ms or 0.0) for e in items)

    # ------------------------------------------------------------------
    def _stats(self):
        per = []
        ps_count, vs_count, ps_ms = Counter(), Counter(), Counter()
        res_sizes = Counter()
        rt_configs = Counter()
        fullscreen = []
        for fr in self.frames:
            ds = fr.draws
            rs = fr.resolves
            ps_list = passes(fr)
            switches = sum(1 for a, b in zip(ps_list, ps_list[1:]) if a['rt'] != b['rt'])
            per.append({'frame': fr.index, 'draws': len(ds), 'resolves': len(rs), 'passes_min': len(ps_list),
                        'rt_switches': switches, 'rt_configs': len({d.rt for d in ds})})
            for d in ds:
                ps_count[d.ps] += 1
                vs_count[d.vs] += 1
                ps_ms[d.ps] += d.ms or 0.0
                rt_configs[d.rt] += 1
                ri = rect_info(d)
                if ri and ri['full']:
                    fullscreen.append(d)
            for r in rs:
                res_sizes['%dx%d %s' % (r.w, r.h, r.src_name)] += 1
        shaders = []
        for h, c in sorted(ps_count.items(), key=lambda kv: (-kv[1], kv[0])):
            sh = self.cap.shaders.get(h)
            shaders.append({'ps': hx(h), 'draws_per_frame': round(c / self.nf, 1),
                            'ms_per_frame': round(ps_ms[h] / self.nf, 2) if self.cap.timing else None,
                            'tfetch': sh.n_tfetch if sh else None,
                            'effect': self.prof['_effects'].get(h)})
        return {
            'frames': per,
            'avg': {k: round(sum(p[k] for p in per) / self.nf, 1)
                    for k in ('draws', 'resolves', 'passes_min', 'rt_switches', 'rt_configs')},
            'resolves_by_size': [{'size': k, 'per_frame': round(v / self.nf, 1)}
                                 for k, v in sorted(res_sizes.items(), key=lambda kv: (-kv[1], kv[0]))],
            'rt_configs': [{'rt': rt.describe(), 'draws_per_frame': round(c / self.nf, 1)}
                           for rt, c in sorted(rt_configs.items(), key=lambda kv: (-kv[1], kv[0]))],
            'pixel_shaders': shaders,
            'vertex_shaders': [{'vs': hx(h), 'draws_per_frame': round(c / self.nf, 1)}
                               for h, c in sorted(vs_count.items(), key=lambda kv: (-kv[1], kv[0]))],
            'fullscreen_draws_per_frame': round(len(fullscreen) / self.nf, 1),
            'shaders_in_capture': len(self.cap.shaders),
            'memory_mb': round(self.cap.memory.total / 1e6, 1),
            'timing': self.cap.timing is not None,
        }

    # ------------------------------------------------------------------
    def _rt_aliasing(self):
        """Configuracoes de RT diferentes na mesma base do EDRAM: o Xenia copia o conteudo
        (transferencia de propriedade) em cada troca entre elas."""
        occ, saved, est, ev = 0, 0, 0.0, []
        for fr in self.frames:
            ps_list = passes(fr)
            for a, b in zip(ps_list, ps_list[1:]):
                if a['rt'] == b['rt']:
                    continue
                if a['rt'].cbase == b['rt'].cbase or a['rt'].dbase == b['rt'].dbase or \
                        a['rt'].cbase == b['rt'].dbase or a['rt'].dbase == b['rt'].cbase:
                    occ += 1
                    est += _pass_cost(b['rt'], self.pass_ms, _height(b['draws'][0]))
                    if len(ev) < 6:
                        ev.append('frame %d: %s -> %s (draw %d)' % (fr.index, a['rt'].short(), b['rt'].short(),
                                                                    b['draws'][0].n))
        if occ:
            self._finding('rt_aliasing', 'Trocas entre configuracoes de RT que partilham EDRAM (transferencias no Xenia)',
                          occ, 0, est, None, 'alta', ev,
                          {'note': 'Com render targets diretos estas trocas deixam de copiar dados; '
                                   'os fins de passe ficam (sao mudancas reais de alvo). Estimativa: cada troca '
                                   'custa uma transferencia ~ um fim de passe do alvo novo.'})

    def _pattern_a(self):
        cvs, cps = self.prof['_clear_vs'], self.prof['_clear_ps']
        occ, saved, est, items, ev = 0, 0, 0.0, [], []
        structural = 0
        for fr in self.frames:
            evs = fr.events
            i = 0
            while i < len(evs):
                e = evs[i]
                if e.kind != 'draw':
                    i += 1
                    continue
                by_hash = e.vs in cvs and e.ps in cps
                by_shape = e.prim == 8 and e.count == 3 and e.rt.msaa == 2 and (e.vte & 0x300) == 0x300
                if not (by_hash or (by_shape and e.rt.msaa == 2)):
                    i += 1
                    continue
                j = i
                while j + 1 < len(evs) and evs[j + 1].kind == 'draw' and evs[j + 1].rt == e.rt and \
                        evs[j + 1].vs == e.vs and evs[j + 1].ps == e.ps:
                    j += 1
                group = evs[i:j + 1]
                nxt = next((x for x in evs[j + 1:] if x.kind == 'draw'), None)
                follow_1x = bool(nxt and nxt.rt.msaa == 0 and nxt.rt.cbase == e.rt.cbase and
                                 nxt.rt.dbase == e.rt.dbase and nxt.rt.pitch == e.rt.pitch * 2)
                msaa = e.rt.msaa == 2
                if msaa:
                    occ += 1
                    structural += 0 if by_hash else 1
                    # passe 4x proprio + transferencia 4x -> 1x (um passe de copia no alvo 1x)
                    s = 2 if follow_1x else 1
                    saved += s
                    est += s * _pass_cost(nxt.rt if follow_1x else e.rt, self.pass_ms)
                    items.extend(group)
                    for g in group:
                        self.tags[g.n].add('A')
                    modes = '+'.join(sorted({{4: 'cor+prof', 5: 'so prof'}.get(g.mode, str(g.mode)) for g in group}))
                    if len(ev) < 6:
                        ev.append('frame %d draws %s: %s %s, %s, seguido de 1x pitch %s: %s' % (
                            fr.index, ','.join(str(g.n) for g in group), 'hash XDK' if by_hash else 'forma',
                            e.rt.short(), modes, nxt.rt.pitch if nxt else '-', 'sim' if follow_1x else 'nao'))
                i = j + 1
        if occ:
            self._finding('A_clear_msaa', 'Clear() do XDK como retangulo 4x MSAA de meia largura',
                          occ, saved, est, self._tms(items), 'alta' if structural == 0 else 'media', ev,
                          {'vs': self.prof['xdk_clear_vs'], 'ps': self.prof['xdk_clear_ps'],
                           'dbz3_result': 'transfer 1,6 -> 0,12 ms (Adreno 650), 8,7 -> 0,8 ms (Mali-G57)'})

    def _pattern_b(self):
        occ, saved, est, items, ev = 0, 0, 0.0, [], []
        n_depth = 0
        for fr in self.frames:
            evs = fr.events
            depth_dests = set()
            i = 0
            while i < len(evs):
                e = evs[i]
                if e.kind == 'resolve' and e.is_depth:
                    depth_dests.add(e.dest)
                if not (e.kind == 'draw' and e.rt.cbase == e.rt.dbase and e.mode == 4 and (e.mask & 0xF)
                        and e.tex and e.ps not in self.prof['_clear_ps']):
                    i += 1
                    continue
                j = i
                while j + 1 < len(evs) and evs[j + 1].kind == 'draw' and evs[j + 1].rt == e.rt:
                    j += 1
                group = evs[i:j + 1]
                reads_depth = any(t.addr in depth_dests for g in group for t in g.tex)
                occ += 1
                n_depth += 1 if reads_depth else 0
                s = _removal_saving(evs, i, j, e.rt)
                saved += s
                est += s * _pass_cost(e.rt, self.pass_ms, _height(e))
                items.extend(group)
                self.restore_draws.update(g.n for g in group)
                for g in group:
                    self.tags[g.n].add('B')
                if len(ev) < 6:
                    ev.append('frame %d draws %s: %s PS %s, le copia de profundidade: %s, poupa %d passe(s)' % (
                        fr.index, ','.join(str(g.n) for g in group), e.rt.short(), hx(e.ps),
                        'sim' if reads_depth else 'nao', s))
                i = j + 1
        if occ:
            self._finding('B_depth_restore_as_color', 'Restauro da profundidade desenhado como cor (color base = depth base)',
                          occ, saved, est, self._tms(items), 'alta' if n_depth * 2 >= occ else 'media', ev,
                          {'groups_reading_depth_copy_per_frame': round(n_depth / self.nf, 1),
                           'note': 'Inutil com render targets diretos: o passe intermedio nao toca na imagem da profundidade.',
                           'dbz3_result': 'fins de passe 37 -> 28/f; Adreno 650 56 -> 59-60 fps'})

    def _pattern_c(self):
        occ, saved, est, items, ev = 0, 0, 0.0, [], []
        restore_ps = set()
        for fr in self.frames:
            evs = fr.events
            color_res = {}  # dest -> (indice, resolve)
            for i, e in enumerate(evs):
                if e.kind == 'resolve' and not e.is_depth:
                    color_res[e.dest] = (i, e)
                if e.kind != 'draw' or not e.opaque or e.count > 6:
                    continue
                ri = rect_info(e)
                if not ri or not ri['identity']:
                    continue
                sh = self.cap.shaders.get(e.ps)
                if sh is not None and sh.n_tfetch != 1:
                    continue  # nao e uma copia simples (ex. FXAA le o ecra e escreve no mesmo alvo)
                src = next(((color_res[t.addr], t) for t in e.tex if t.addr in color_res), None)
                if not src:
                    continue
                (ri0, r), _t = src
                if (r.rt.cbase, r.rt.pitch, r.rt.msaa) != (e.rt.cbase, e.rt.pitch, e.rt.msaa):
                    continue
                between = [x for x in evs[ri0 + 1:i] if x.kind == 'draw']
                if any(x.rt == e.rt for x in between):
                    continue  # o alvo foi desenhado entretanto: e composicao, nao restauro
                other = sorted({x.rt.short() for x in between})
                occ += 1
                s = _removal_saving(evs, i, i, e.rt)
                saved += s
                est += s * _pass_cost(e.rt, self.pass_ms, _height(e))
                items.append(e)
                restore_ps.add(e.ps)
                self.restore_draws.add(e.n)
                self.tags[e.n].add('C')
                if len(ev) < 6:
                    ev.append('frame %d draw %d: VS %s PS %s copia %08X (resolve no draw %s) de volta para %s; '
                              'pelo meio: %s' % (fr.index, e.n, hx(e.vs), hx(e.ps), r.dest, r.n, e.rt.short(),
                                                 ', '.join(other) or 'nada'))
        if occ:
            lookalikes = 0
            for fr in self.frames:
                for d in fr.draws:
                    if d.ps in restore_ps and d.n not in self.restore_draws:
                        lookalikes += 1
            self._finding('C_identity_restore', 'Copia da cor + restauro identidade',
                          occ, saved, est, self._tms(items), 'alta', ev,
                          {'restore_ps': sorted(hx(p) for p in restore_ps),
                           'same_ps_non_restore_draws_per_frame': round(lookalikes / self.nf, 1),
                           'warning': 'O mesmo PS desenha outros quads (brilho, efeitos dos especiais) com vertices '
                                      'transformados: o interruptor tem de verificar os vertices, nao so o hash.'})

    def _pattern_d(self):
        flat = []
        for fr in self.frames:
            for i, e in enumerate(fr.events):
                flat.append((fr.index, e))
        counted_frames = {fr.index for fr in self.frames}
        unread, restore_only, unseen = [], [], []
        for k, (fi, r) in enumerate(flat):
            if r.kind != 'resolve':
                continue
            readers, overwritten = [], None
            for fj, e in flat[k + 1:]:
                if e.kind == 'resolve' and e.dest == r.dest:
                    overwritten = fj
                    break
                if e.kind == 'draw' and any(t.addr == r.dest for t in e.tex):
                    readers.append(e)
                elif e.kind == 'swap' and e.fb == r.dest:
                    readers.append(e)
            self.readers[r.n] = [x.n if x.kind == 'draw' else 'swap' for x in readers]
            if fi not in counted_frames:
                continue
            real = [x for x in readers if not (x.kind == 'draw' and x.n in self.restore_draws)]
            if not readers and overwritten is not None:
                unread.append((fi, r, overwritten))
                self.tags[r.n].add('D')
            elif readers and not real:
                restore_only.append((fi, r, readers))
                self.tags[r.n].add('D*')
            elif not readers:
                unseen.append((fi, r))
        for fid, title, lst, conf in (
                ('D_unread_resolve', 'Resolves sobrescritos sem leitor', unread, 'alta'),
                ('D_restore_only_resolve', 'Resolves lidos so por restauros (B/C)', restore_only, 'alta')):
            if not lst:
                continue
            est = sum(_pass_cost(r.rt, self.pass_ms, r.h or 720) for _f, r, _x in lst)
            ev = []
            for fi, r, x in lst[:6]:
                extra = ('sobrescrito no frame %d' % x) if isinstance(x, int) else \
                    ('leitores: draws %s' % ','.join(str(d.n) for d in x if d.kind == 'draw'))
                ev.append('frame %d resolve (draw %s) %s %dx%d -> %08X, %s' % (fi, r.n, r.src_name, r.w, r.h, r.dest, extra))
            self._finding(fid, title, len(lst), len(lst), est, self._tms([r for _f, r, _x in lst]), conf, ev,
                          switch_key='D_unread_resolve')
        if unseen:
            self._finding('D_no_reader_in_capture', 'Resolves sem leitor dentro da captura (pode ser lido pelo CPU ou mais tarde)',
                          len(unseen), 0, 0.0, None, 'baixa',
                          ['frame %d resolve (draw %s) %s %dx%d -> %08X' % (fi, r.n, r.src_name, r.w, r.h, r.dest)
                           for fi, r in unseen[:6]], switch_key='none')

    def _resolve_cost(self):
        rs = [r for fr in self.frames for r in fr.resolves]
        if not rs:
            return
        est = sum(_pass_cost(r.rt, self.pass_ms, r.h or 720) for r in rs)
        big = sum(1 for r in rs if r.w * r.h >= FULL_AREA // 2)
        self._finding('resolve_cost', 'Custo base dos resolves (cada um fecha o passe e passa por compute no Xenia)',
                      len(rs), 0, est * 0.25, self._tms(rs), 'media',
                      ['%.1f resolves/frame, %.1f deles >= meio ecra' % (len(rs) / self.nf, big / self.nf)],
                      {'note': 'Estimativa: 1/4 do custo de um fim de passe por resolve (o resto so desaparece '
                               'eliminando o resolve: ver D/C). No Adreno 650 com dbz3_resolve_debug os ~8 ms de '
                               '"resolve" ficaram: o custo e a quebra de passe, nao o compute.'})

    def _fullscreen_and_effects(self):
        heavy, heavy_items = Counter(), []
        fx = defaultdict(list)
        post = []
        chain = None
        for fr in self.frames:
            resolved = {}
            sizes = []
            for e in fr.events:
                if e.kind == 'resolve':
                    resolved[e.dest] = e
                    if not e.is_depth:
                        sizes.append((e.w, e.h, e.n))
                    continue
                if e.kind != 'draw':
                    continue
                eff = self.prof['_effects'].get(e.ps)
                if eff:
                    fx[eff].append(e)
                    self.tags[e.n].add('fx:' + eff)
                ri = rect_info(e)
                if not (ri and ri['full']) or e.n in self.restore_draws:
                    continue
                sh = self.cap.shaders.get(e.ps)
                if sh and sh.n_tfetch >= 4:
                    heavy[e.ps] += 1
                    heavy_items.append(e)
                srcs = [resolved[t.addr] for t in e.tex if t.addr in resolved]
                if srcs:
                    post.append((fr.index, e, srcs))
            # cadeia de brilho: resolves de cor abaixo do tamanho do ecra, a descer de tamanho
            screen_w = fr.events[-1].w if fr.events[-1].kind == 'swap' else 1280
            cur, best = [], []
            screen_h = fr.events[-1].h if fr.events[-1].kind == 'swap' else 720
            aspect = screen_w / float(screen_h or 1)
            for w, h, n in sizes:
                if w >= screen_w or not h or abs((w / float(h)) / aspect - 1) > 0.15:
                    continue  # so copias reduzidas com a proporcao do ecra
                if cur and w == cur[-1][0]:
                    continue
                if cur and w < cur[-1][0]:
                    cur.append((w, h, n))
                else:
                    cur = [(w, h, n)]
                if len(cur) > len(best):
                    best = list(cur)
            if fr is self.frames[0] and len(best) >= 2:
                chain = best
        if heavy:
            ev = ['PS %s: %.1f draws de ecra inteiro/frame, %d tfetch' % (
                hx(h), c / self.nf, self.cap.shaders[h].n_tfetch) for h, c in sorted(heavy.items(), key=lambda kv: (-kv[1], kv[0]))]
            self._finding('heavy_fullscreen_shaders', 'Passes de ecra inteiro com muitas leituras de textura',
                          len(heavy_items), 0, 0.0, self._tms(heavy_items), 'media', ev,
                          {'note': 'Cada tfetch traduzido pelo Xenia leva ramos por pixel (sinal, gamma) e gradientes '
                                   'explicitos; especializar (0035) baixou o desenho de ~14 para ~9 ms no Adreno 650.'})
        for eff, ds in sorted(fx.items()):
            self._finding('fx_' + eff, 'Efeito de ecra conhecido: %s' % eff, len(ds), 0, 0.0, self._tms(ds), 'alta',
                          ['PS %s em %d draws/frame' % (hx(p), c / self.nf)
                           for p, c in sorted(Counter(d.ps for d in ds).items())],
                          {'note': 'Desligar perde qualidade visual: so como opcao para GPUs fracos.'})
        if chain and 'bloom' not in fx:
            self._finding('fx_bloom', 'Provavel cadeia de brilho (resolves de cor a descer de tamanho)', len(chain), 0,
                          0.0, None, 'media', [' -> '.join('%dx%d' % (w, h) for w, h, _n in chain)])
        self.post = post
        self.chain = chain

    # ------------------------------------------------------------------
    def suggestions(self):
        out, seen = [], set()
        sw = self.prof['switches']
        for f in self.findings:
            key = f['switch_key']
            if key in seen or key == 'none':
                continue
            seen.add(key)
            out.append({'finding': f['id'], 'title': f['title'], 'est_ms_per_frame': f['est_ms_per_frame'],
                        'pass_breaks_saved_per_frame': f['pass_breaks_saved_per_frame'],
                        'timing_ms_per_frame': f['timing_ms_per_frame'],
                        'switches': sw.get(key, [])})
        return out

    def to_dict(self):
        post = [{'frame': fi, 'draw': d.n, 'ps': hx(d.ps), 'rt': d.rt.short(), 'opaque': d.opaque,
                 'effect': self.prof['_effects'].get(d.ps),
                 'reads': ['%dx%d %s@%08X' % (r.w, r.h, r.src_name, r.dest) for r in srcs], 'ms': d.ms}
                for fi, d, srcs in self.post if fi == self.frames[0].index]
        return {
            'tool': 'optxbox', 'schema': 1,
            'capture': {'path': self.cap.path, 'frames': [f.index for f in self.frames], 'texts': self.cap.texts,
                        'timing': self.cap.timing is not None},
            'profile': self.prof['game'],
            'cost_model': {'device': self.dev_key, 'pass_break_ms_1280x720': self.pass_ms, 'source': self.dev_note},
            'stats': self.stats,
            'findings': self.findings,
            'postprocess_candidates': post,
            'bloom_chain': ['%dx%d' % (w, h) for w, h, _n in (self.chain or [])],
            'suggestions': self.suggestions(),
        }


def analyze(cap, prof, device=None):
    return Analysis(cap, prof, device).run()
