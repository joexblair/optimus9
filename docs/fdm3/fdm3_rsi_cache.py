"""The RSI under every oracle column's r line - what HIS 1205 top line prints.

HIS 1205: *"if I'm reading you correctly, we can augment the top line data using the stoch rsi line's rsi values,
which will give us the precision we need to target the market's peaks and troughs"* / *"we'll update the top row for
both ltf and htf oracle"*. The top line's rule is docs/fdm3/fdm3_extremum.py; this module only hands it the RSI.

    the producer  rsi_d of IndicatorComputer.f_k_pin - HIS 1108 `fdm2-rline-enhance` producer, read through
                  BiasWindow.pin, so it is on the Jig's event tape and remap, the same tape the r line itself is on.
                  rsi_d is the RSI of the candle that is forming, at each 5 s bar - the RSI the stoch reads
    the columns   every column of both pages: g15, g30, ws1..ws15 (fdm3-ltf-oracle) and ws20..ws30, ws45, ws60, ws90,
                  ws120, ws240, qws120, qws240 (fdm3-htf-oracle), each at the r config its own r line is built on
    the control   the same Jig builds each column's r line, which must equal the array the page reads for that
                  column's r (the r, htf, g and q caches), max diff 0 - or the build refuses. On every load the
                  manifest's per-column sums and the tape are asserted again
    the arrays    one .npy per column under ROOT, beside the r caches. Nothing else is written

usage: fdm3_rsi_cache.py 6,6,9      build (or check) the cache for that config and print its manifest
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
ROOT = '/home/joe/thecodes/optimus9/orchestration/.rpl_cache/fdm3_rsi'   # beside fdm3_r, fdm3_htf, fdm3_q, fdm3_g
LTF_COLUMNS = ['g15', 'g30'] + ['ws%d' % t for t in range(1, 16)]
HTF_COLUMNS = ['ws%d' % t for t in (20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 45, 60, 90, 120, 240)] + ['qws120', 'qws240']
COLUMNS = LTF_COLUMNS + HTF_COLUMNS


def _mods():
    _e = sys.stderr; sys.stderr = io.StringIO()
    try:
        import ln
        import fdm3_r_cache as RCC
        import fdm3_htf_lines as HL
        import fdm3_q_lines as QL
        import fdm3_g_lines as GL
        from optimus9.compute.line_config import override
    finally:
        sys.stderr = _e
    return ln, RCC, HL, QL, GL, override


def spec(col, cfg):
    """The override a column's r line is built with - each r cache's own call, by name. -> tuple."""
    ln, RCC, HL, QL, GL, override = _mods()
    k_len, rsi, stc = RCC.parse(cfg)
    if col in QL.COLUMNS:                                   # HIS 1127 the quad config on 1/4 of the TF
        m = QL.COLUMNS[col]
        return override(m * 60, *QL.specs(cfg)['r'][1:])
    if col in GL.COLUMNS:                                   # HIS 1127 g15 / g30, seconds
        return override(int(GL.COLUMNS[col]), *GL.specs(cfg)['r'])
    return override(int(col[2:]) * 60, RCC._kline(k_len, rsi, stc).as_tuple(), 'emerging')


def ref_path(col, cfg):
    """The file the page reads this column's r line from. -> str."""
    ln, RCC, HL, QL, GL, override = _mods()
    if col in QL.COLUMNS:
        return os.path.join(QL.path(cfg), QL.qname(QL.COLUMNS[col]) + 'r.npy')
    if col in GL.COLUMNS:
        return os.path.join(GL.path(cfg), GL.fname(GL.COLUMNS[col], 'r') + '.npy')
    t = int(col[2:])
    return os.path.join(RCC.path(cfg) if t <= 30 else HL.path(cfg), 'ws%dr.npy' % t)


def path(cfg):
    """The cache directory for an r config on this tape. -> str."""
    ln, RCC = _mods()[:2]
    k_len, rsi, stc = RCC.parse(cfg)
    return os.path.join(ROOT, 'k%d_rsi%d_stc%d_close_em%d_n%d' % (k_len, rsi, stc, ln.EM, ln.N))


