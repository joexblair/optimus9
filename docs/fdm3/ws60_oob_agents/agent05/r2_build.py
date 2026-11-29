"""round 2 (agent05): build one candidate's calls (row, kind) from its AUTHOR's own code, both tables.

python3 r2_build.py <name>   -> prints '@@JSON@@' + {'1min': {'ts0', 'n', 'P': [[row, kind], ...]}, '3min': {...}}

Every author module is imported from my scratch COPY of the agents' tree (TREE), whose hard-coded paths point at the
copy, so nothing an author's code writes can land in another agent's folder. Bytecode writing is off. No author ledger
or run function is called (r1_extract.py's capture is reused for the C-ids).

names:
  C<n>            the C-id, from its author's builder (r1_extract.get)
  A01NEW1/2       agent01/r1/new.py NEW['NEW1'] / NEW['NEW2']                (= C51 / C63, C52 / C64)
  C53             agent03: C11's calls through agent03's chat1_seam.filt(d, calls, chat1_seam.intent(d))
  C53w:a,b        the same with the post-seam window read at a and b minutes after hh:00 (C53 = 5,10)
  C41c            agent04/chat1/c41_causal.f_c (C41 with both seam-step thresholds as a running median)
  C48c4           agent04/chat1/c48_causal.gen_c                            (= C56)
  C48c8           agent08/c48_causal.py, run in the copy, its capt/C48c.json  (= C59)
  K41:<key>=<v>   C41c with ONE knob changed (keys: dep, dpk, maxage, lo, maxa, m30, m15, sym15). Defaults are C41's:
                  dep 35, dpk 35, maxage 240, lo 30, maxa 120, m30 1.0, m15 1.0, sym15 0
"""
import json
import os
import subprocess
import sys

sys.dont_write_bytecode = True
TREE = os.environ.get('A05_TREE', '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/tree2')
os.environ['A05_ROOT'] = TREE
sys.path.insert(0, os.path.join(TREE, 'agent05'))
import r1_extract as X  # noqa: E402  (the copy's r1_extract; ROOT = TREE)

X.ROOT = TREE


def enter(folder):
    here = os.path.join(TREE, folder)
    os.chdir(here)
    sys.path.insert(0, here)
    sys.path.insert(1, TREE)
    return here


def pack(d, P):
    return {'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms'])), 'P': sorted(set((int(a), X.norm(b)) for a, b in P))}


def a01new(which):
    here = enter('agent01')
    sys.path.insert(0, os.path.join(here, 'r1'))
    import h2
    import new as N
    out = {}
    for k in ('1min', '3min'):
        d = h2.load(k)
        out[k] = pack(d, N.NEW[which](d))
    return out


def a01_jump(which, th):
    """agent01's band part with the seam jump read against a threshold th instead of 0: a trough needs ws60r's last
    60-min seam jump > th, a peak < -th (th = 0 is agent01's own fj). which: C1 (fence on ws3r), NEW1 (fence on the five
    lines), NEW2 (fence on ws3r ws10r ws15r ws30r). Every call armed (agent01 h5.arm_filter)."""
    here = enter('agent01')
    sys.path.insert(0, os.path.join(here, 'r1'))
    import h2
    import h5
    import new as N
    fl = {'C1': ('ws3r',), 'NEW1': N.L5, 'NEW2': ('ws3r', 'ws10r', 'ws15r', 'ws30r')}[which]

    def fj(d, e, T):
        s = h5.last_step(d, 'ws60r', 60)[T]
        return (e['kind'] == 'trough' and s > th) or (e['kind'] == 'peak' and s < -th)
    out = {}
    for k in ('1min', '3min'):
        d = h2.load(k)
        P = h5.arm_filter(d, N.fence_on(d, fl) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj))
        out[k] = pack(d, P)
        if th == 0 and which != 'C1':
            assert out[k]['P'] == pack(d, N.NEW[which](d))['P'], 'jump th 0 differs from agent01 ' + which
    return out


