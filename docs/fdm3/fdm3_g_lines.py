"""The g15 / g30 lines for fdm3-oracle - HIS 1127, their OWN cache.

HIS WORDS: *"fdm3-oracle update: drop legmage and ws23-30 / add g30 and g15, to the left of ws1"*, his answers *"g15,
g30, ws1"* (the order) and *"Same as ws1"*: TO/AW with the b9 suffix and colours, the cross row and the up|dn pair, from
15 s and 30 s lines at the page's configs - r at the page's own r config (the fdm3 knob ORACLE_R_CFG, 6,6,9), Mage, x and
e at ws1's. Like ws1 they have no lines under them, so towards/away runs scenario 1 and the row rule on them.

THE LINES: gcws15 and gcws30 in all four roles, 8 lines, emerging, on close - the names the sub-minute lines already
carry (gcws15b, gcws30r ...).
    the arrays    built IN MEMORY in one Jig and written to their OWN directory under ROOT, one .npy per line and a
                  manifest. No other cache is written. A directory that exists is read, not rebuilt
    the control   the same Jig builds ws1 of all four roles at the same configs; each must equal the array this process
                  reads today (the fdm3 r cache's ws1r, the shared ws1Mage and ws1x, v4_ws_e's ws1e) exactly, or the
                  build refuses. On every load the manifest's specs, per-line sums and tape are asserted
    the keys      towards/away and lift-off address a TF by an integer key; ws{t} is t minutes. A g line's key is MINUS
                  its seconds - g15 is -15, g30 is -30 (ln.tf_seconds) - and activate() points ln.ALIAS's 'ws-15r' ...
                  at this cache, so every reader finds the line under its key and reads its closed-prev on its own
                  seconds. Nothing a positive key reads moves (MINE, the key)

usage: fdm3_g_lines.py      build (or check) the cache for the page's r config and print its manifest
"""
import io
import json
import os
import sys
import time

import numpy as np

V4 = '/home/joe/thecodes/docs/octo-freedom/1022_v4'
for _p in ('/home/joe/thecodes', V4, os.path.dirname(os.path.abspath(__file__))):
    if _p not in sys.path:
        sys.path.insert(0, _p)
ROOT = '/home/joe/thecodes/optimus9/orchestration/.rpl_cache/fdm3_g'   # beside fdm3_r, fdm3_htf and fdm3_q
COLUMNS = {'g15': 15, 'g30': 30}                 # HIS 1127 his order, left to right before ws1: name -> seconds
ROLES = ('r', 'Mage', 'x', 'e')


def key(name):
    """The towards/away key of a g column: minus its seconds. -> int."""
    return -int(COLUMNS[name])


def fname(sec, role):
    """The line's file name: gcws15r, gcws30Mage ... -> str."""
    return 'gcws%d%s' % (int(sec), role)


def names():
    """Every line this cache holds. -> sorted list."""
    return sorted(fname(s, role) for s in COLUMNS.values() for role in ROLES)


def specs(cfg):
    """{role: (spec, mode)} - the page's r config, and ws1's Mage, x and e. -> dict."""
    import ln
    import fdm3_r_cache as RCC
    import fdm3_htf_lines as HL
    es, em = HL.e_spec()
    out = {'r': (RCC._kline(*RCC.parse(cfg)).as_tuple(), 'emerging'),
           'Mage': tuple(ln.SPEC['Mage']), 'x': tuple(ln.SPEC['x']), 'e': (tuple(es), em)}
    for role, (sp, mode) in out.items():
        assert mode == 'emerging', (role, mode)
    return out


def path(cfg):
    """The cache directory for an r config on this tape. -> str."""
    import ln
    import fdm3_r_cache as RCC
    k_len, rsi, stc = RCC.parse(cfg)
    return os.path.join(ROOT, 'g_k%d_rsi%d_stc%d_em%d_n%d' % (k_len, rsi, stc, ln.EM, ln.N))


