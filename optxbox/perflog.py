"""Leitura das linhas de desempenho do log do runtime (contrato de instrumentacao, ver README).

Linhas reconhecidas (prefixo "dbz3: " por omissao; --prefix muda):
  perf fps=.. frames=.. max_frame_ms=.. cp_wait=..ms/f gpu_ms avg=.. max=.. >16.7=N >20=N
       | outros=..ms desenho=..ms/Np transfer=..ms/Np resolve=..ms/Np texturas=..ms/Np swap=..ms/Np draws=N
       | pior: ... | resolves=R/f (X Mpx, atalho=.., sem_memoria=..) WxH:n ... | cargas=...
  fins de passe N/f | <causa>:<linha> X/f | ...
  perfil por draw: N draws, X ms (custo fixo por passe Y ms) | PS <hash> Xms/Nd | ...
  rt_direct: N resolves eliminados, M restauros ignorados (F frames)
  Vulkan device '<nome>': API ...        (linha do SDK, da o nome do GPU)
"""
from __future__ import annotations

import math
import re

TS = re.compile(r'^\[(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d(?:\.\d+)?)\]')
CAT = re.compile(r'(\w+)=([\d.]+)ms/(\d+)p')
NUM = lambda name: re.compile(r'\b' + re.escape(name) + r'=([\d.]+)')
CATEGORIES = ('outros', 'desenho', 'transfer', 'resolve', 'texturas', 'swap')


def _f(rx, s, default=None):
    m = rx.search(s)
    return float(m.group(1)) if m else default


R_FPS, R_FRAMES, R_MAXF, R_DRAWS = NUM('fps'), NUM('frames'), NUM('max_frame_ms'), NUM('draws')
R_CPW = re.compile(r'cp_wait=([\d.]+)ms/f')
R_GPU = re.compile(r'gpu_ms avg=([\d.]+) max=([\d.]+)(?: >16\.7=(\d+) >20=(\d+))?')
R_RES = re.compile(r'resolves=([\d.]+)/f(?: \(([\d.]+) Mpx(?:, atalho=([\d.]+))?(?:, sem_memoria=([\d.]+))?\))?([^|]*)')
R_SIZE = re.compile(r'(\d+x\d+):([\d.]+)')
R_PASS = re.compile(r'fins de passe ([\d.]+)/f(.*)$')
R_CAUSE = re.compile(r'\|\s*(.+?):(\d+) ([\d.]+)/f')
R_PROF = re.compile(r'perfil por draw: (\d+) draws, ([\d.]+) ms \(custo fixo por passe ([\d.]+) ms\)(.*)$')
R_PROF_PS = re.compile(r'PS ([0-9A-Fa-f]{16}) ([\d.]+)ms/(\d+)d')
R_RTD = re.compile(r'rt_direct: (\d+) resolves eliminados, (\d+) restauros ignorados(?: \((\d+) frames\))?')
R_DEV = re.compile(r"Vulkan device '([^']+)': API ([\d.]+)")


