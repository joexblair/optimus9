"""walk_window.py: rules 1-6 over a window of days, LONG, in one driver (one driver, not fragments). Steps, as banked 1205:
#1/#3 the checkpoints 8793 serves (a DIV/PM row with >= 3 D on ws1..ws6, or the ex-8/92 count bytes >= meta.cp.n);
#4 120 s from the last kept checkpoint (the first of a close pair stands, exactly 120 s allowed); #2 + his 90 s lookback:
offsets -90..0 always, +30..+90 when the cp's summed vote is under 0, the highest wins, ties the earliest; a lookback best
prints the cp row with the cp vote; #5 the large-diff vote delay (rule5.py's reading); #6 >= 5 of ws20..29 top lines at |1
on the cp's htf row -> no row. A #6 skip still counts for #4 (it is applied after #4).
HIS 1206 *"it was wrong of me to make rule 6 a gate on the checkpoints. rule 6 should be a voter, so that the checkpoints can
be validated using the same method as the other voters"* / *"give it a weight of 10, and print a -1 in each row that is now
"skip""*: #6 is now the voter R6 (sheet column H): -1 when >= 5 of ws20..29 print {value}|1 on the CHECKPOINT's htf row (his
checkpoint table's "new rule 6"), else 0 - the same value on every offset rule #2 tests, and in the summed vote rule #2's
forward retest reads. No checkpoint is dropped by #6."""
import pickle
exec(open('walk.py').read())
import fdm3_walk_knobs as WK
assert WK.RULED_OK or WK.EXPERIMENT                         # an off-ruled run only as a declared experiment
W = dict(D=2, E=0, R6=10, CB=15, MG=8, F=1, G=6, H=3, I=2, J=1, K=0.5, L=3, M=2, N=1, O=2, P=1, Q=2, R=1, S=0.5)   # HIS 1206 R6 weight 10; HIS 1207 sheet: combo weight 15
tot = lambda v: sum(v[q] * W[q] for q in W)
mL, mH = M[8793], M[8796]; ST = mL['step']; assert ST == 30000
LOOKBACK_S = 90                                             # his 1205 *"test the 90s before the checkpoint"*
def divpm_served(T0, T1):
    """every DIV/PM row (a D or P on ws1..ws6) -> (time, >=3 DIV, the ex-8/92 count, whether rules #1/#3 make it a checkpoint,
    the D count on ws1..ws6 - HIS 1208 'dp-honor-htf-1r-rev' gate)"""
    a = (MS(T0) - mL['t0']) // ST; b = (MS(T1) - mL['t0']) // ST; R = block(8793, a, b - a + 1)
    nd = len(mL['divtfs']); cp = mL['cp']; out = []
    for k in range(len(R)):
        dv = R[k, mL['div']:mL['div'] + nd]
        if not (dv != 0).any(): continue
        n3 = int((dv == 1).sum()) >= 3; cnt = int(R[k, cp['o'] + (0 if SIDE > 0 else 1)]) & 255          # long byte first, short second
        out.append((U(mL['t0'] + (a + k) * ST), n3, cnt, bool(n3 or cnt >= cp['n']), int((dv == 1).sum())))
    return out
def cps_served(T0, T1):
    return [(T, n3, cnt) for T, n3, cnt, ok, nd in divpm_served(T0, T1) if ok]
CB_LTF = ('ws5', 'ws10')                                    # HIS 1206 *"ws5 and ws10 are oob on the trade's side"*
def _rseries(P, a, b, names):
    m = M[P]; R = block(P, a, b - a + 1)
    return {n: (lambda v: np.where(v >= 32768, v - 65536, v))(i16(R, m['rl'] + 2 * m['lines'].index(n))) for n in names}
def _turn(v, side, th):
    """HIS 1206 *"the reversal is based on the raw per-row r line values"* / *"geq30 line goes further away from 50 after
    the first cp, before reversing"*: the line's furthest r from 50 on the trade's side over the rows, past the fence
    (th, r x 10, in side space), and the row it first prints back from it after its last print of it -> that row's index,
    or None (never past the fence, or the last row is still the furthest). No minimum size (his 1108 no floor)."""
    ok = v != -32768
    if not ok.any(): return None
    x = np.where(ok, v * side, -10 ** 9); e = int(x.max())
    if not e > th: return None
    last = len(x) - 1 - int(np.argmax(x[::-1] == e))
    return None if last == len(x) - 1 else last + 1