def build(cfg):
    """Build names() in memory and write them to path(cfg). -> manifest dict."""
    _e = sys.stderr; sys.stderr = io.StringIO()
    try:
        import ln
        import fdm3_r_cache as RCC
        import v4_ws_e as WSE
        from optimus9.compute.line_config import override
        from optimus9.orchestration.build_ws_lines import HOURS, WARMUP
        from optimus9.analysis.jig import Jig
    finally:
        sys.stderr = _e
    assert ln.X_DIR is None and ln.R_DIR is None and getattr(ln, 'ALIAS', None) is None, \
        'build reads the process\'s own ws1 lines as its control, so nothing may redirect them'
    sp = specs(cfg)
    ovr = {}
    for s in COLUMNS.values():
        for role in ROLES:
            ovr[fname(s, role)] = override(int(s), *sp[role])
    for role in ROLES:
        ovr['ws1%s_control' % role] = override(60, *sp[role])
    t0 = time.time()
    with Jig(ln.EM, hours=HOURS, warmup=WARMUP, overrides=ovr) as j:
        assert len(j.ts) >= ln.N and (np.asarray(j.ts, np.int64)[:ln.N] == ln.ts).all(), 'the line grid is off the tape'
        got = {n: np.asarray(j.W.line(n), float)[:ln.N] for n in ovr}
    #   THE CONTROL: ws1 of each role at the same config, against what this process reads today
    RCC.use(cfg)
    try:
        ref = {'r': np.asarray(ln.line('ws1r'), float), 'Mage': np.asarray(ln.line('ws1Mage'), float),
               'x': np.asarray(ln.line('ws1x'), float), 'e': np.asarray(WSE.lines()[1], float)}
    finally:
        ln.R_DIR = None
    ctl = {}
    for role in ROLES:
        c = got.pop('ws1%s_control' % role)
        same = (np.isnan(c) == np.isnan(ref[role])).all() and np.nanmax(np.abs(c - ref[role])) == 0.0
        assert same, 'the ws1%s control does not match the array this process reads - this build cannot be trusted' % role
        ctl[role] = 'ws1%s at %s built in the same Jig = the one this process reads, max diff 0' % (role, sp[role][0])
    d = path(cfg)
    tmp = d + '.part'
    os.makedirs(tmp, exist_ok=False)
    for n in got:
        np.save(os.path.join(tmp, n + '.npy'), got[n])
    man = {'cfg': str(cfg), 'columns': COLUMNS, 'specs': {k: [list(v[0]), v[1]] for k, v in sp.items()},
           'em': int(ln.EM), 'hours': int(HOURS), 'warmup': int(WARMUP), 'n': int(ln.N),
           'ts0': int(ln.ts[0]), 'ts1': int(ln.ts[-1]),
           'nansum': {n: float(np.nansum(got[n])) for n in got}, 'nan': {n: int(np.isnan(got[n]).sum()) for n in got},
           'control': ctl, 'built_s': round(time.time() - t0, 1),
           'built_at': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())}
    json.dump(man, open(os.path.join(tmp, 'manifest.json'), 'w'), indent=1)
    os.rename(tmp, d)
    return man


def check(cfg):
    """Read path(cfg)'s manifest and assert it is these specs on this tape, file by file. -> manifest dict."""
    import ln
    d = path(cfg)
    man = json.load(open(os.path.join(d, 'manifest.json')))
    assert man['n'] == ln.N and man['em'] == ln.EM and man['ts0'] == int(ln.ts[0]) and man['ts1'] == int(ln.ts[-1]), \
        'the g line cache is off this tape'
    assert {k: (tuple(v[0]), v[1]) for k, v in man['specs'].items()} == \
        {k: (tuple(v[0]), v[1]) for k, v in specs(cfg).items()}, 'the g line cache was built on other configs'
    assert sorted(man['nansum']) == names(), 'the g line cache does not hold the lines this page reads'
    for n in names():
        a = np.load(os.path.join(d, n + '.npy'), mmap_mode='r')
        assert len(a) == ln.N and float(np.nansum(a)) == man['nansum'][n] and int(np.isnan(a).sum()) == man['nan'][n], \
            '%s in the g line cache has changed' % n
    return man


def use(cfg):
    """Build the cache if it is missing, and check it. -> (directory, manifest, built now)."""
    import ln
    d, built = path(cfg), False
    if not os.path.isdir(d):
        keep = ln.X_DIR, ln.R_DIR, ln.ALIAS
        ln.X_DIR = ln.R_DIR = ln.ALIAS = None
        try:
            build(cfg)
        finally:
            ln.X_DIR, ln.R_DIR, ln.ALIAS = keep
        built = True
    return d, check(cfg), built


def activate(cfg):
    """Point ws{key}{role} at this cache for every g column, for the rest of the process. -> the alias map added."""
    import ln
    d = path(cfg)
    add = {'ws%d%s' % (key(n), role): os.path.join(d, fname(s, role) + '.npy') for n, s in COLUMNS.items() for role in ROLES}
    ln.ALIAS = dict(ln.ALIAS or {}, **add)
    return add


if __name__ == '__main__':
    sys.path.insert(0, '/home/joe/thecodes/docs/octo-freedom/1109_towards_away')
    import fdm3_knobs as FK
    t0 = time.time()
    d, man, built = use(FK.ORACLE_R_CFG)
    print('%s %s in %.1f s' % ('BUILT' if built else 'checked', d, time.time() - t0))
    for k, v in man['specs'].items():
        print('%-5s %s, %s' % (k, v[0], v[1]))
    for n in names():
        print('%-11s NaN bars %d' % (n, man['nan'][n]))
    for k, v in man['control'].items():
        print('control %s: %s' % (k, v))