def parse(path, prefix='dbz3: '):
    out = {'path': path, 'device': None, 'vulkan_api': None, 'windows': [], 'pass_ends': [],
           'per_draw': [], 'rt_direct': []}
    last_draws = None
    with open(path, errors='replace') as f:
        for line in f:
            m = TS.match(line)
            ts = m.group(1) if m else None
            if out['device'] is None:
                d = R_DEV.search(line)
                if d:
                    out['device'], out['vulkan_api'] = d.group(1), d.group(2)
                    continue
            k = line.find(prefix)
            if k < 0:
                continue
            body = line[k + len(prefix):].rstrip('\n')
            if body.startswith('perf '):
                w = {'ts': ts, 'fps': _f(R_FPS, body), 'frames': _f(R_FRAMES, body),
                     'max_frame_ms': _f(R_MAXF, body), 'cp_wait_ms': _f(R_CPW, body)}
                g = R_GPU.search(body)
                if g:
                    w['gpu_ms'] = float(g.group(1))
                    w['gpu_max_ms'] = float(g.group(2))
                    w['over_16_7'] = int(g.group(3)) if g.group(3) else None
                    w['over_20'] = int(g.group(4)) if g.group(4) else None
                else:
                    w['gpu_ms'] = None
                head = body.split('| pior:')[0]
                for name, ms, npass in CAT.findall(head):
                    w[name + '_ms'] = float(ms)
                    w[name + '_passes'] = int(npass)
                w['draws'] = _f(R_DRAWS, head)
                r = R_RES.search(body)
                if r:
                    w['resolves'] = float(r.group(1))
                    w['resolve_mpx'] = float(r.group(2)) if r.group(2) else None
                    w['resolve_shortcut'] = float(r.group(3)) if r.group(3) else None
                    w['resolve_sizes'] = {s: float(n) for s, n in R_SIZE.findall(r.group(5) or '')}
                if w['draws'] is not None:
                    last_draws = w['draws']
                out['windows'].append(w)
            elif body.startswith('fins de passe'):
                p = R_PASS.search(body)
                if p:
                    causes = {}
                    for name, src_line, val in R_CAUSE.findall(p.group(2)):
                        name = name.strip() if src_line == '0' else '%s:%s' % (name.strip(), src_line)
                        causes[name] = causes.get(name, 0.0) + float(val)
                    out['pass_ends'].append({'ts': ts, 'total': float(p.group(1)), 'causes': causes,
                                             'draws': last_draws})
            elif body.startswith('perfil por draw:'):
                p = R_PROF.search(body)
                if p:
                    out['per_draw'].append({'ts': ts, 'draws': int(p.group(1)), 'total_ms': float(p.group(2)),
                                            'fixed_ms': float(p.group(3)),
                                            'ps': [{'ps': h.upper(), 'ms': float(ms), 'draws': int(n)}
                                                   for h, ms, n in R_PROF_PS.findall(p.group(4))]})
            elif body.startswith('rt_direct:'):
                p = R_RTD.search(body)
                if p:
                    out['rt_direct'].append({'ts': ts, 'resolves_elided': int(p.group(1)),
                                             'restores_skipped': int(p.group(2)),
                                             'frames': int(p.group(3)) if p.group(3) else None})
    return out


def _stats(vals):
    vals = sorted(v for v in vals if v is not None)
    if not vals:
        return None
    n = len(vals)

    def pct(p):
        i = min(n - 1, max(0, int(math.ceil(p / 100.0 * n)) - 1))
        return vals[i]
    return {'n': n, 'avg': round(sum(vals) / n, 2), 'p50': round(pct(50), 2), 'p95': round(pct(95), 2),
            'min': round(vals[0], 2), 'max': round(vals[-1], 2)}


def _low(vals):
    """Para fps o que interessa e a cauda de baixo: p5."""
    vals = sorted(v for v in vals if v is not None)
    if not vals:
        return None
    return round(vals[max(0, int(math.ceil(0.05 * len(vals))) - 1)], 2)


