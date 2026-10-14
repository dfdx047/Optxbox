"""`optxbox report`: resumo curto de um ou mais zips de logs exportados pelo app.

Pensado para colar numa conversa em vez de anexar os zips: aparelho, driver, cvars, desempenho
(lutas e menus separados), causas dos fins de passe, avisos/erros unicos, linhas raras do runtime
e, se o zip tiver uma captura .dfc, os achados da analise de padroes.

Layout esperado do zip (o "Exportar logs" do DBZ3-Android; outros ports podem copiar):
  aparelho.txt                 modelo, Android, SoC, driver ativo
  cvars.txt                    overrides manuais (opcional)
  logs/<app>_last.log          log da sessao (linhas "<prefixo>perf ...", "fins de passe", ...)
  logs/capture/*.dfc           capturas (opcional) + *.dfc.timing.txt
  logcat.txt                   (opcional) so para erros do driver
"""
from __future__ import annotations

import glob
import os
import re
import shutil
import tempfile
import zipfile

from . import perflog, profile
from .dfc import Capture
from .patterns import Analysis

ERR_RX = re.compile(r'(error|erro\b|falh|fatal|VK_ERROR|device lost|crash|abort|assert|exception)', re.I)
NOISE_RX = re.compile(r'(error_count=0|errors? = 0|mali_gralloc|gralloc4|no error)', re.I)
TS_RX = re.compile(r'^\[[^\]]*\]\s*(\[[^\]]*\]\s*)*')
NUM_RX = re.compile(r'0x[0-9a-fA-F]+|\b[0-9a-fA-F]{8,}\b|\d+(\.\d+)?')


def _norm(line):
    """Linha sem carimbo de tempo e com numeros trocados por #, para agrupar repeticoes."""
    s = TS_RX.sub('', line.strip())
    return NUM_RX.sub('#', s)[:220]


class Bundle:
    def __init__(self, path, prefix='dbz3: '):
        self.src = path
        self.prefix = prefix
        self._tmp = None
        if os.path.isdir(path):
            self.root = path
        else:
            self._tmp = tempfile.mkdtemp(prefix='optxbox-')
            with zipfile.ZipFile(path) as z:
                for m in z.infolist():
                    name = os.path.normpath(m.filename)
                    if name.startswith('..') or os.path.isabs(name):
                        continue
                    z.extract(m, self._tmp)
            self.root = self._tmp

    def close(self):
        if self._tmp:
            shutil.rmtree(self._tmp, ignore_errors=True)

    def find(self, pattern):
        return sorted(glob.glob(os.path.join(self.root, '**', pattern), recursive=True))

    def text(self, name, limit=None):
        hits = self.find(name)
        if not hits:
            return None
        with open(hits[0], errors='replace') as f:
            data = f.read()
        return data if limit is None else data[:limit]

    def log_path(self):
        logs = [p for p in self.find('*_last.log')] or [p for p in self.find('*.log')
                                                        if os.path.getsize(p) > 0]
        return max(logs, key=os.path.getsize) if logs else None


def _device_lines(text):
    out = []
    for line in (text or '').splitlines():
        line = line.strip()
        if line and len(out) < 8:
            out.append(line)
    return out


def _unique_lines(path, rx, prefix=None, limit=12, exclude=None):
    counts = {}
    first = {}
    if not path:
        return []
    with open(path, errors='replace') as f:
        for line in f:
            if prefix and prefix not in line:
                continue
            if not rx.search(line) or (exclude and exclude.search(line)):
                continue
            k = _norm(line)
            counts[k] = counts.get(k, 0) + 1
            first.setdefault(k, TS_RX.sub('', line.strip())[:220])
    rows = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:limit]
    return [(n, first[k]) for k, n in rows]


def _rare_runtime_lines(path, prefix, limit=12):
    """Linhas do runtime (prefixo) que nao sao as periodicas (perf, fins de passe, tiron...)."""
    periodic = ('perf ', 'fins de passe', 'tiron', 'audio pico', 'perfil por draw', 'rt_direct:',
                'textura grande', 'transicoes para leitura')
    counts, first = {}, {}
    if not path:
        return []
    with open(path, errors='replace') as f:
        for line in f:
            k0 = line.find(prefix)
            if k0 < 0:
                continue
            body = line[k0 + len(prefix):].strip()
            if body.startswith(periodic):
                continue
            k = NUM_RX.sub('#', body)[:200]
            counts[k] = counts.get(k, 0) + 1
            first.setdefault(k, body[:200])
    rows = sorted(counts.items(), key=lambda kv: (kv[1], kv[0]))[:limit]
    return [(n, first[k]) for k, n in rows]