def c53(win=(5.0, 10.0)):
    c11 = X.get('C11')                      # leaves cwd / sys.path at agent03
    import numpy as np
    import h3
    import data as D
    import chat1_seam as Q
    out = {}
    for k in ('1min', '3min'):
        d = h3.get(k)
        assert c11[k]['ts0'] == int(d['ts_ms'][0]) and c11[k]['n'] == len(d['ts_ms'])
        if win == (5.0, 10.0):
            read = Q.intent(d)
        else:                                   # agent03's intent() with the two minute marks moved
            s = np.flatnonzero(D.seam_in_row(d, 60)); w = d['ws60r']; ms = D.minutes_since_seam(d, 60)
            sir = D.seam_in_row(d, 60)
            read = np.full(d['n'], np.nan); cur = np.nan; known = {}
            for a in s:
                r5 = [i for i in range(a, min(a + 20, d['n'])) if ms[i] <= win[0] and (i == a or not sir[i])]
                r10 = [i for i in range(a, min(a + 20, d['n'])) if ms[i] <= win[1] and (i == a or not sir[i])]
                if r5 and r10 and r10[-1] > r5[-1]:
                    known[r10[-1]] = w[r10[-1]] - w[r5[-1]]
            for t in range(d['n']):
                if t in known:
                    cur = known[t]
                read[t] = cur
        P = Q.filt(d, [(int(a), b) for a, b in c11[k]['P']], read)
        out[k] = pack(d, P)
    return out


def c41c_knob(kw):
    enter('agent09')
    import io
    _o = sys.stdout; sys.stdout = io.StringIO()
    import numpy as np
    import common as C
    import h9
    import s3
    import s4
    import idea62
    sys.path.insert(0, os.path.join(TREE, 'agent04', 'chat1'))
    import c41_causal as CC
    sys.stdout = _o
    p = dict(dep=35, dpk=35, maxage=240, lo=30, maxa=120, m30=1.0, m15=1.0, sym15=0)
    p.update(kw)

    def base80(d):                                 # idea80.mk(dpk, lo), with the trough depth and maxage exposed
        g = C.both_and(s3.g47(d, p['dep'], p['maxage'], p['dpk']), idea62.gmin(d, p['lo']))
        X15 = h9.both(h9.ext_stretch, d['ws15r'])
        out = []
        for k, kd in s4.mk_agree(d, g):
            if kd == 'under23' or p['sym15']:
                q = h9.last_ext_before(X15, k)
                want = 'peak' if kd == 'under23' else 'trough'
                if q is None or q['ext'] != want:
                    continue
            out.append((k, kd))
        return out

    def f89(d):                                    # idea89.mk(base, maxa)
        a10, _ = h9.side_age(d['ws10r']); m = h9.STEP_MIN[d['k']]
        R10 = {(z['k'], z['kind']) for z in h9.both(h9.ext_stretch, d['ws10r'])}
        return s4.filt(base80(d), lambda k, kd: kd == 'over77' or (k, kd) in R10 or a10[k] * m <= p['maxa'])

    def blk(base_f, line, mult):                   # agent04's causal seam-step block, threshold x mult
        def f(d):
            P = base_f(d)
            if mult == float('inf'):
                return P
            J = s4.jump_at(d, line); M = CC.run_med(d, line) * mult
            return s4.filt(P, lambda k, kd: J[k] * s4.kind_sign(kd) >= -M[k])
        return f

    f = blk(blk(f89, 'ws30r', p['m30']), 'ws15r', p['m15'])
    out = {}
    for k in ('1min', '3min'):
        d = h9.load(k)
        out[k] = pack(d, f(d))
        if not kw:                                 # the default must be agent04's own f_c, row for row
            assert out[k]['P'] == pack(d, CC.f_c(d))['P'], 'K41 default differs from agent04 f_c'
    return out


