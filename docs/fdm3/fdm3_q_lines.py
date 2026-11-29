"""The q lines for fdm3-htf-oracle - HIS 1127, their OWN cache.

HIS WORDS: *"build 2 new lines, qws120r and qws240r. the q is for quad: we're going to quadruple the configs, and run them
on a timeframe that is 1/4 of their current TF"* / *"k len: 24 (6 * 4) / rsi len: 24 (6 * 4) / stoch range: 36 (9 * 4)"* /
*"qws120r will run on a 30minute (120/4) timeframe / qws240r will run on a 60min (240/4) timeframe"* / *"add these two
columns betweeen 'ws240' and 'ws5 vw pct'"*.

HIS ANSWERS 1127:
    the columns   *"Same as ws240"* - towards/away, the b9 suffix and colours, the cross row and the r line, so each
                  column needs its Mage, x and e lines as well as r
    Mage x e      *"Lengths x4, mults kept"* - Mage BB%B 38|0.93 -> 152|0.93, x 5|0.35 -> 20|0.35, e 3|0.5 -> 12|0.5,
                  all on close, emerging, as the lines they quadruple
    lines under   *"5 min under the q TF"* - towards/away's 5 lines under qws120 (30 min) are the quad config on 25..29
                  minutes, under qws240 (60 min) on 55..59 minutes
    mech knobs    *"As banked"* - towards/away and lift-off read these lines with the knobs every other column uses

THE LINES: every TF in TFS, in minutes, at the quad config in all four roles - 12 TFs x 4 = 48 lines. A TF's name is
'qws' + 4 x its minutes, his rule read backwards: 30 min is qws120, 60 min qws240, so the lines under are qws100..qws116
and qws220..qws236 (MINE, the names under).

    the arrays    built IN MEMORY in one Jig and written to their OWN directory under ROOT, one .npy per line and a
                  manifest. No other cache is written. A directory that exists is read, not rebuilt
    the control   the same Jig builds ws30 of all four roles at the BASE configs; each must equal the array this process
                  reads today (the fdm3 r cache's ws30r, the shared ws30Mage and ws30x, v4_ws_e's ws30e) exactly, or the
                  build refuses. On every load the manifest's specs, per-line sums and tape are asserted
    the switch    active() is a context: inside it ln.line('ws30r') and v4_ws_e.line(30) - and every TF in TFS - read
                  the QUAD line (ln.ALIAS), and the per-TF caches of v4_ws_e and v4_lift_e start empty, so towards/away,
                  lift-off and the race lines run on the q lines at their own TF in seconds. Every other line - the row
                  rule's ws1..ws6 - resolves as it does outside. On exit everything is put back

usage: fdm3_q_lines.py      build (or check) the cache for the page's r config and print its manifest
"""
import contextlib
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
ROOT = '/home/joe/thecodes/optimus9/orchestration/.rpl_cache/fdm3_q'   # beside fdm3_htf and fdm3_r
QUAD = 4                                         # HIS 1127 *"quadruple the configs"*, on 1/4 of the TF
COLUMNS = {'qws120': 30, 'qws240': 60}           # HIS 1127 his two columns, name -> their TF in minutes (120/4, 240/4)
UNDER = 5                                        # towards/away's lines under a line (ta_knobs UNDER), asserted on use
TFS = sorted({u for m in COLUMNS.values() for u in range(m - UNDER, m + 1)})   # 25..30, 55..60 minutes
ROLES = ('r', 'Mage', 'x', 'e')


def qname(m):
    """The q line's name for a TF of `m` minutes: 'qws' + 4 x m. -> str."""
    return 'qws%d' % (QUAD * int(m))


def names():
    """Every line this cache holds. -> sorted list."""
    return sorted(qname(m) + role for m in TFS for role in ROLES)


def _quad_bb(spec):
    """A BB%B spec with its length x4 and its multiplier kept - HIS 1127 *"Lengths x4, mults kept"*. -> tuple."""
    kind, n, mult, src = spec
    assert kind == 'bb', spec
    return (kind, QUAD * int(n), float(mult), src)


def specs(cfg):
    """{role: (base spec, quad spec, mode)} for the page's r config `cfg`. -> dict."""
    import ln
    import fdm3_r_cache as RCC
    import fdm3_htf_lines as HL
    k_len, rsi, stc = RCC.parse(cfg)
    es, em = HL.e_spec()
    out = {'r': (RCC._kline(k_len, rsi, stc).as_tuple(), RCC._kline(QUAD * k_len, QUAD * rsi, QUAD * stc).as_tuple(),
                 'emerging')}
    for role, (sp, mode) in (('Mage', ln.SPEC['Mage']), ('x', ln.SPEC['x']), ('e', (es, em))):
        assert mode == 'emerging', (role, mode)
        out[role] = (tuple(sp), _quad_bb(tuple(sp)), mode)
    return out


def path(cfg):
    """The cache directory for an r config on this tape. -> str."""
    import ln
    import fdm3_r_cache as RCC
    k_len, rsi, stc = RCC.parse(cfg)
    return os.path.join(ROOT, 'q%d_k%d_rsi%d_stc%d_em%d_n%d' % (QUAD, QUAD * k_len, QUAD * rsi, QUAD * stc, ln.EM, ln.N))