def _cost_device(gpu_name):
    g = (gpu_name or '').lower()
    if 'mali' in g or 'immortalis' in g:
        return 'mali'
    if 'adreno' in g or 'turnip' in g:
        return 'adreno6xx'
    return 'generic'


def summarize_bundle(path, prefix='dbz3: ', fight_draws=200.0, prof=None, with_capture=True):
    b = Bundle(path, prefix)
    try:
        log = b.log_path()
        res = {'source': path, 'device': _device_lines(b.text('aparelho.txt')),
               'cvars': [l.strip() for l in (b.text('cvars.txt') or '').splitlines()
                         if l.strip() and not l.strip().startswith('#')],
               'log': os.path.relpath(log, b.root) if log else None}
        if log:
            parsed = perflog.parse(log, prefix)
            res['gpu'] = parsed['device']
            res['vulkan_api'] = parsed['vulkan_api']
            res['fight'] = perflog.summarize(parsed, min_draws=fight_draws, skip=0)
            res['menus'] = perflog.summarize(parsed, max_draws=fight_draws - 1, skip=0)
            res['errors'] = _unique_lines(log, ERR_RX, exclude=NOISE_RX)
            res['rare'] = _rare_runtime_lines(log, prefix, limit=10)
            res['menus']['rt_direct'] = None   # a linha rt_direct e global; mostra-se so nas lutas
        else:
            res.update(gpu=None, vulkan_api=None, fight=None, menus=None, errors=[], rare=[])
        lc = b.find('logcat*.txt')
        # logcat "threadtime": data hora pid tid NIVEL tag: so niveis E/F, sem as linhas do proprio runtime
        res['logcat_errors'] = _unique_lines(lc[0], re.compile(r'^\S+ \S+\s+\d+\s+\d+ [EF] '),
                                             limit=8, exclude=re.compile(NOISE_RX.pattern + r'|\bdbz3\s*:', re.I)
                                             ) if lc else []
        caps = b.find('*.dfc')
        res['capture'] = None
        if caps and with_capture:
            cap_path = max(caps, key=os.path.getmtime)
            try:
                cap = Capture(cap_path)
                a = Analysis(cap, prof or profile.load(None), _cost_device(res.get('gpu'))).run()
                res['capture'] = {'file': os.path.basename(cap_path), 'stats': a['stats']['avg'],
                                  'suggestions': a['suggestions'][:6],
                                  'bloom_chain': a.get('bloom_chain')}
            except Exception as e:  # captura truncada/antiga: o resto do resumo continua util
                res['capture'] = {'file': os.path.basename(cap_path), 'error': str(e)}
        return res
    finally:
        b.close()


def _st(s, key='avg'):
    return '-' if not s or s.get(key) is None else s[key]


def _perf_block(name, s):
    if not s or not s['windows']:
        return ['- %s: sem janelas' % name]
    cats = ', '.join('%s %s' % (c, st['avg']) for c, st in s['categories'].items() if st['avg'])
    L = ['- **%s** (%d janelas de 5 s): fps %s (p5 %s) | GPU %s ms/f (p95 %s) | draws %s | resolves %s | '
         'fins de passe %s/f' % (name, s['windows'], _st(s['fps']), _st(s['fps'], 'p5'), _st(s['gpu_ms']),
                                 _st(s['gpu_ms'], 'p95'), _st(s['draws']), _st(s['resolves']),
                                 _st(s['pass_ends']))]
    if cats:
        L.append('  - categorias (ms/f): ' + cats)
    if s['pass_end_causes']:
        L.append('  - causas dos fins de passe: ' + ', '.join('%s %s' % kv for kv in
                                                             list(s['pass_end_causes'].items())[:6]))
    if s.get('rt_direct'):
        r = s['rt_direct']
        L.append('  - rt_direct: %s resolves eliminados/f, %s restauros ignorados/f' % (
            r['resolves_elided_per_frame'], r['restores_skipped_per_frame']))
    return L