def summarize(log, min_draws=None, max_draws=None, skip=0):
    """Resumo de um log. min_draws/max_draws filtram janelas por draws/frame (ex. so lutas)."""
    def keep(draws):
        if draws is None:
            return min_draws is None and max_draws is None
        return (min_draws is None or draws >= min_draws) and (max_draws is None or draws <= max_draws)

    ws = [w for w in log['windows'][skip:] if w.get('gpu_ms') is not None and keep(w.get('draws'))]
    s = {'path': log['path'], 'device': log['device'], 'vulkan_api': log['vulkan_api'],
         'windows': len(ws), 'windows_total': len(log['windows']),
         'filter': {'min_draws': min_draws, 'max_draws': max_draws, 'skip': skip}}
    s['fps'] = _stats([w['fps'] for w in ws])
    if s['fps']:
        s['fps']['p5'] = _low([w['fps'] for w in ws])
    s['gpu_ms'] = _stats([w['gpu_ms'] for w in ws])
    s['gpu_max_ms'] = _stats([w.get('gpu_max_ms') for w in ws])
    s['draws'] = _stats([w.get('draws') for w in ws])
    s['resolves'] = _stats([w.get('resolves') for w in ws])
    s['categories'] = {}
    for c in CATEGORIES:
        st = _stats([w.get(c + '_ms') for w in ws])
        if st:
            st['passes_avg'] = round(sum(w.get(c + '_passes', 0) for w in ws) / max(1, len(ws)), 1)
            s['categories'][c] = st
    sizes = {}
    for w in ws:
        for k, v in (w.get('resolve_sizes') or {}).items():
            sizes[k] = sizes.get(k, 0.0) + v
    s['resolve_sizes'] = {k: round(v / max(1, len(ws)), 1) for k, v in sorted(sizes.items(), key=lambda kv: -kv[1])}
    pe = [p for p in log['pass_ends'] if keep(p.get('draws'))]
    s['pass_ends'] = _stats([p['total'] for p in pe])
    causes = {}
    for p in pe:
        for k, v in p['causes'].items():
            causes[k] = causes.get(k, 0.0) + v
    s['pass_end_causes'] = {k: round(v / max(1, len(pe)), 1)
                            for k, v in sorted(causes.items(), key=lambda kv: (-kv[1], kv[0]))}
    s['per_draw'] = log['per_draw'][-1] if log['per_draw'] else None
    if log['rt_direct']:
        last = log['rt_direct'][-1]
        fr = last['frames'] or 600
        s['rt_direct'] = {'resolves_elided_per_frame': round(last['resolves_elided'] / fr, 2),
                          'restores_skipped_per_frame': round(last['restores_skipped'] / fr, 2), 'raw': last}
    else:
        s['rt_direct'] = None
    return s


def compare(a, b):
    """Diferencas B - A das metricas principais (avg)."""
    rows = []

    def add(name, sa, sb, key='avg', lower_is_better=True):
        va = sa.get(key) if sa else None
        vb = sb.get(key) if sb else None
        if (va is None and vb is None) or (not va and not vb):
            return
        d = round(vb - va, 2) if va is not None and vb is not None else None
        pct = round(100.0 * d / va, 1) if d is not None and va else None
        better = None if d is None or d == 0 or lower_is_better is None else ((d < 0) == lower_is_better)
        rows.append({'metric': name, 'a': va, 'b': vb, 'delta': d, 'pct': pct, 'better': better})

    add('fps avg', a['fps'], b['fps'], lower_is_better=False)
    add('fps p5', a['fps'], b['fps'], key='p5', lower_is_better=False)
    add('gpu_ms avg', a['gpu_ms'], b['gpu_ms'])
    add('gpu_ms p95', a['gpu_ms'], b['gpu_ms'], key='p95')
    for c in CATEGORIES:
        add(c + ' ms', a['categories'].get(c), b['categories'].get(c))
        add(c + ' passes', a['categories'].get(c), b['categories'].get(c), key='passes_avg')
    add('draws/f', a['draws'], b['draws'], lower_is_better=None)
    add('resolves/f', a['resolves'], b['resolves'])
    add('fins de passe/f', a['pass_ends'], b['pass_ends'])
    causes = sorted(set(a['pass_end_causes']) | set(b['pass_end_causes']))
    for c in causes:
        add('  ' + c, {'avg': a['pass_end_causes'].get(c, 0.0)}, {'avg': b['pass_end_causes'].get(c, 0.0)})
    return {'a': {'path': a['path'], 'device': a['device'], 'windows': a['windows']},
            'b': {'path': b['path'], 'device': b['device'], 'windows': b['windows']}, 'rows': rows}