def combo(L, X, side=1):
    """HIS 1206 the ws5/ws10/geq30 combo at DIV/PM row X, the last checkpoint L: ws5 and ws10 past the oob fence and
    reversed, rows L..X on 8793; at least one geq30 line past the ex-23 fence and reversed on a later row, 8796's rows from
    the one holding L to the one holding X. -> {'ltf': {line: reversal row}, 'geq30': {line: reversal row}} or None."""
    th = lambda f: (100.0 - f) * 10 if side > 0 else -f * 10
    i0 = (MS(L) - mL['t0']) // ST; i1 = (MS(X) - mL['t0']) // ST
    S = _rseries(8793, i0, i1, CB_LTF); t = {}
    for n in CB_LTF:
        k = _turn(S[n], side, th(WK.CP_COMBO_LTF_FENCE))
        if k is None: return None
        t[n] = mL['t0'] + (i0 + k) * ST
    j0 = (MS(L) - mH['t0']) // mH['step']; j1 = (MS(X) - mH['t0']) // mH['step']
    H = _rseries(8796, j0, j1, GEQ30); hits = {}
    for n in GEQ30:
        k = _turn(H[n], side, th(WK.CP_COMBO_GEQ30_FENCE))
        if k is not None and mH['t0'] + (j0 + k) * mH['step'] > max(t.values()): hits[n] = U(mH['t0'] + (j0 + k) * mH['step'])
    return dict(ltf={n: U(v) for n, v in t.items()}, geq30=hits) if hits else None
DP_LINES = ['ws%d' % t for t in range(20, 30)]               # the lines 'htf lo: last 1r diff' (voter F) reads
def dp_changes(T0, T1):
    """HIS 1207 'dp-honor-htf-1r-rev': {30 s time: True} where the sameside LAST value (the third of fdm3-last-good-r, the value
    'htf lo: last 1r diff' subtracts) of any of ws20-29 differs on the 8796 row the voter reads at that time from the row it
    read 30 s before. Causal: each read is the row holding the time, as voters() reads it."""
    a = (MS(T0) - mL['t0']) // ST; b = (MS(T1) - mL['t0']) // ST
    t = mL['t0'] + np.arange(a - 1, b + 1) * ST; j = (t - mH['t0']) // mH['step']; j0 = int(j.min())
    B = block(8796, j0, int(j.max()) - j0 + 1)[j - j0]; LS = mH['lgslots']
    V = np.stack([B[:, mH['lg'] + 2 * LS * mH['lines'].index(n) + LS - 1].astype(np.int64) & 255 for n in DP_LINES], 1)
    val = (V[1:] != 255) & (V[:-1] != 255); nch = ((V[1:] != V[:-1]) & val).sum(1); nval = val.sum(1)
    anych = (V[1:] != V[:-1]).any(1)
    # DP_HONOR_LINES 0: any of ws20-29 changed (the 1207 build, '-' to a value counts); 1: every line with a value on both rows changed
    ch = anych if not WK.DP_HONOR_LINES else ((nval > 0) & (nch == nval))
    return {U(int(x)): (int(a), int(b)) for x, a, b in zip(t[1:][ch], nch[ch], nval[ch])}
def select(T0, T1):
    """rules #1/#3/#4 and HIS 1206 the combo override, in time order: a row passing #1/#3 is a checkpoint when #4 lets it;
    a gated DIV/PM row is one when the combo holds against the last checkpoint #1/#3 made, at most CP_COMBO_USES times per
    such checkpoint, and #4 lets it. HIS 1207 'dp-honor-htf-1r-rev' (DP_HONOR): else a gated DIV/PM row is one when the
    ws20-29 sameside last value changed after the last checkpoint of any kind (DP_HONOR_EVERY 0: after the DIV/PM row before
    it, too) at or before it, and 'htf lo: last 1r diff' AND 'htf lo: divpm r diff' at it are both higher than at that
    checkpoint. -> (kept [(time, n3, cnt)], {converted time: combo}, {converted time: dp-honor detail})"""
    kept, conv, dp, last_any, last_real, used, first, prev, dpu = [], {}, {}, None, None, 0, False, None, 0
    CH = sorted(dp_changes(T0, T1)) if WK.DP_HONOR else []
    for T, n3, cnt, ok, nd in divpm_served(T0, T1):
        nxt, first = first, False                               # HIS 1207 T is the first DIV/PM row after the last #1/#3 checkpoint
        p, prev = prev, T
        if last_any is not None and (MS(T) - MS(last_any)) < WK.MIN_CP_SEPARATION * 1000: continue
        if ok: kept.append((T, n3, cnt)); last_any = last_real = T; used = 0; dpu = 0; first = True; continue
        if (WK.CP_COMBO_OVERRIDE and last_real is not None and used < WK.CP_COMBO_USES
              and (nxt or not WK.CP_COMBO_FIRST_ROW_ONLY)):     # HIS 1207 *"enforce conversions on the first div/pm row only"*
            c = combo(last_real, T, SIDE)
            if c: kept.append((T, n3, cnt)); conv[T] = c; last_any = T; used += 1; continue
        ref = last_real if WK.DP_HONOR_REF else last_any
        if WK.DP_HONOR and ref is not None and nd >= WK.DP_HONOR_MIN_D and (not WK.DP_HONOR_USES or dpu < WK.DP_HONOR_USES):   # HIS 1208 *"gate on a minimum of 2 `D`'s"*
            lo = last_any if WK.DP_HONOR_EVERY else max(last_any, p)
            fl = [x for x in CH if lo < x <= T]
            if fl:
                vT, vL = voters(T)[0], voters(ref)[0]
                if vT['F'] > vL['F'] and vT['D'] > vL['D']:
                    dp[T] = dict(change=fl[0], prev=ref, prev_F=vL['F'], prev_D=vL['D'], F=vT['F'], D=vT['D'])
                    kept.append((T, n3, cnt)); last_any = T; dpu += 1
    return kept, conv, dp
