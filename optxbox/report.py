"""Relatorios em Markdown (para ler / colar numa conversa) e estruturas JSON."""
from __future__ import annotations

from .patterns import hx, passes, rect_info


def _ms(v):
    return '-' if v is None else '%.2f' % v


def _sc(s):
    return '%d,%d-%d,%d' % s


# ---------------------------------------------------------------------------
# timeline
# ---------------------------------------------------------------------------
def timeline_data(cap, an, frame=None, with_draws=False):
    frames = [f for f in cap.frames if frame is None or f.index == frame]
    out = []
    for fr in frames:
        items = []
        pi = 0
        cur = None
        for e in fr.events:
            if e.kind == 'draw':
                if cur is None or cur['rt'] != e.rt.describe():
                    pi += 1
                    cur = {'type': 'pass', 'index': pi, 'rt': e.rt.describe(), 'rt_short': e.rt.short(),
                           'scissor': _sc(e.scissor), 'draws': 0, 'first_draw': e.n, 'ms': None,
                           'vs': set(), 'ps': set(), 'tex': set(), 'tags': set(), 'list': []}
                    items.append(cur)
                cur['draws'] += 1
                cur['vs'].add(e.vs)
                cur['ps'].add(e.ps)
                cur['tex'].update((t.addr, t.w, t.h) for t in e.tex)
                cur['tags'].update(an.tags.get(e.n, ()))
                if e.ms is not None:
                    cur['ms'] = (cur['ms'] or 0.0) + e.ms
                if with_draws:
                    ri = rect_info(e)
                    cur['list'].append({
                        'draw': e.n, 'prim': e.prim_name, 'count': e.count, 'indexed': bool(e.ib),
                        'vs': hx(e.vs), 'ps': hx(e.ps), 'opaque': e.opaque, 'mode': e.mode,
                        'tex': ['%dx%d %s@%08X' % (t.w, t.h, t.fmt, t.addr) for t in e.tex],
                        'rect': None if ri is None else ('identity' if ri['identity'] else
                                                         'fullscreen' if ri['full'] else 'other'),
                        'ms': e.ms, 'tags': sorted(an.tags.get(e.n, ()))})
            else:
                cur = None
                if e.kind == 'resolve':
                    items.append({'type': 'resolve', 'draw': e.n, 'src': e.src_name, 'w': e.w, 'h': e.h,
                                  'dest': '%08X' % e.dest, 'fmt': e.fmt, 'pitch': e.pitch,
                                  'clear': bool(e.clear_color or e.clear_depth), 'from': e.rt.short(),
                                  'readers': an.readers.get(e.n, []), 'ms': e.ms,
                                  'tags': sorted(an.tags.get(e.n, ()))})
                else:
                    items.append({'type': 'swap', 'fb': '%08X' % e.fb, 'w': e.w, 'h': e.h})
        for it in items:
            if it['type'] == 'pass':
                it['vs'], it['ps'], it['tex'] = len(it['vs']), len(it['ps']), len(it['tex'])
                it['tags'] = sorted(it['tags'])
                if not with_draws:
                    del it['list']
        ps_list = passes(fr)
        out.append({'frame': fr.index, 'draws': len(fr.draws), 'resolves': len(fr.resolves),
                    'passes_min': len(ps_list),
                    'rt_switches': sum(1 for a, b in zip(ps_list, ps_list[1:]) if a['rt'] != b['rt']),
                    'items': items})
    return {'tool': 'optxbox', 'schema': 1, 'capture': cap.path, 'texts': cap.texts,
            'timing': cap.timing is not None, 'shaders': len(cap.shaders),
            'memory_mb': round(cap.memory.total / 1e6, 1), 'frames': out}


def _readers(lst):
    if not lst:
        return 'nenhum'
    s = ','.join(str(x) for x in lst[:6])
    return s + ('…(+%d)' % (len(lst) - 6) if len(lst) > 6 else '')