def build(cfg):
    """Build names() at the quad configs in memory and write them to path(cfg). -> manifest dict."""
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
        'build reads the process\'s own ws30 lines as its control, so nothing may redirect them'
    sp = specs(cfg)
    ovr = {}
    for m in TFS:
        for role in ROLES:
            ovr[qname(m) + role] = override(m * 60, *sp[role][1:])
    for role in ROLES:
        ovr['ws30%s_control' % role] = override(1800, sp[role][0], sp[role][2])
    t0 = time.time()
    with Jig(ln.EM, hours=HOURS, warmup=WARMUP, overrides=ovr) as j:
        assert len(j.ts) >= ln.N and (np.asarray(j.ts, np.int64)[:ln.N] == ln.ts).all(), 'the line grid is off the tape'
        got = {n: np.asarray(j.W.line(n), float)[:ln.N] for n in ovr}
    #   THE CONTROL: ws30 of each role at the BASE config, against what this process reads today
    RCC.use(cfg)
    try:
        ref = {'r': np.asarray(ln.line('ws30r'), float), 'Mage': np.asarray(ln.line('ws30Mage'), float),
               'x': np.asarray(ln.line('ws30x'), float), 'e': np.asarray(WSE.lines()[30], float)}
    finally:
        ln.R_DIR = None
    ctl = {}
    for role in ROLES:
        c = got.pop('ws30%s_control' % role)
        same = (np.isnan(c) == np.isnan(ref[role])).all() and np.nanmax(np.abs(c - ref[role])) == 0.0
        assert same, 'the ws30%s control does not match the array this process reads - this build cannot be trusted' % role
        ctl[role] = 'ws30%s at %s built in the same Jig = the one this process reads, max diff 0' % (role, sp[role][0])
    d = path(cfg)
    tmp = d + '.part'
    os.makedirs(tmp, exist_ok=False)
    for n in got:
        np.save(os.path.join(tmp, n + '.npy'), got[n])
    man = {'cfg': str(cfg), 'quad': QUAD, 'columns': COLUMNS, 'tfs_min': TFS, 'under': UNDER,
           'specs': {k: {'base': list(v[0]), 'quad': list(v[1]), 'mode': v[2]} for k, v in sp.items()},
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
        'the q line cache is off this tape'
    sp = specs(cfg)
    assert {k: (tuple(v['base']), tuple(v['quad']), v['mode']) for k, v in man['specs'].items()} == \
        {k: (tuple(v[0]), tuple(v[1]), v[2]) for k, v in sp.items()}, 'the q line cache was built on other configs'
    assert sorted(man['nansum']) == names(), 'the q line cache does not hold the lines this page reads'
    for n in names():
        a = np.load(os.path.join(d, n + '.npy'), mmap_mode='r')
        assert len(a) == ln.N and float(np.nansum(a)) == man['nansum'][n] and int(np.isnan(a).sum()) == man['nan'][n], \
            '%s in the q line cache has changed' % n
    return man


def use(cfg):
    """Build the cache if it is missing, and check it. -> (directory, manifest, built now). Nothing is redirected
    until active()."""
    import ln
    import ta_knobs as TK
    assert int(TK.UNDER) == UNDER, ('towards/away reads %d lines under, this cache was built for %d' % (TK.UNDER, UNDER))
    d, built = path(cfg), False
    if not os.path.isdir(d):
        keep = ln.X_DIR, ln.R_DIR
        ln.X_DIR = ln.R_DIR = None
        try:
            build(cfg)
        finally:
            ln.X_DIR, ln.R_DIR = keep
        built = True
    return d, check(cfg), built


@contextlib.contextmanager
def active(cfg):
    """Inside: ws{m}{role} for every m in TFS reads the QUAD line, and v4_ws_e / v4_lift_e start with empty per-TF
    caches. Everything is put back on exit."""
    import ln
    import v4_ws_e as WSE
    import v4_lift_e as LE
    d = path(cfg)
    keep = ln.ALIAS, WSE._XLINES, LE._EP
    ln.ALIAS = dict(keep[0] or {}, **{'ws%d%s' % (m, role): os.path.join(d, qname(m) + role + '.npy')
                                       for m in TFS for role in ROLES})
    WSE._XLINES, LE._EP = {}, {}
    try:
        yield
    finally:
        ln.ALIAS, WSE._XLINES, LE._EP = keep


if __name__ == '__main__':
    sys.path.insert(0, '/home/joe/thecodes/docs/octo-freedom/1109_towards_away')
    import fdm3_knobs as FK
    t0 = time.time()
    d, man, built = use(FK.ORACLE_R_CFG)
    print('%s %s in %.1f s' % ('BUILT' if built else 'checked', d, time.time() - t0))
    for k, v in man['specs'].items():
        print('%-5s base %s -> quad %s, %s' % (k, v['base'], v['quad'], v['mode']))
    for n in names():
        print('%-10s NaN bars %d' % (n, man['nan'][n]))
    for k, v in man['control'].items():
        print('control %s: %s' % (k, v))
