"""Sitting-4 helpers (all causal: read rows at or before the known row T). Steering prints are probes, not ledger entries."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import numpy as np
import helper as H
import cond2 as C2
import cond3 as C3
import cond21 as C
L3 = ['ws3r', 'ws10r', 'ws15r']


def part_of(w, t, k):
    """which part of the idea 47 rule a prediction passes: 'far', 'near' or '' ."""
    if k == 'over77':
        return 'far' if C2.far_tr(w, t) else ('near' if C2.ctx41_tr(w, t) else '')
    return 'far' if C2.far_pk(w, t) else ('near' if C2.ctx41_pk(w, t) else '')


def evinfo(w):
    d, ev = H.get(w)
    return d, ev, np.array([e['i'] for e in ev]), [e['kind'] for e in ev]


def probe(w, tagged, show_ok=False, tag=''):
    """per event: first correct (ts, line), number correct / wrong; then the wrong predictions."""
    d, ev, evi, evk = evinfo(w)
    by = {}; bad = []
    for t, k, L in tagged:
        if not d['in_window'][t]:
            continue
        j = int(np.searchsorted(evi, t, side='right'))
        if j >= len(evi):
            continue
        ok = evk[j] == k
        by.setdefault(j, []).append((t, k, L, ok))
        if not ok:
            bad.append((t, k, L, j))
    print('--', w, tag)
    for j, e in enumerate(ev):
        L = by.get(j, [])
        cor = [x for x in L if x[3]]
        f = cor[0] if cor else None
        print(' ev %s %s c%d w%d first %s' % (e['ts_utc'][5:16], e['kind'][:2], len(cor), len(L) - len(cor),
              ('%s %s lead %d' % (d['ts_utc'][f[0]][5:16], f[2], (e['i'] - f[0]) * H.STEP[w])) if f else '-'))
    for t, k, L, j in bad:
        print(' BAD %s %s %s -> ev %s %s' % (d['ts_utc'][t][5:16], L, k[:2], ev[j]['ts_utc'][5:16], ev[j]['kind'][:2]))


def summ(w, preds):
    """one-line score of a prediction list (steering only)."""
    r = H.score(w, preds)
    return '%s %d/%d ev %d lead %s stable %s' % (w, r['correct'], r['predictions'], r['events_predicted'],
                                                 r['median_lead_min'], r['median_lead_stable_min'])


def far_g_tr(w, t, lim=23, h=2, L='ws30r'):
    """far side, general: L[t] < 50, L's last known extremum (rise rule) a trough < lim known more than h hours before t,
    not undercut since (L's running min since its last cross under 50 not below it)."""
    d, _ = H.get(w); s = C2.st(w, L)
    return (d[L][t] < 50 and s['kind'][t] == -1 and s['val'][t] < lim and t - s['known'][t] > H.nrows(w, h)
            and C2.run_ext(w, L)[t] >= s['val'][t])


def far_g_pk(w, t, lim=77, h=2, L='ws30r'):
    d, _ = H.get(w); s = C2.st(w, L)
    return (d[L][t] > 50 and s['kind'][t] == 1 and s['val'][t] > lim and t - s['known'][t] > H.nrows(w, h)
            and C2.run_ext(w, L)[t] <= s['val'][t])


def run3(n, idea, tr, pk, cond_txt, yes_if, script, yes, Ls=None, post=None, base=None):
    """union of Ls (default ws3r ws10r ws15r) under tr / pk (each (w, d, j, e, ex)); post(w, tagged) -> preds if given.
    Base = every extremum of the same lines (or base(w))."""
    Ls = Ls or L3
    def pr(w):
        tg = C3.stream(w, Ls, tr, pk, tag=True)
        return post(w, tg) if post else sorted(set((t, k) for t, k, _ in tg))
    ext = 'for each of %s: ' % ', '.join(Ls) + H.rule_text('the line', 'trough', 'rise', 10) + ' | ' + \
        H.rule_text('the line', 'peak', 'rise', 10)
    R = H.run(n, idea, Ls + ['ws30r'], ext, cond_txt, yes_if, script, pr, base or C3.every_ex(Ls), yes)
    return R


def yes_std(prec, held, ev, lead):
    """precision >= prec on both, precision >= base + 10 on both, days_held >= held, events >= ev of 17, median
    lead_first >= lead (dict or number) on both."""
    lead = lead if isinstance(lead, dict) else {'1min': lead, '3min': lead}
    return lambda R: C2.lead_yes(R, 10, held, ev, lead) and all(R[w]['precision'] >= prec for w in H.TABLES)


def nth_since(w, L, e, k_row):
    """how many extremums of e's kind the line L has KNOWN in (k_row, e['known']] (e included)."""
    ex = H.ex_of(w, L, 'rise', 10)
    return sum(1 for x in ex if x['kind'] == e['kind'] and k_row < x['known'] <= e['known'])


def far_struct(w, L, e, need=2):
    """far side with a structure wait in place of the 2 h: far0 (ws30r on the far side, its last known extremum deep and
    not undercut / exceeded) and the trigger extremum is the line's `need`-th (or later) extremum of its kind known
    after the ws30r deep extremum was known."""
    t = e['known']; s = C2.st(w, 'ws30r')
    ok = C3.far0_tr(w, t) if e['kind'] == 'trough' else C3.far0_pk(w, t)
    return ok and nth_since(w, L, e, s['known'][t]) >= need


def g66(h=2, lim_t=23, lim_p=77):
    """idea 66 rule with the far wait at h hours: far side OR (near gate (ws30r est. 2 h OR ws30r oob since its 50 cross
    OR ws15r beyond the fence) AND alternation AND near)."""
    def tr(w, d, j, e, ex):
        t = e['known']
        return far_g_tr(w, t, lim_t, h) or ((C3.near_gate_tr(w, t) or d['ws15r'][t] > 77) and C2.alt_tr(w, t) and C2.near_tr(w, t))
    def pk(w, d, j, e, ex):
        t = e['known']
        return far_g_pk(w, t, lim_p, h) or ((C3.near_gate_pk(w, t) or d['ws15r'][t] < 23) and C2.alt_pk(w, t) and C2.near_pk(w, t))
    return tr, pk


AGREE_TXT = (', then inside each ws30r stretch (between two ws30r crosses of 50) one prediction of each kind, at the known '
             'row of the first extremum that makes it two different lines giving that kind in the stretch; each lasts '
             'until the next ws60r-to-oob')


def nth_alarm(w, tagged, need=2):
    """inside each ws30r stretch (between two ws30r crosses of 50), one prediction of each kind, at the known row of the
    `need`-th prediction of that kind in the stretch (any lines, the same line may count twice; same-row same-kind
    predictions of different lines count once each)."""
    d, _ = H.get(w); up, dn = C.lc(w); cnt, done, keep = {}, set(), []
    for t, k, L in tagged:
        key = (max(up[t], dn[t]), k)
        if key in done:
            continue
        cnt[key] = cnt.get(key, 0) + 1
        if cnt[key] >= need:
            done.add(key)
            if d['in_window'][t]:
                keep.append((t, k))
    return keep


def gate_lines(Lg, h=2):
    """the idea 66 rule with the near gate also opened by any line in Lg beyond the fence at T (> 77 for a trough ->
    over77, < 23 for a peak -> under23)."""
    def tr(w, d, j, e, ex):
        t = e['known']
        return C2.far_tr(w, t, h=h) or ((C3.near_gate_tr(w, t) or any(d[L][t] > 77 for L in Lg)) and C2.alt_tr(w, t) and C2.near_tr(w, t))
    def pk(w, d, j, e, ex):
        t = e['known']
        return C2.far_pk(w, t, h=h) or ((C3.near_gate_pk(w, t) or any(d[L][t] < 23 for L in Lg)) and C2.alt_pk(w, t) and C2.near_pk(w, t))
    return tr, pk


_PS = {}


def prev_stretch(w, L='ws30r'):
    """per row t: the number of rows L spent on the other side of 50 before its last cross of 50 at or before t (the
    rows between its last two crosses of 50); -1 when there is no earlier cross."""
    if (w, L) not in _PS:
        d, _ = H.get(w); x = d[L]; n = len(x)
        cr = [t for t in range(1, n) if (x[t - 1] <= 50 < x[t]) or (x[t - 1] >= 50 > x[t])]
        out = np.full(n, -1)
        for a in range(1, len(cr)):
            end = cr[a + 1] if a + 1 < len(cr) else n
            out[cr[a]:end] = cr[a] - cr[a - 1]
        _PS[(w, L)] = out
    return _PS[(w, L)]


def long_prev(w, t, h=2):
    return prev_stretch(w)[t] > H.nrows(w, h)


def near_lp_tr(w, t):
    d, _ = H.get(w)
    return d['ws30r'][t] > 50 and C3.near_gate_tr(w, t) and long_prev(w, t) and C2.near_tr(w, t)


def near_lp_pk(w, t):
    d, _ = H.get(w)
    return d['ws30r'][t] < 50 and C3.near_gate_pk(w, t) and long_prev(w, t) and C2.near_pk(w, t)


LP_TXT = ('ws30r spent more than 2 h on the other side of 50 before its last cross of 50 (the rows between its last two '
          'crosses of 50)')


def tr90(w, d, j, e, ex):
    t = e['known']
    return C2.far_tr(w, t) or ((C3.near_gate_tr(w, t) or d['ws15r'][t] > 77) and (C2.alt_tr(w, t) or long_prev(w, t)) and C2.near_tr(w, t))


def pk90(w, d, j, e, ex):
    t = e['known']
    return C2.far_pk(w, t) or ((C3.near_gate_pk(w, t) or d['ws15r'][t] < 23) and (C2.alt_pk(w, t) or long_prev(w, t)) and C2.near_pk(w, t))


TXT90 = ('the idea 90 prediction stream [any of {lines} extremum known at T predicts when EITHER the far-side rule holds '
         '(trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not '
         'undercut since -> over77; mirror -> under23) OR (trough: ws30r[T] > 50, (ws30r est. 2 h OR ws30r running max since '
         'its cross over 50 > 77 OR ws15r[T] > 77), (ws30r most recent row < 23 or > 77 before that cross was < 23 OR ws30r '
         'spent more than 2 h on the other side of 50 before its last cross of 50), ws30r[T] within 10 points of its running '
         'max since that cross -> over77; mirror for a peak -> under23)]')


def seam_or_second(w, tagged, mins=10):
    """inside each ws30r stretch, one prediction of each kind, at the first prediction where EITHER a second line has
    given that kind in the stretch OR ws30r's post-jump direction (the last ws30r 30-min seam whose post-jump window,
    the last read <= mins min after the seam, is complete by T) points to the kind (up -> over77, down -> under23)."""
    d, _ = H.get(w); up, dn = C.lc(w); _, pdir, _ = C3.post_jump(w, 'ws30r', mins)
    lines, done, keep = {}, set(), []
    for t, k, L in tagged:
        key = (max(up[t], dn[t]), k)
        if key in done:
            continue
        lines.setdefault(key, set()).add(L)
        want = 1 if k == 'over77' else -1
        if len(lines[key]) >= 2 or pdir[t] == want:
            done.add(key)
            if d['in_window'][t]:
                keep.append((t, k))
    return keep


def alt_alarm(w, tagged, need=2):
    """alarms that alternate in kind, not tied to the ws30r stretch: after an alarm of kind k, the next alarm must be of
    the other kind; an alarm of kind k is given at the known row of the first prediction that makes it `need` different
    lines giving kind k since the last alarm (the line sets reset at every alarm)."""
    d, _ = H.get(w); last = None; S = {'over77': set(), 'under23': set()}; keep = []
    for t, k, L in tagged:
        if k == last:
            continue
        S[k].add(L)
        if len(S[k]) >= need:
            last = k; S = {'over77': set(), 'under23': set()}
            if d['in_window'][t]:
                keep.append((t, k))
    return keep


ALT_ALARM_TXT = (', then alarms that alternate in kind (not tied to the ws30r stretch): after an alarm of one kind the next '
                 'alarm must be of the other kind; an alarm of a kind is given at the known row of the first extremum that '
                 'makes it two different lines giving that kind since the last alarm; each lasts until the next '
                 'ws60r-to-oob')


def stream_at(w, Ls, tr, pk):
    """sorted (T, kind, line, at) of the predictions of lines Ls under tr / pk (at = the row the extremum sits on)."""
    d, _ = H.get(w); out = []
    for L in Ls:
        ex = H.ex_of(w, L, 'rise', 10)
        for j, e in enumerate(ex):
            ok = tr(w, d, j, e, ex) if e['kind'] == 'trough' else pk(w, d, j, e, ex)
            if ok:
                out.append((e['known'], 'over77' if e['kind'] == 'trough' else 'under23', L, e['at']))
    out.sort()
    return out


def confirm_aligned(w, tagged_at, mins=30):
    """idea 73 agreement with the x-axis alignment: inside each ws30r stretch, one prediction of each kind, at the known
    row of the first extremum whose row sits within `mins` minutes of the row of an extremum of the same kind of a
    DIFFERENT line already given in the stretch."""
    d, _ = H.get(w); up, dn = C.lc(w); W = mins / H.STEP[w]; seen, done, keep = {}, set(), []
    for t, k, L, at in tagged_at:
        key = (max(up[t], dn[t]), k)
        if key in done:
            continue
        lst = seen.setdefault(key, [])
        if any(L2 != L and abs(at - a2) <= W for L2, a2 in lst):
            done.add(key)
            if d['in_window'][t]:
                keep.append((t, k))
            continue
        lst.append((L, at))
    return keep
