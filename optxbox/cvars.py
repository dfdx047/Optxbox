"""Gera um bloco de cvars.txt ("nome = valor", # para comentarios) a partir de uma analise.

Os nomes dos interruptores vem do perfil (profile.py, por omissao DBZ3). Interruptores marcados
como optional (efeitos que mudam a imagem) saem comentados.
"""
from __future__ import annotations

from . import profile as profile_mod


def generate(analysis, prof=None, include_optional=False, min_ms=0.0):
    prof = prof or profile_mod.load()
    sw = prof['switches']
    lines = ['# cvars.txt sugerido por optxbox a partir de %s' % analysis.get('capture', {}).get('path', '?'),
             '# perfil: %s | modelo de custo: %s (%.2f ms por fim de passe a 1280x720)' % (
                 prof['game'], analysis['cost_model']['device'], analysis['cost_model']['pass_break_ms_1280x720']),
             '# Uma linha "nome = valor" por interruptor; testar um de cada vez e medir com `optxbox compare`.',
             '']
    emitted = {}
    for f in analysis['findings']:
        key = f.get('switch_key', f['id'])
        entries = sw.get(key)
        if not entries or key == 'none':
            continue
        if f['est_ms_per_frame'] < min_ms and not key.startswith('fx_'):
            continue
        new = [e for e in entries if e['cvar'] not in emitted]
        if not new:
            continue
        seen = [e['cvar'] for e in entries if e['cvar'] in emitted]
        timing = ('; tempo por draw %.2f ms/f' % f['timing_ms_per_frame']) if f.get('timing_ms_per_frame') else ''
        lines.append('# [%s] %s: %.2f ocorr./frame, ~%.2f fins de passe/f poupados, ~%.2f ms/f estimados%s' % (
            f['id'], f['title'], f['occurrences_per_frame'], f['pass_breaks_saved_per_frame'],
            f['est_ms_per_frame'], timing))
        if seen:
            lines.append('#   (tambem usa %s, ja acima)' % ', '.join(seen))
        for e in new:
            emitted[e['cvar']] = e['value']
            lines.append('#   %s' % e['why'])
            if e.get('value') is None:
                continue
            comment = e.get('optional') and not include_optional
            lines.append('%s%s = %s' % ('# ' if comment else '', e['cvar'], e['value']))
        lines.append('')
    if not emitted:
        lines.append('# (nenhum interruptor do perfil se aplica a esta captura)')
    return '\n'.join(lines).rstrip() + '\n'