def c41c():
    enter('agent09')
    import io
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h9
    sys.path.insert(0, os.path.join(TREE, 'agent04', 'chat1'))
    import c41_causal as CC
    sys.stdout = _o
    return {k: pack(h9.load(k), CC.f_c(h9.load(k))) for k in ('1min', '3min')}


def c48c4():
    enter('agent10')
    import io
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h10
    sys.path.insert(0, os.path.join(TREE, 'agent04', 'chat1'))
    import c48_causal as CC
    sys.stdout = _o
    out = {}
    for k in ('1min', '3min'):
        d = h10.load(k)
        i, kk = CC.gen_c(d)
        out[k] = pack(d, list(zip(i.tolist(), kk.tolist())))
    return out


def c48c8():
    here = os.path.join(TREE, 'agent08')
    subprocess.run([sys.executable, '-B', 'c48_causal.py'], cwd=here, capture_output=True, text=True, check=True)
    z = json.load(open(os.path.join(here, 'capt', 'C48c.json')))
    enter('agent10')
    import io
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h10
    sys.stdout = _o
    return {k: pack(h10.load(k), z[k]['preds']) for k in ('1min', '3min')}


def a10_turnbase(lines):
    """every turn-rule (dp 10) extremum of the named lines, no condition (agent10 i52.base on its own FAST set)."""
    enter('agent10')
    import io
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h10
    import h10y as Y10
    sys.stdout = _o
    out = {}
    for k in ('1min', '3min'):
        d = h10.load(k)
        i, kk, r, v, l = Y10.ex_rows(d, tuple(lines), rule='turn')
        out[k] = pack(d, list(zip(i.tolist(), kk.tolist())))
    return out


def a10_turn(lines=None, dp=10.0):
    """agent10 i52.gen (turn rule dp 10, ws60r beyond the far fence); lines=None is agent10's own FAST set
    (ws3r ws5r ws10r), else the same rule on the named subset (round 3)."""
    enter('agent10')
    import io
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h10
    import h10x as X10
    import h10y as Y10
    import i52
    sys.stdout = _o
    out = {}
    for k in ('1min', '3min'):
        d = h10.load(k)
        if lines is None and dp == 10.0:
            i, kk = i52.gen(d)
        else:
            i, kk, r, v, l = Y10.ex_rows(d, tuple(lines or X10.FAST), rule='turn', dp=dp)
            m = X10.beyond(d, i, kk)
            i, kk = i[m], kk[m]
        out[k] = pack(d, list(zip(i.tolist(), kk.tolist())))
    return out


def build(name):
    if name == 'A10i52':
        return a10_turn()
    if name.startswith('A10i52L:'):
        return a10_turn(name[8:].split(','))
    if name.startswith('A10turnbase:'):
        return a10_turnbase(name[12:].split(','))
    if name.startswith('A10i52dp:'):                # A10i52dp:<dp>[:<lines>]  (round 3 knob test)
        parts = name.split(':')
        return a10_turn(parts[2].split(',') if len(parts) > 2 else None, float(parts[1]))
    if name in ('A01NEW1', 'A01NEW2'):
        return a01new(name[3:])
    if name.startswith('J01:'):                    # J01:<C1|NEW1|NEW2>:<th>
        _, which, th = name.split(':')
        return a01_jump(which, float(th))
    if name == 'C53':
        return c53()
    if name.startswith('C53w:'):
        a, b = map(float, name[5:].split(','))
        return c53((a, b))
    if name == 'C41c':
        return c41c()
    if name == 'C48c4':
        return c48c4()
    if name == 'C48c8':
        return c48c8()
    if name.startswith('K41'):
        kw = {}
        if ':' in name:
            for part in name.split(':', 1)[1].split(','):
                kk, v = part.split('=')
                kw[kk] = float(v)
        return c41c_knob(kw)
    return X.get(name)


if __name__ == '__main__':
    import io
    o = sys.stdout
    sys.stdout = io.StringIO()
    try:
        r = build(sys.argv[1])
    finally:
        sys.stdout = o
    print('@@JSON@@' + json.dumps(r))
