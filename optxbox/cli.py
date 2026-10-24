"""Linha de comandos do optxbox."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys

from . import __version__, cvars, perflog, profile, report
from .dfc import Capture
from .patterns import Analysis


def _emit(args, md, data):
    text = json.dumps(data, indent=2, ensure_ascii=False, sort_keys=False) + '\n' if args.json else md
    if args.out:
        with open(args.out, 'w') as f:
            f.write(text)
        print('-> %s' % args.out, file=sys.stderr)
    else:
        sys.stdout.write(text)


def _capture(args):
    timing = args.timing if getattr(args, 'timing', None) else None
    return Capture(args.capture, timing=timing)


def cmd_timeline(args):
    cap = _capture(args)
    an = Analysis(cap, profile.load(args.profile))
    an.run()
    data = report.timeline_data(cap, an, args.frame, args.draws)
    if args.frame is not None and not data['frames']:
        sys.exit('frame %d nao existe (frames: %s)' % (args.frame, ','.join(str(f.index) for f in cap.frames)))
    _emit(args, report.timeline_md(data), data)


def cmd_analyze(args):
    cap = _capture(args)
    a = Analysis(cap, profile.load(args.profile), args.device).run()
    _emit(args, report.analysis_md(a), a)


def cmd_perf(args):
    log = perflog.parse(args.log, args.prefix)
    if args.device:
        log['device'] = args.device
    s = perflog.summarize(log, args.min_draws, args.max_draws, args.skip)
    _emit(args, report.perf_md(s), s)


def cmd_compare(args):
    sa = perflog.summarize(perflog.parse(args.log_a, args.prefix), args.min_draws, args.max_draws, args.skip)
    sb = perflog.summarize(perflog.parse(args.log_b, args.prefix), args.min_draws, args.max_draws, args.skip)
    c = perflog.compare(sa, sb)
    _emit(args, report.compare_md(c), c)


def cmd_cvars(args):
    if args.from_analysis:
        with open(args.from_analysis) as f:
            a = json.load(f)
    elif args.capture:
        a = Analysis(Capture(args.capture), profile.load(args.profile), args.device).run()
    else:
        sys.exit('indicar --from-analysis analysis.json ou uma captura .dfc')
    text = cvars.generate(a, profile.load(args.profile), args.include_optional, args.min_ms)
    if args.out:
        with open(args.out, 'w') as f:
            f.write(text)
        print('-> %s' % args.out, file=sys.stderr)
    else:
        sys.stdout.write(text)


def cmd_shaders(args):
    cap = Capture(args.capture, timing='')
    os.makedirs(args.dump, exist_ok=True)
    disasm = args.disasm or shutil.which('xdisasm')
    n = 0
    for h, sh in sorted(cap.shaders.items()):
        path = os.path.join(args.dump, '%s_%016X.bin' % (sh.stage, h))
        with open(path, 'wb') as f:
            f.write(sh.ucode)
        n += 1
        if disasm:
            try:
                txt = subprocess.run([disasm, 's', path], capture_output=True, text=True, timeout=30).stdout
            except (OSError, subprocess.SubprocessError) as e:
                print('xdisasm falhou em %s: %s' % (path, e), file=sys.stderr)
                continue
            with open(path[:-4] + '.txt', 'w') as f:
                f.write(txt)
    print('%d shaders -> %s%s' % (n, args.dump, (' (desmontados com %s)' % disasm) if disasm else
                                  ' (sem xdisasm: so .bin)'))


def cmd_report(args):
    from . import bundle
    prof = profile.load(args.profile)
    zips = list(args.zips)
    if args.adb:
        pulled = bundle.adb_pull_latest(args.adb_pattern, args.adb_dir, args.adb_dest, args.serial or None)
        for serial, path in pulled:
            print('adb %s -> %s' % (serial, path), file=sys.stderr)
        zips += [p for _, p in pulled]
    if not zips:
        sys.exit('nenhum zip (indicar zips ou --adb com aparelhos ligados)')
    results = [bundle.summarize_bundle(z, args.prefix, args.fight_draws, prof, not args.no_capture)
               for z in zips]
    # Com --adb: compara cada aparelho com o zip anterior guardado na mesma pasta (rodada anterior).
    if args.adb and not args.no_compare:
        for r in results:
            folder = os.path.dirname(os.path.abspath(r['source']))
            older = sorted(f for f in os.listdir(folder) if f.endswith('.zip') and f < os.path.basename(r['source']))
            if older and r.get('fight'):
                before = bundle.summarize_bundle(os.path.join(folder, older[-1]), args.prefix, args.fight_draws,
                                                 prof, False)
                if before.get('fight') and before['fight']['windows']:
                    r['comparison'] = perflog.compare(before['fight'], r['fight'])
                    r['comparison_with'] = older[-1]
    comparison = None
    if args.previous:
        before = bundle.summarize_bundle(args.previous, args.prefix, args.fight_draws, prof, False)
        if before.get('fight') and results[0].get('fight'):
            comparison = perflog.compare(before['fight'], results[0]['fight'])
    _emit(args, bundle.report_md(results, comparison), {'results': results, 'comparison': comparison})


def cmd_profile(args):
    sys.stdout.write(profile.dump() + '\n')


def build_parser():
    ap = argparse.ArgumentParser(prog='optxbox', description='Otimizacao de GPU de ports Xbox 360 -> Android '
                                 '(capturas .dfc, logs de desempenho, padroes do D3D do XDK, cvars).')
    ap.add_argument('--version', action='version', version='optxbox ' + __version__)
    sub = ap.add_subparsers(dest='cmd', required=True)

    def common(p, json_flag=True):
        if json_flag:
            p.add_argument('--json', action='store_true', help='saida em JSON em vez de Markdown')
        p.add_argument('-o', '--out', help='escrever para ficheiro em vez do stdout')
        p.add_argument('--profile', help='perfil JSON do jogo (por omissao DBZ3; ver `optxbox profile`)')

    p = sub.add_parser('timeline', help='linha do tempo por frame: passes, resolves, swap')
    p.add_argument('capture')
    p.add_argument('--frame', type=int, help='so este frame')
    p.add_argument('--draws', action='store_true', help='listar cada draw dentro dos passes')
    p.add_argument('--timing', help='ficheiro .timing.txt (por omissao <captura>.timing.txt se existir)')
    common(p)
    p.set_defaults(fn=cmd_timeline)

    p = sub.add_parser('analyze', help='detetar padroes (A-D, efeitos) e ordenar o que tentar')
    p.add_argument('capture')
    p.add_argument('--device', default='mali', help='modelo de custo: mali, adreno6xx, generic (omissao mali)')
    p.add_argument('--timing', help='ficheiro .timing.txt (por omissao <captura>.timing.txt se existir)')
    common(p)
    p.set_defaults(fn=cmd_analyze)

    def perf_opts(p):
        p.add_argument('--prefix', default='dbz3: ', help='prefixo das linhas do runtime (omissao "dbz3: ")')
        p.add_argument('--min-draws', type=float, help='so janelas com pelo menos N draws/frame (ex. 200 = lutas)')
        p.add_argument('--max-draws', type=float, help='so janelas com no maximo N draws/frame (ex. menus)')
        p.add_argument('--skip', type=int, default=0, help='ignorar as primeiras N janelas')

    p = sub.add_parser('perf', help='resumo das linhas "perf" e "fins de passe" de um log')
    p.add_argument('log')
    p.add_argument('--device', help='nome do aparelho/GPU (se o log nao tiver a linha do Vulkan)')
    perf_opts(p)
    common(p)
    p.set_defaults(fn=cmd_perf)

    p = sub.add_parser('compare', help='diferencas entre dois logs (A = antes, B = depois)')
    p.add_argument('log_a')
    p.add_argument('log_b')
    perf_opts(p)
    common(p)
    p.set_defaults(fn=cmd_compare)

    p = sub.add_parser('cvars', help='bloco de cvars.txt sugerido a partir de uma analise')
    p.add_argument('capture', nargs='?', help='captura .dfc (alternativa a --from-analysis)')
    p.add_argument('--from-analysis', help='JSON de `optxbox analyze --json`')
    p.add_argument('--device', default='mali')
    p.add_argument('--include-optional', action='store_true', help='nao comentar os interruptores de efeitos')
    p.add_argument('--min-ms', type=float, default=0.0, help='ignorar achados abaixo de N ms/frame estimados')
    common(p, json_flag=False)
    p.set_defaults(fn=cmd_cvars)

    p = sub.add_parser('shaders', help='extrair o ucode dos shaders (e desmontar com xdisasm, se existir)')
    p.add_argument('capture')
    p.add_argument('--dump', required=True, help='pasta de saida')
    p.add_argument('--disasm', help='caminho do xdisasm (omissao: procurar no PATH)')
    p.set_defaults(fn=cmd_shaders)

    sub.add_parser('hookmap', help='mapa de hooks do Direct3D (caminho Renut) a partir do mapa do MGR', add_help=False)
    sub.add_parser('xex', help='info de uma XEX2 (titulo, XDK) e imagem PE desencriptada', add_help=False)
    p = sub.add_parser('d3dmap', help='mapa estatico das funcoes D3D do XDK no codigo gerado (copia de d3d_map.py)',
                       add_help=False)
    p.set_defaults(fn=None)

    p = sub.add_parser('report', help='resumo curto de zips de logs exportados (um por aparelho), para colar '
                       'numa conversa')
    p.add_argument('zips', nargs='*', help='zips do "Exportar logs" (ou pastas ja extraidas)')
    p.add_argument('--adb', action='store_true', help='puxar por adb o zip mais recente de cada aparelho ligado')
    p.add_argument('--serial', action='append', help='so este aparelho (repetivel) com --adb')
    p.add_argument('--adb-pattern', default='DragonFury-logs-*.zip', help='nome dos zips no aparelho')
    p.add_argument('--adb-dir', default='/sdcard/Download', help='pasta dos zips no aparelho')
    p.add_argument('--adb-dest', default='optxbox-logs', help='pasta local onde guardar os zips puxados')
    p.add_argument('--previous', help='zip da rodada anterior do MESMO aparelho (compara as lutas com o 1.o zip)')
    p.add_argument('--fight-draws', type=float, default=200.0,
                   help='janelas com pelo menos N draws/frame contam como luta (omissao 200)')
    p.add_argument('--prefix', default='dbz3: ', help='prefixo das linhas do runtime (omissao "dbz3: ")')
    p.add_argument('--no-capture', action='store_true', help='nao analisar as capturas .dfc (mais rapido)')
    p.add_argument('--no-compare', action='store_true', help='com --adb, nao comparar com a rodada anterior')
    common(p)
    p.set_defaults(fn=cmd_report)

    p = sub.add_parser('profile', help='imprimir o perfil por omissao (DBZ3) em JSON, para copiar e adaptar')
    p.set_defaults(fn=cmd_profile)
    return ap


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == 'hookmap':
        from . import hookmap
        return hookmap.main(argv[1:])
    if argv and argv[0] == 'xex':
        from . import xex
        return xex.main(argv[1:])
    if argv and argv[0] == 'd3dmap':
        from . import d3dmap
        return d3dmap.main(argv[1:])
    args = build_parser().parse_args(argv)
    try:
        args.fn(args)
    except BrokenPipeError:
        pass
    except (OSError, ValueError) as e:
        print('optxbox: erro: %s' % e, file=sys.stderr)
        return 1
    return 0
