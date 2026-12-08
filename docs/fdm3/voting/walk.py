"""walk.py: every voter of his 1204/1205 voting sheet at an fdm3-ltf-oracle row, LONG trade, from 8793 / 8796's served rows.
His rulings: divpm-r-diff -N + lines under 0 (ltf-lo ws3-7, ltf-hi ws8-15, htf-lo ws20-29; geq30 divpm dropped);
last-1r-diff = the r line less the sameside line's last value, slack 0 (fdm3 knobs), the reductive count = lines with a
plus diff, vote = minus it; geq30 last-1r -1 when any of ws30/45/60/90/120 is reductive (ws240 dropped 1206); the lookback voters count
each line once over the fdm3 knob lookbacks. The htf row = the 1-minute row holding the ltf row (his sheet).
MINE: a 0.0 last-1r diff has no plus sign, so it is not reductive; a lookback holds the row exactly that far back."""
import json, sys, time, calendar, urllib.request
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3')
import fdm3_knobs as K
assert K.RULED_OK
import fdm3_walk_knobs as WK
assert WK.RULED_OK or WK.EXPERIMENT
U = lambda ms: time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(ms // 1000))
MS = lambda T: calendar.timegm(time.strptime(T, '%Y-%m-%d %H:%M:%S')) * 1000
M = {p: json.load(urllib.request.urlopen('http://127.0.0.1:%d/meta' % p)) for p in (8793, 8796)}
_cache = {}
SIDE = globals().get('SIDE', 1)                                   # the trade: +1 LONG (flip 1), -1 SHORT (flip 0) - an input
assert SIDE in (1, -1)
def block(P, a, n, side=None):
    sd = SIDE if side is None else side; key = (P, a, n, sd)
    if key not in _cache:
        m = M[P]
        _cache[key] = np.frombuffer(urllib.request.urlopen('http://127.0.0.1:%d/rows?start=%d&count=%d&flip=%d' % (P, a, n, 1 if sd > 0 else 0)).read(),
                                    np.int8).reshape(n, m['stride'])
    return _cache[key]
def rows_upto(P, i, n):
    """-> the n rows ending at row i (inclusive), oldest first."""
    return block(P, i - n + 1, n)
i16 = lambda R, off: (R[:, off].astype(np.int64) & 255) | (R[:, off + 1].astype(np.int64) << 8)
LTF_WS = ['ws%d' % t for t in range(1, 16)]
HTF_WS = ['ws%d' % t for t in range(20, 31)] + ['ws45', 'ws60', 'ws90', 'ws120', 'ws240']     # his 1205 *"ignore qws for now"*
GEQ30 = ['ws30', 'ws45', 'ws60', 'ws90', 'ws120']          # his 1206 *"drop ws240 from the geq30 lines"*; qws never in
#   HIS 1207 *"create two columns next to marks, one will count the htf stalls, and the other will count the ltf(hband) stalls"*:
#   a line stalls when its two fdm3-last-good-r lines (sameside, counterside) print the same THIRD (newest) value - his
#   *"many of the "last ws1r up" and "last ws1r down" values match on their third values"*, checked against his 2026-09-01
#   07:16:00 list (12 of 12). htf = ws20..30, ws45, 60, 90, 120, 240 (qws left out: his 1205 *"ignore qws for now"*, and his
#   07:16 list left out the 2 qws that matched); ltf hband = ws8..15. MINE: read on the row's own trade, at the ltf row and the
#   1-minute htf row holding it (as every voter); a "-" (no capture) in either line is not a stall.
STALL_LTF = ['ws%d' % t for t in range(8, 16)]
def stall_counts(T, side=None):
    """-> (htf stalls, ltf hband stalls) at row time T on trade `side` (+1 LONG / -1 SHORT; default SIDE)."""
    ms = MS(T); out = []
    for P, names in ((8796, HTF_WS), (8793, STALL_LTF)):
        m = M[P]; j = (ms - m['t0']) // m['step']; row = block(P, j, 1, side)[0]; L = m['lgslots']; k = 0
        for n in names:
            c = m['lines'].index(n); a = int(row[m['lg'] + 2 * L * c + L - 1]) & 255; b = int(row[m['lg'] + 2 * L * c + 2 * L - 1]) & 255
            k += a == b and a != 255
        out.append(k)
    return tuple(out)
def lookback_count(P, i, names, bits, L):
    m = M[P]; n = int(round(L * 60000 / m['step'])) + 1
    R = rows_upto(P, i, n)
    X = (R[:, m['xc'] + np.array([m['lines'].index(x) for x in names])].astype(np.int64) & bits) != 0
    return int(X.any(0).sum())
RSI_BANDS = dict(RHL=(8796, ['ws%d' % t for t in range(20, 30)]), RG=(8796, GEQ30),
                 RLL=(8793, ['ws%d' % t for t in range(3, 8)]), RLH=(8793, ['ws%d' % t for t in range(8, 16)]))
def rsi_aligned(T, detail=False):
    """HIS 1207 htf-lo / geq30 / ltf-lo / ltf-hi rsi aligned: -1 when the band's RSI top line plots mostly up (LONG) / down
    (SHORT) over the last RSI_ALIGNED_ROWS rows of its page (the htf row holding T on 8796, T's row on 8793), else 0."""
    out, det = {}, {}
    for k, (P, names) in RSI_BANDS.items():
        m = M[P]; NL = len(m['lines']); wid = (m['lg'] - m['ev']) // NL; assert wid == 4 and wid * NL == m['lg'] - m['ev']
        j = (MS(T) - m['t0']) // m['step']; R = rows_upto(P, j, WK.RSI_ALIGNED_ROWS).astype(np.int64) & 255
        up = dn = 0; per = {}
        for ln in names:
            o = m['ev'] + wid * m['lines'].index(ln); v = [int(r[o] | (r[o + 1] << 8)) for r in R]
            if 65535 in v: per[ln] = (None, '-'); continue
            d = 'down' if all(a > b for a, b in zip(v, v[1:])) else 'up' if all(a < b for a, b in zip(v, v[1:])) else 'neither'
            up += d == 'up'; dn += d == 'down'; per[ln] = ([x / 100 for x in v], d)
        hit = (up if SIDE > 0 else dn) > WK.RSI_ALIGNED_MOST * len(names)     # LONG mostly up / SHORT mostly down
        out[k] = -1 if hit else 0; det[k] = dict(up=up, down=dn, n=len(names), lines=per)
    return (out, det) if detail else out
def voters(T):
    ms = MS(T)
    i = (ms - M[8793]['t0']) // M[8793]['step']; assert M[8793]['t0'] + i * M[8793]['step'] == ms
    j = (ms - M[8796]['t0']) // M[8796]['step']                       # the htf row holding it
    (ltp, lt), (htp, ht) = rows_upto(8793, i, 2), rows_upto(8796, j, 2)     # the row directly above, the row
    note = {'none': 0, 'zero': 0, 'tie': []}
    def rdv(m, row, names):
        out = []
        for n in names:
            v = int(row[m['rd'] + m['rdlines'].index(n)])
            out.append(None if v == m['rdnone'] else v)
        return out
    def rd(m, row, prow, names, tag):
        out = rdv(m, row, names)
        note['none'] += sum(x is None for x in out)
        down = False
        if WK.DIVPM_PLUS0_READ:                                       # his 1206: +0 takes the row's direction, line by line
            prev = rdv(m, prow, names)
            dn = sum(p is not None and c is not None and p > c for p, c in zip(prev, out))
            up = sum(p is not None and c is not None and p < c for p, c in zip(prev, out))
            down = (dn > up if SIDE > 0 else up > dn) or (dn == up and WK.DIVPM_PLUS0_TIE_DOWN == 1)   # SHORT: +0 counts with the rise
            if dn == up and any(c == 0 for c in out): note['tie'].append((tag, dn, up))
        return -len(out) + sum(x is not None and (x * SIDE < 0 or (x == 0 and down)) for x in out)       # SHORT: lines over 0
    def l1(m, row, names, geq=False):
        red = 0
        for n in names:
            c = m['lines'].index(n)
            r10 = (int(row[m['rl'] + 2 * c]) & 255) | (int(row[m['rl'] + 2 * c + 1]) << 8)
            cap = int(row[m['lg'] + 2 * m['lgslots'] * c + m['lgslots'] - 1]) & 255     # sameside, last value
            if r10 == -32768 or cap == 255: note['none'] += 1; continue
            d = r10 / 10 - cap
            slack = K.LAST1R_SLACK_LTF if m is M[8793] else K.LAST1R_SLACK_HTF
            if d == 0: note['zero'] += 1
            red += d * SIDE > 0 and d * SIDE >= slack                 # SHORT: a minus diff is reductive
        return (-1 if red else 0) if geq else -red
    mL, mH = M[8793], M[8796]
    v = {}
    v['D'] = rd(mH, ht, htp, ['ws%d' % t for t in range(20, 30)], 'D')
    v['E'] = 0                                                        # his *"geq30 divpm-r-diff is dropped as a voter"*
    v['F'] = l1(mH, ht, ['ws%d' % t for t in range(20, 30)])
    v['G'] = l1(mH, ht, GEQ30, geq=True)
    n = int(round(K.LOOKBACK_WS5_10_15_OOB * 60000 / mL['step'])) + 1
    R = rows_upto(8793, i, n)
    oob = (lambda r: (r != -32768) & (r > 850)) if SIDE > 0 else (lambda r: (r != -32768) & (r < 150))     # SHORT: under 15
    v['H'] = int(sum(oob(np.where(i16(R, mL['rl'] + 2 * mL['lines'].index(x)) >= 32768, i16(R, mL['rl'] + 2 * mL['lines'].index(x)) - 65536,
                                  i16(R, mL['rl'] + 2 * mL['lines'].index(x)))).any() for x in ('ws5', 'ws10', 'ws15')))
    v['I'] = lookback_count(8796, j, HTF_WS, 4, K.LOOKBACK_HTF_AW_FLIP)
    v['J'] = lookback_count(8796, j, HTF_WS, 96, K.LOOKBACK_HTF_B9_JUMP)
    v['K'] = lookback_count(8796, j, ['ws%d' % t for t in range(20, 31)], 1, K.LOOKBACK_HTF_X_CROSS)
    n = int(round(K.LOOKBACK_VWAP * 60000 / mH['step'])) + 1
    R = rows_upto(8796, j, n)
    x = i16(R, mH['vw'] + mH['vwn'] * mH['vwtfs'].index(K.VOTE_VWAP_TF) + mH['vwlay']['pct'] + 2 * (3 if SIDE > 0 else 2))    # hi u (long) / lo l (short)
    x = np.where(x >= 32768, x - 65536, x)
    v['L'] = int(((x != -32768) & (x * SIDE > 0)).any())             # his *"high for long, low for short"*: SHORT lo l under 0
    v['M'] = rd(mL, lt, ltp, ['ws%d' % t for t in range(3, 8)], 'M')
    v['N'] = rd(mL, lt, ltp, ['ws%d' % t for t in range(8, 16)], 'N')
    v['O'] = l1(mL, lt, ['ws%d' % t for t in range(3, 8)])
    v['P'] = l1(mL, lt, ['ws%d' % t for t in range(8, 16)])
    v['Q'] = lookback_count(8793, i, LTF_WS, 4, K.LOOKBACK_LTF_AW_FLIP)
    v['R'] = lookback_count(8793, i, LTF_WS, 96, K.LOOKBACK_LTF_B9_JUMP)
    v['S'] = lookback_count(8793, i, ['ws%d' % t for t in range(2, 16)], 1, K.LOOKBACK_LTF_X_CROSS)
    #   HIS 1207 'mixed-geq30 + hband-r-rev' (weight 8): +1 when ws10 AND ws15 are pegged on the target side (under 8 SHORT /
    #   over 92 LONG), >= 2 of ws20-29 sit in the target-side oob (under 15 / over 85), ws1 AND ws2 are out of that oob, and
    #   >= 1 geq30 last 1r diff points away from the target side (SHORT up / LONG down); else 0. At the row, no hold.
    def r10(m, row, n):
        c = m['lines'].index(n); x = (int(row[m['rl'] + 2 * c]) & 255) | (int(row[m['rl'] + 2 * c + 1]) << 8)
        return None if x == -32768 else x
    tgt = (lambda x, f: x is not None and x > 1000 - f) if SIDE > 0 else (lambda x, f: x is not None and x < f)    # r x10, fence x10
    peg = all(tgt(r10(mL, lt, n), 10 * WK.MGH_PEG_FENCE) for n in ('ws10', 'ws15'))
    hlo = sum(tgt(r10(mH, ht, n), 150) for n in ['ws%d' % t for t in range(20, 30)]) >= WK.MGH_HTF_LO_MIN
    out = all(r10(mL, lt, n) is not None and not tgt(r10(mL, lt, n), 150) for n in ('ws1', 'ws2'))
    sup = 0
    for n in GEQ30:
        c = mH['lines'].index(n); x = r10(mH, ht, n); cap = int(ht[mH['lg'] + 2 * mH['lgslots'] * c + mH['lgslots'] - 1]) & 255
        if x is None or cap == 255: continue
        d = x / 10 - cap; sup += d * SIDE < 0 and -d * SIDE >= K.LAST1R_SLACK_HTF          # SHORT: a plus diff points up, with ws1/ws2
    v['MG'] = int(peg and hlo and out and sup >= WK.MGH_GEQ30_MIN)
    return v, note, U(j * mH['step'] + mH['t0'])
def checkpoints(T0, T1):
    """-> the LONG divpm-checkpoint rows on 8793 between T0 and T1 (both in): >= 3 DIV, or gate 2 (fdm3_oracle PAGE)."""
    m = M[8793]; a = (MS(T0) - m['t0']) // m['step']; b = (MS(T1) - m['t0']) // m['step']
    R = block(8793, a, b - a + 1)
    nd = len(m['divtfs']); dv = R[:, m['div']:m['div'] + nd]
    n3 = (dv == 1).sum(1) >= 3
    dp = (dv != 0).any(1)
    cp = m['cp']
    r10 = np.stack([i16(R, m['rl'] + 2 * c) for c in cp['lines']], 1)
    g2 = dp & (((r10 != -32768) & (r10 > cp['hi'])).sum(1) > cp['n'])
    return [(a + k, m['t0'] + (a + k) * m['step'], bool(n3[k]), bool(g2[k])) for k in np.nonzero(n3 | g2)[0]]
#   HIS 1205: the ex-8/92 rule replaces gate 2 - a DIV/PM row is a checkpoint when >= {knob:5,'fdm3-cp-892-override-count'}
#   lines of ws4..ws15 (ltf) + ws20..ws30 (htf) print r over 100 - {knob:8,'fdm3-cp-892-override-fence'} on a LONG.
#   MINE: strict, as gate 2. htf_last: read the last PRINTED htf row (a :00 ltf row prints before its same-minute htf row).
CP892_COUNT, CP892_FENCE = 5, 8.0
def checkpoints892(T0, T1, htf_last=False):
    m = M[8793]; mh = M[8796]; a = (MS(T0) - m['t0']) // m['step']; b = (MS(T1) - m['t0']) // m['step']
    R = block(8793, a, b - a + 1); nd = len(m['divtfs'])
    out = []
    for k in range(len(R)):
        dv = R[k, m['div']:m['div'] + nd]
        if not (dv != 0).any(): continue
        ms = m['t0'] + (a + k) * m['step']
        n3 = int((dv == 1).sum()) >= 3
        j = (ms - mh['t0']) // mh['step'] - (1 if htf_last and ms % 60000 == 0 else 0)
        H = rows_upto(8796, j, 1)[0]
        hi = (100 - CP892_FENCE) * 10
        cnt = 0
        for P, row, names in ((8793, R[k], ['ws%d' % t for t in range(4, 16)]), (8796, H, ['ws%d' % t for t in range(20, 31)])):
            mm = M[P]
            for n in names:
                c = mm['lines'].index(n); r = (int(row[mm['rl'] + 2 * c]) & 255) | (int(row[mm['rl'] + 2 * c + 1]) << 8)
                cnt += r != -32768 and r > hi
        if n3 or cnt >= CP892_COUNT:
            out.append((a + k, ms, n3, cnt))
    return out