def timeline_md(data):
    L = ['# Linha do tempo: %s' % data['capture'], '',
         '%d shaders, %.1f MB de memoria capturada, tempo por draw: %s. %s' % (
             data['shaders'], data['memory_mb'], 'sim' if data['timing'] else 'nao', ' '.join(data['texts'])), '',
         'Legenda: `P` passe (draws seguidos no mesmo RT), `R` resolve, `S` swap. Etiquetas: A/B/C/D padroes '
         '(docs/en/PATTERNS.md, docs/pt-BR/PADROES.md), D* = resolve lido so por restauros, fx:* efeito conhecido. ms = tempo por draw da '
         'captura (cada draw no seu passe: inflacionado, serve para comparar).', '']
    for fr in data['frames']:
        L.append('## Frame %d — %d draws, %d resolves, %d passes (minimo), %d trocas de RT' % (
            fr['frame'], fr['draws'], fr['resolves'], fr['passes_min'], fr['rt_switches']))
        L.append('')
        L.append('```text')
        for it in fr['items']:
            if it['type'] == 'pass':
                tags = (' [%s]' % ' '.join(it['tags'])) if it['tags'] else ''
                L.append('P%-3d %-24s %4d draws  vs=%d ps=%d tex=%d  scissor %s  ms %s  @draw %d%s' % (
                    it['index'], it['rt_short'], it['draws'], it['vs'], it['ps'], it['tex'], it['scissor'],
                    _ms(it['ms']), it['first_draw'], tags))
                for d in it.get('list', []):
                    L.append('       draw %-4d %-9s n=%-5d%s vs=%s ps=%s %s%s%s ms %s%s' % (
                        d['draw'], d['prim'], d['count'], ' idx' if d['indexed'] else '    ', d['vs'], d['ps'],
                        'opaco' if d['opaque'] else 'blend',
                        (' rect=' + d['rect']) if d['rect'] else '',
                        (' tex=' + ','.join(d['tex'])) if d['tex'] else '', _ms(d['ms']),
                        (' [%s]' % ' '.join(d['tags'])) if d['tags'] else ''))
            elif it['type'] == 'resolve':
                tags = (' [%s]' % ' '.join(it['tags'])) if it['tags'] else ''
                L.append(' R   %-6s %4dx%-4d -> %s %-8s de %s%s  leitores: %s%s' % (
                    it['src'], it['w'], it['h'], it['dest'], it['fmt'], it['from'],
                    ' +clear' if it['clear'] else '', _readers(it['readers']), tags))
            else:
                L.append(' S   swap frontbuffer=%s %dx%d' % (it['fb'], it['w'], it['h']))
        L.append('```')
        L.append('')
    return '\n'.join(L)


# ---------------------------------------------------------------------------
# analyze
# ---------------------------------------------------------------------------
def analysis_md(a, top=12):
    st = a['stats']
    cm = a['cost_model']
    L = ['# optxbox analyze: %s' % a['capture']['path'], '',
         'Frames %s | perfil: %s | custo de um fim de passe a 1280x720: %.2f ms (%s: %s) | tempo por draw: %s' % (
             ','.join(str(f) for f in a['capture']['frames']), a['profile'], cm['pass_break_ms_1280x720'],
             cm['device'], cm['source'], 'sim' if a['capture']['timing'] else 'nao'), '',
         '## Resumo por frame', '',
         '| draws | resolves | passes (min) | trocas de RT | configs de RT | draws de ecra inteiro |',
         '|---:|---:|---:|---:|---:|---:|',
         '| %s | %s | %s | %s | %s | %s |' % (st['avg']['draws'], st['avg']['resolves'], st['avg']['passes_min'],
                                           st['avg']['rt_switches'], st['avg']['rt_configs'],
                                           st['fullscreen_draws_per_frame']), '',
         '## O que tentar (ordenado por ms estimados)', '',
         '| # | achado | ms/f est. | passes/f poupados | ms/f captura | interruptores |',
         '|---:|---|---:|---:|---:|---|']
    for i, s in enumerate(a['suggestions'], 1):
        sw = ', '.join(('`%s = %s`%s' % (e['cvar'], e['value'], ' (opcional)' if e.get('optional') else ''))
                       for e in s['switches']) or '—'
        L.append('| %d | %s (`%s`) | %.2f | %.2f | %s | %s |' % (
            i, s['title'], s['finding'], s['est_ms_per_frame'], s['pass_breaks_saved_per_frame'],
            _ms(s['timing_ms_per_frame']), sw))
    L += ['', 'ms est. = fins de passe poupados × custo por fim de passe (escala com a area do alvo); os achados nao '
          'somam (removem por vezes os mesmos passes). ms captura = soma do tempo por draw (inflacionado).', '',
          '## Achados', '']
    for f in a['findings']:
        L.append('### %s — %s' % (f['id'], f['title']))
        L.append('')
        L.append('%.2f ocorrencias/frame, %.2f fins de passe poupados/frame, ~%.2f ms/frame estimados, '
                 'tempo na captura %s ms/frame, confianca %s.' % (
                     f['occurrences_per_frame'], f['pass_breaks_saved_per_frame'], f['est_ms_per_frame'],
                     _ms(f['timing_ms_per_frame']), f['confidence']))
        L.append('')
        for e in f['evidence']:
            L.append('- %s' % e)
        for k, v in sorted(f['details'].items()):
            L.append('- _%s_: %s' % (k, ', '.join(v) if isinstance(v, list) else v))
        L.append('')
    L += ['## Resolves por tamanho (por frame)', '', '| tamanho | por frame |', '|---|---:|']
    L += ['| %s | %s |' % (r['size'], r['per_frame']) for r in st['resolves_by_size']]
    if a['bloom_chain']:
        L += ['', 'Cadeia de resolves a descer de tamanho (provavel brilho): %s' % ' -> '.join(a['bloom_chain'])]
    L += ['', '## Pixel shaders (top %d por draws)' % top, '',
          '| PS | draws/f | ms/f (captura) | tfetch | efeito |', '|---|---:|---:|---:|---|']
    for s in st['pixel_shaders'][:top]:
        L.append('| %s | %s | %s | %s | %s |' % (s['ps'], s['draws_per_frame'], _ms(s['ms_per_frame']),
                                                s['tfetch'] if s['tfetch'] is not None else '?', s['effect'] or ''))
    if a['postprocess_candidates']:
        L += ['', '## Candidatos a pos-processamento (frame %d)' % a['capture']['frames'][0], '',
              'Draws de ecra inteiro que leem texturas resolvidas neste frame (restauros excluidos).', '',
              '| draw | PS | RT | opaco | le | efeito | ms |', '|---:|---|---|---|---|---|---:|']
        for p in a['postprocess_candidates']:
            L.append('| %d | %s | %s | %s | %s | %s | %s |' % (p['draw'], p['ps'], p['rt'], 'sim' if p['opaque'] else 'nao',
                                                              ', '.join(p['reads']), p['effect'] or '', _ms(p['ms'])))
    L += ['', '## Configuracoes de RT', '', '| RT | draws/f |', '|---|---:|']
    L += ['| %s | %s |' % (r['rt'], r['draws_per_frame']) for r in st['rt_configs']]
    return '\n'.join(L) + '\n'


