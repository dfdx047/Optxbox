"""Perfil de jogo: hashes conhecidos e nomes dos interruptores (cvars) por padrao.

O perfil por omissao e o do DBZ3-Android (Budokai 3 HD). Para outro jogo, copiar
`optxbox profile --dump > meujogo.json`, mudar os nomes e passar `--profile meujogo.json`.
Campos que faltem no ficheiro ficam com o valor do DBZ3.
"""
from __future__ import annotations

import copy
import json

# Shaders embutidos do Clear() do D3D do XDK (padrao A). Vem da biblioteca do XDK,
# por isso devem repetir-se noutros jogos com a mesma versao do D3D.
XDK_CLEAR_VS = ['1E6883FCCDE1F688']
XDK_CLEAR_PS = ['A4A965C189287B99']

DBZ3 = {
    'game': 'Dragon Ball Z Budokai 3 HD (DBZ3-Android)',
    'xdk_clear_vs': XDK_CLEAR_VS,
    'xdk_clear_ps': XDK_CLEAR_PS,
    # Pixel shaders de copia vistos nos restauros (so informativo: a deteccao C olha para os vertices).
    'restore_ps': ['6E57A6E305D5D69B', 'ADCA7FBBCBF53B57'],
    # Efeitos de ecra conhecidos: hash do PS -> efeito (ver patch 0047).
    'effects': {
        '4DFCBC49057E5721': 'dof',
        'F5F4D761A981B87D': 'fxaa',
        '555EBAAEF8F61839': 'bloom',
    },
    # Interruptores por achado. value=None -> so comentario. optional=True -> sai comentado.
    'switches': {
        'rt_aliasing': [
            {'cvar': 'dbz3_rt_direct', 'value': 'true',
             'why': 'cada configuracao de RT na sua imagem; sem transferencias entre configuracoes (0028/0029)'}],
        'A_clear_msaa': [
            {'cvar': 'dbz3_clear_to_1x', 'value': 'true',
             'why': 'Clear() do XDK (retangulo 4x de meia largura) desenhado direto na imagem 1x (0041/0042)'}],
        'B_depth_restore_as_color': [
            {'cvar': 'dbz3_skip_depth_restore', 'value': 'true',
             'why': 'salta o restauro da profundidade desenhado como cor (color base = depth base) (0045)'}],
        'C_identity_restore': [
            {'cvar': 'dbz3_rt_elide_restores', 'value': 'true',
             'why': 'ignora restauros de ecra inteiro e os resolves que so serviam para eles (0032)'},
            {'cvar': 'dbz3_rt_restore_identity_only', 'value': 'true',
             'why': 'so conta como restauro uma copia identidade nos vertices (efeitos usam o mesmo PS) (0046)'}],
        'D_unread_resolve': [
            {'cvar': 'dbz3_rt_elide_restores', 'value': 'true',
             'why': 'tambem salta resolves sobrescritos sem leitor (decidido pelo frame anterior) (0032)'}],
        'resolve_cost': [
            {'cvar': 'dbz3_direct_resolve_texture', 'value': '1',
             'why': 'resolve escrito direto na imagem da textura (imageStore) (0020/0038)'},
            {'cvar': 'dbz3_direct_resolve_skip_memory', 'value': 'true',
             'why': 'sem copia para a memoria do guest quando ninguem a le do CPU (0021)'},
            {'cvar': 'dbz3_resolve_early_transition', 'value': 'true',
             'why': 'a textura resolvida passa logo a leitura; nao fecha o passe do draw seguinte (0043/0044)'}],
        'pass_breaks': [
            {'cvar': 'dbz3_hoist_uploads', 'value': 'true',
             'why': 'uploads da memoria partilhada antes do passe em vez de o partir (0033; so com 0043 se viu ganho)'}],
        'heavy_fullscreen_shaders': [
            {'cvar': 'dbz3_spec_texture_signs', 'value': 'true',
             'why': 'sinais das texturas como specialization constants (0035: PS de desfoque 1329 -> 450 instrucoes)'},
            {'cvar': 'dbz3_tex_implicit_lod', 'value': 'true',
             'why': 'tfetch2D com LOD implicito em vez de gradientes explicitos (0035)'}],
        'fx_bloom': [
            {'cvar': 'dbz3_fx_bloom', 'value': 'false', 'optional': True,
             'why': 'desliga o brilho (perde qualidade; so para GPUs fracos)'}],
        'fx_dof': [
            {'cvar': 'dbz3_fx_dof', 'value': 'false', 'optional': True,
             'why': 'desliga a profundidade de campo (perde qualidade; so para GPUs fracos)'}],
        'fx_fxaa': [
            {'cvar': 'dbz3_fx_fxaa', 'value': 'false', 'optional': True,
             'why': 'desliga o FXAA do jogo (perde qualidade; so para GPUs fracos)'}],
    },
}

# Custo de um fim de passe num alvo de 1280x720 (gravar + voltar a carregar cor e profundidade),
# em ms. Usado so para ordenar sugestoes; escala com a area do alvo.
DEVICE_PASS_COST_MS = {
    'mali': (0.5, 'medido no Mali-G57 (DBZ3, 2026-10-14)'),
    'adreno6xx': (0.4, 'derivado no Adreno 650: ~8 ms de "resolve" para ~20 fins de passe com dbz3_resolve_debug'),
    'generic': (0.3, 'suposicao, nao medido'),
}


def device_cost(name):
    key = (name or 'generic').lower()
    if 'mali' in key:
        key = 'mali'
    elif 'adreno' in key or 'snapdragon' in key or key.startswith('sd'):
        key = 'adreno6xx'
    elif key not in DEVICE_PASS_COST_MS:
        key = 'generic'
    ms, note = DEVICE_PASS_COST_MS[key]
    return key, ms, note


def load(path=None):
    prof = copy.deepcopy(DBZ3)
    if path:
        with open(path) as f:
            user = json.load(f)
        for k, v in user.items():
            if k == 'switches' and isinstance(v, dict):
                prof['switches'].update(v)
            else:
                prof[k] = v
    prof['_clear_vs'] = {int(h, 16) for h in prof['xdk_clear_vs']}
    prof['_clear_ps'] = {int(h, 16) for h in prof['xdk_clear_ps']}
    prof['_effects'] = {int(h, 16): e for h, e in prof['effects'].items()}
    return prof


def dump():
    return json.dumps(DBZ3, indent=2, ensure_ascii=False)