def sep(cps):
    kept, last = [], None
    for c in cps:
        if last is None or (MS(c[0]) - MS(last)) >= WK.MIN_CP_SEPARATION * 1000: kept.append(c); last = c[0]
    return kept
def lb_walk(c, r6=0, cb=0, fwd=True):
    """r6: HIS 1206 the rule 6 voter, read on the checkpoint's htf row - the same on every offset tested.
    fwd False: the DIV/PM row only, no 90 s before and no retest after - HIS 1207 'dp-honor-htf-1r-rev' *"at the conversion,
    insert the row in the spreadsheet and sum the votes"*: the sheet row is the DIV/PM row, offset 0, with its vote."""
    sums, V = {}, {}
    for off in (range(-LOOKBACK_S, 1, 30) if fwd else (0,)):
        V[off] = dict(voters(U(MS(c) + off * 1000))[0], R6=r6, CB=cb); sums[off] = tot(V[off])
    if fwd and sums[0] < 0:
        for off in range(30, WK.POST_CP_VOTE_RETEST + 1, 30):
            V[off] = dict(voters(U(MS(c) + off * 1000))[0], R6=r6, CB=cb); sums[off] = tot(V[off])
    best = max(sums.values()); off = min(o for o in sums if sums[o] == best)
    return dict(cp=c, T=c if off <= 0 else U(MS(c) + off * 1000), off=off, v=V[0] if off <= 0 else V[off], sums=sums)
def rule5(kept_T, D0, D1):
    LL = ['ws%d' % t for t in range(3, 16)]; HL = ['ws%d' % t for t in range(20, 30)]
    LB = int(WK.LARGE_DIFF_LOOKBACK * 3600000) // ST; DS = int(WK.FIFO_VOTE_DELAY * 60000) // ST; TOL = WK.LARGE_DIFF_MATCH_TOLERANCE / 100.0
    T0 = MS(D0) - LB * ST - 2 * ST; T1 = MS(D1) + (DS * ST) + 120000
    i0 = (T0 - mL['t0']) // ST; n = (T1 - T0) // ST + 1
    A = block(8793, i0, n).astype(np.int64); t = mL['t0'] + (i0 + np.arange(n)) * ST
    DL = np.stack([A[:, mL['rd'] + mL['rdlines'].index(x)] for x in LL], 1).astype(float); DL[DL == mL['rdnone']] = np.nan
    j = (t - mH['t0']) // mH['step']; j0 = int(j.min()); B = block(8796, j0, int(j.max()) - j0 + 1).astype(np.int64)[j - j0]
    DH = np.stack([B[:, mH['rd'] + mH['rdlines'].index(x)] for x in HL], 1).astype(float); DH[DH == mH['rdnone']] = np.nan
    D = np.concatenate([DL, DH], 1); J = np.full_like(D, np.nan); J[1:] = D[1:] - D[:-1]
    with np.errstate(invalid='ignore'):
        big = (np.abs(J) > WK.LARGE_DIFF_MIN_DIFF).sum(1); fin = np.isfinite(J).any(1)
        mn = np.where(fin, np.nanmin(np.where(np.isfinite(J), J, np.inf), 1), np.nan)
        mx = np.where(fin, np.nanmax(np.where(np.isfinite(J), J, -np.inf), 1), np.nan)
        me = np.where(fin, np.nanmean(J, 1), np.nan)
    near = lambda a, ref: abs(a - ref) <= TOL * abs(ref)
    TRIG = {}
    for k in np.nonzero(big > WK.LARGE_DIFF_MIN_LINES)[0]:
        if t[k] < MS(D0) - DS * ST: continue
        assert k - LB >= 1
        m = sum(1 for q in range(k - LB, k) if fin[q] and near(mn[q], mn[k]) and near(mx[q], mx[k]) and near(me[q], me[k]))
        over = J[k][np.abs(J[k]) > WK.LARGE_DIFF_MIN_DIFF]
        TRIG[k] = dict(T=U(int(t[k])), lines=int(big[k]), matches=m, abnormal=m <= WK.LARGE_DIFF_MIN_MATCHES, dir=int(np.sign(np.sign(over).sum())))
    OUT = {}
    for c in kept_T:
        kc = (MS(c) - t[0]) // ST
        hits = [k for k in TRIG if TRIG[k]['abnormal'] and k <= kc < k + DS]
        rec = dict(cp=c, hits=[TRIG[k]['T'] for k in hits])
        if hits:
            k = max(hits); E = k + DS; tr = TRIG[k]; x = D[E]; f = np.isfinite(x)
            opp = int((np.sign(x[f]) == -tr['dir']).sum()) if tr['dir'] else 0
            rec.update(trig=tr['T'], E=U(int(t[E])), act='do nothing' if (tr['dir'] and opp > f.sum() / 2) else 'vote at expiry')
            if rec['act'] == 'vote at expiry': rec['v'] = voters(rec['E'])[0]
        OUT[c] = rec
    return OUT, TRIG