def bundle_md(res):
    L = ['## %s' % os.path.basename(res['source']), '']
    if res['device']:
        L.append('- aparelho: ' + ' | '.join(res['device'][:5]))
    if res.get('gpu'):
        L.append('- GPU: %s (Vulkan %s)' % (res['gpu'], res.get('vulkan_api') or '?'))
    L.append('- cvars.txt: ' + ('; '.join(res['cvars']) if res['cvars'] else '(vazio)'))
    if not res['log']:
        L.append('- (sem log da sessao no zip)')
        return L + ['']
    L += _perf_block('lutas', res['fight'])
    L += _perf_block('menus', res['menus'])
    if res['errors']:
        L += ['- erros/avisos unicos (vezes · primeira ocorrencia):']
        L += ['  - %dx · %s' % (n, t) for n, t in res['errors']]
    if res['rare']:
        L += ['- linhas raras do runtime:']
        L += ['  - %dx · %s' % (n, t) for n, t in res['rare']]
    if res['logcat_errors']:
        L += ['- logcat (E/F):']
        L += ['  - %dx · %s' % (n, t) for n, t in res['logcat_errors']]
    c = res.get('capture')
    if c:
        if c.get('error'):
            L.append('- captura %s: erro ao ler (%s)' % (c['file'], c['error']))
        else:
            st = c['stats']
            L.append('- captura %s: %s draws, %s resolves, %s passes, %s trocas de RT por frame. Padroes '
                     'presentes nos comandos do jogo (o interruptor pode ja estar ligado):' % (
                         c['file'], st['draws'], st['resolves'], st['passes_min'], st['rt_switches']))
            for s in c['suggestions']:
                sw = ', '.join('%s=%s' % (e['cvar'], e['value']) for e in s['switches']) or '-'
                L.append('  - %s: ~%.2f ms/f, %.1f passes/f [%s]' % (s['finding'], s['est_ms_per_frame'],
                                                                   s['pass_breaks_saved_per_frame'], sw))
    cmp = res.get('comparison')
    if cmp:
        keep = ('fps avg', 'fps p5', 'gpu_ms avg', 'desenho ms', 'resolve ms', 'transfer ms', 'fins de passe/f')
        rows = [r for r in cmp['rows'] if r['metric'] in keep and r['delta'] is not None]
        L.append('- comparado com %s (lutas): ' % res.get('comparison_with', 'a rodada anterior') + '; '.join(
            '%s %s→%s%s' % (r['metric'], r['a'], r['b'], '' if r['better'] is None else (' ✓' if r['better'] else ' ✗'))
            for r in rows))
    return L + ['']


def report_md(results, comparison=None):
    L = ['# optxbox report', '']
    if len(results) > 1:
        L += ['| zip | GPU | fps luta | GPU ms luta | fins de passe/f | fps menus |',
              '|---|---|---:|---:|---:|---:|']
        for r in results:
            L.append('| %s | %s | %s | %s | %s | %s |' % (
                os.path.basename(r['source']), r.get('gpu') or '?', _st((r['fight'] or {}).get('fps')),
                _st((r['fight'] or {}).get('gpu_ms')), _st((r['fight'] or {}).get('pass_ends')),
                _st((r['menus'] or {}).get('fps'))))
        L.append('')
    for r in results:
        L += bundle_md(r)
    if comparison:
        L += ['## Comparacao com a rodada anterior (lutas)', '', '| metrica | antes | agora | diferenca |',
              '|---|---:|---:|---:|']
        for row in comparison['rows']:
            if row['delta'] is None:
                continue
            L.append('| %s | %s | %s | %s%s |' % (row['metric'], row['a'], row['b'], row['delta'],
                                                 '' if row['better'] is None else (' ✓' if row['better'] else ' ✗')))
    return '\n'.join(L).rstrip() + '\n'


def adb_pull_latest(pattern='DragonFury-logs-*.zip', remote_dir='/sdcard/Download', dest='optxbox-logs',
                    serials=None):
    """Puxa por adb o zip mais recente de cada aparelho ligado. Devolve [(serial, caminho_local)]."""
    import subprocess

    def run(args):
        return subprocess.run(args, capture_output=True, text=True, timeout=120)

    out = run(['adb', 'devices']).stdout
    devices = [l.split()[0] for l in out.splitlines()[1:] if l.strip().endswith('device')]
    if serials:
        devices = [d for d in devices if d in serials]
    got = []
    for serial in devices:
        ls = run(['adb', '-s', serial, 'shell', 'ls -t %s/%s 2>/dev/null' % (remote_dir, pattern)]).stdout.split()
        if not ls:
            continue
        local_dir = os.path.join(dest, serial)
        os.makedirs(local_dir, exist_ok=True)
        local = os.path.join(local_dir, os.path.basename(ls[0]))
        if not os.path.exists(local):
            run(['adb', '-s', serial, 'pull', ls[0], local])
        if os.path.exists(local):
            got.append((serial, local))
    return got