# ---------------------------------------------------------------------------
# perf / compare
# ---------------------------------------------------------------------------
def _st(s, key='avg'):
    return '-' if not s or s.get(key) is None else '%s' % s[key]


def perf_md(s):
    f = s['filter']
    flt = ', '.join('%s=%s' % (k, v) for k, v in f.items() if v)
    L = ['# optxbox perf: %s' % s['path'], '',
         'GPU: %s (Vulkan %s) | janelas de 5 s com gpu_ms: %d de %d%s' % (
             s['device'] or '?', s['vulkan_api'] or '?', s['windows'], s['windows_total'],
             (' | filtro: ' + flt) if flt else ''), '',
         '| metrica | avg | p50 | p95 | min | max |', '|---|---:|---:|---:|---:|---:|']

    def row(name, st, extra=''):
        if st:
            L.append('| %s | %s | %s | %s | %s | %s |%s' % (name, st['avg'], st['p50'], st['p95'], st['min'], st['max'], extra))
    row('fps', s['fps'])
    row('gpu ms/frame', s['gpu_ms'])
    row('gpu ms/frame (pior da janela)', s['gpu_max_ms'])
    row('draws/frame', s['draws'])
    row('resolves/frame', s['resolves'])
    row('fins de passe/frame', s['pass_ends'])
    if s['fps']:
        L += ['', 'fps p5 (cauda de baixo): %s' % s['fps']['p5']]
    L += ['', '## Categorias de GPU (ms/frame)', '', '| categoria | avg | p95 | max | passes/f |', '|---|---:|---:|---:|---:|']
    for c, st in s['categories'].items():
        L.append('| %s | %s | %s | %s | %s |' % (c, st['avg'], st['p95'], st['max'], st['passes_avg']))
    if s['pass_end_causes']:
        L += ['', '## Causas de fim de passe (por frame)', '', '| causa | /frame |', '|---|---:|']
        L += ['| %s | %s |' % (k, v) for k, v in s['pass_end_causes'].items()]
    if s['resolve_sizes']:
        L += ['', 'Resolves por tamanho (/frame): ' + ', '.join('%s %s' % kv for kv in s['resolve_sizes'].items())]
    if s['rt_direct']:
        r = s['rt_direct']
        L += ['', 'rt_direct: %.2f resolves eliminados/f, %.2f restauros ignorados/f (ultima linha)' % (
            r['resolves_elided_per_frame'], r['restores_skipped_per_frame'])]
    if s['per_draw']:
        p = s['per_draw']
        L += ['', 'Perfil por draw (ultima captura): %d draws, %.1f ms, custo fixo por passe %.3f ms; top PS: %s' % (
            p['draws'], p['total_ms'], p['fixed_ms'],
            ', '.join('%s %.2fms/%dd' % (x['ps'], x['ms'], x['draws']) for x in p['ps'][:5]))]
    return '\n'.join(L) + '\n'


def compare_md(c):
    L = ['# optxbox compare', '',
         '- A: %s (%s, %d janelas)' % (c['a']['path'], c['a']['device'] or '?', c['a']['windows']),
         '- B: %s (%s, %d janelas)' % (c['b']['path'], c['b']['device'] or '?', c['b']['windows']), '',
         '| metrica | A | B | B-A | % | |', '|---|---:|---:|---:|---:|---|']
    for r in c['rows']:
        mark = '' if r['better'] is None else ('melhor' if r['better'] else 'pior')
        L.append('| %s | %s | %s | %s | %s | %s |' % (r['metric'], _v(r['a']), _v(r['b']), _v(r['delta']),
                                                     _v(r['pct']), mark))
    return '\n'.join(L) + '\n'


def _v(x):
    return '-' if x is None else x