RULE6_LINES = ['ws%d' % t for t in range(20, 30)]
RULE6_PORT = 8796                                           # the htf page rule #6 reads; 8800 serves the 1204 top line
def top_line(P, T):
    """-> {line: (value, number after the |) or None} on page P's htf row holding ltf row T, in the layout P serves:
    HIS 1205 RSI top line, 4 bytes (RSI x 100, count of 1-minute rows), or the 1129-1204 r extremum, 3 bytes (0 dp value,
    rows back -> minutes)."""
    m = M[P]; NL = len(m['lines']); wid = (m['lg'] - m['ev']) // NL; assert wid in (3, 4) and wid * NL == m['lg'] - m['ev']
    j = (MS(T) - m['t0']) // m['step']; r = rows_upto(P, j, 1)[0].astype(np.int64) & 255; out = {}
    for ln in RULE6_LINES:
        o = m['ev'] + wid * m['lines'].index(ln)
        if wid == 4:
            rs, nb = r[o] | (r[o + 1] << 8), r[o + 2] | (r[o + 3] << 8)
            out[ln] = None if 65535 in (rs, nb) else (rs / 100.0, int(nb))
        else:
            ex, nb = r[o], r[o + 1] | (r[o + 2] << 8)
            out[ln] = None if (ex == 255 or nb == 65535) else (int(ex), nb * m['step'] / 60000)
    return out
def rule6_count(T, P=None):
    """HIS 1205 rule #6: how many of ws20..ws29 print {value}|1 (the knob HTF_LOW_EXTREMUM_MINUTES, 1) on the htf row."""
    o = top_line(P or RULE6_PORT, T)
    return sum(1 for v in o.values() if v and v[1] == WK.HTF_LOW_EXTREMUM_MINUTES)
def run(D0, D1):
    allc = cps_served(D0, D1); kept, CONV, DP = select(D0, D1)
    if not WK.CP_COMBO_OVERRIDE and not WK.DP_HONOR: assert kept == sep(allc)
    R5, TRIG = rule5([c[0] for c in kept], D0, D1)
    rows, log = [], []
    for c, n3, cnt in kept:
        n6 = rule6_count(c)
        r6 = -1 if n6 >= WK.HTF_LOW_EXTREMUM_COUNT else 0          # HIS 1206 rule 6 a voter, not a gate
        if r6: log.append((c, 'rule 6 voter -1', n6))
        cb = 1 if c in CONV else 0                                # HIS 1206 the ws5/ws10/geq30 combo column, weight 10
        if cb: log.append((c, 'ws5/ws10/geq30 combo checkpoint', CONV[c]))
        if c in DP: log.append((c, 'dp-honor-htf-1r-rev checkpoint', DP[c]))
        w = lb_walk(c, r6, cb, fwd=c not in DP); w.update(n3=n3, cnt=cnt, n6=n6, combo=CONV.get(c), dp=DP.get(c)); r5 = R5[c]
        if r5['hits']:
            if r5['act'] == 'do nothing': log.append((c, 'rule 5 do nothing', r5['trig'])); continue
            w.update(T=r5['E'], off=(MS(r5['E']) - MS(c)) // 1000, v=dict(r5['v'], R6=r6, CB=cb)); log.append((c, 'rule 5 vote at expiry', r5['E']))
        w['rsi'] = rsi_aligned(w['T'])                              # HIS 1207 the four rsi aligned columns, at the row
        rows.append(w)
    return dict(all=allc, kept=kept, rows=rows, log=log, TRIG=TRIG, DP=DP)