def build(cfg):
    """Build every column's RSI in one Jig and write them to path(cfg). -> manifest dict."""
    ln = _mods()[0]
    _e = sys.stderr; sys.stderr = io.StringIO()
    try:
        from optimus9.orchestration.build_ws_lines import HOURS, WARMUP
        from optimus9.analysis.jig import Jig
    finally:
        sys.stderr = _e
    ovr = {'rsi_' + c: spec(c, cfg) for c in COLUMNS}
    for c in COLUMNS:
        assert os.path.exists(ref_path(c, cfg)), 'no r line on disk for %s - build its r cache first' % c
    t0, got, ctl = time.time(), {}, {}
    _s = sys.stderr; sys.stderr = io.StringIO()
    try:
        with Jig(ln.EM, hours=HOURS, warmup=WARMUP, overrides=ovr) as j:
            assert len(j.ts) >= ln.N and (np.asarray(j.ts, np.int64)[:ln.N] == ln.ts).all(), 'the RSI grid is off the tape'
            for c in COLUMNS:
                pn, rsi_d = j.W.pin('rsi_' + c)
                r = np.asarray(j.W.line('rsi_' + c), float)[:ln.N]
                ref = np.asarray(np.load(ref_path(c, cfg), mmap_mode='r'), float)[:ln.N]
                #   THE CONTROL: this Jig's r line is the r line the page reads for this column, exactly
                assert len(ref) == ln.N and (np.isnan(r) == np.isnan(ref)).all() and np.nanmax(np.abs(r - ref)) == 0.0, \
                    'the %s r line built with its RSI is not the one the page reads - this build cannot be trusted' % c
                ctl[c] = 'r line = %s, max diff 0' % os.path.relpath(ref_path(c, cfg), ROOT)
                got[c] = np.asarray(rsi_d, float)[:ln.N]
    finally:
        sys.stderr = _s
    d = path(cfg)
    tmp = d + '.part'
    os.makedirs(tmp, exist_ok=False)
    for c in COLUMNS:
        np.save(os.path.join(tmp, c + '.npy'), got[c])
    man = {'cfg': str(cfg), 'specs': {c: repr(ovr['rsi_' + c]) for c in COLUMNS}, 'columns': COLUMNS,
           'em': int(ln.EM), 'hours': int(HOURS), 'warmup': int(WARMUP), 'n': int(ln.N),
           'ts0': int(ln.ts[0]), 'ts1': int(ln.ts[-1]),
           'nansum': {c: float(np.nansum(got[c])) for c in COLUMNS}, 'nan': {c: int(np.isnan(got[c]).sum()) for c in COLUMNS},
           'control': ctl, 'built_s': round(time.time() - t0, 1), 'built_at': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())}
    json.dump(man, open(os.path.join(tmp, 'manifest.json'), 'w'), indent=1)
    os.rename(tmp, d)
    return man


def check(cfg):
    """Read path(cfg)'s manifest and assert it is this config on this tape, column by column. -> manifest dict."""
    ln = _mods()[0]
    d = path(cfg)
    man = json.load(open(os.path.join(d, 'manifest.json')))
    assert man['n'] == ln.N and man['em'] == ln.EM and man['ts0'] == int(ln.ts[0]) and man['ts1'] == int(ln.ts[-1]), \
        'the fdm3 RSI cache is off this tape'
    assert man['columns'] == COLUMNS and man['cfg'] == str(cfg), 'the fdm3 RSI cache does not hold these columns'
    for c in COLUMNS:
        a = np.load(os.path.join(d, c + '.npy'), mmap_mode='r')
        assert len(a) == ln.N and float(np.nansum(a)) == man['nansum'][c] and int(np.isnan(a).sum()) == man['nan'][c], \
            '%s in the fdm3 RSI cache has changed' % c
    return man


def use(cfg):
    """Build the cache if it is missing, check it. -> (directory, manifest, built now)."""
    d, built = path(cfg), False
    if not os.path.isdir(d):
        build(cfg)
        built = True
    return d, check(cfg), built


def load(cfg, col):
    """One column's RSI at every 5 s bar of the tape. -> float array (np.load, so a page records the file it read)."""
    return np.asarray(np.load(os.path.join(path(cfg), col + '.npy')), float)


if __name__ == '__main__':
    os.chdir(V4)                               # the tape is cwd-sensitive
    t0 = time.time()
    d, man, built = use(sys.argv[1])
    print('%s %s in %.1f s (tape bars %d)' % ('BUILT' if built else 'checked', d, time.time() - t0, man['n']))
    for c in COLUMNS:
        print('%-7s NaN bars %-6d %s' % (c, man['nan'][c], man['control'][c]))
