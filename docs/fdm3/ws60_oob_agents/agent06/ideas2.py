"""agent06 ideas, sitting 2 (ledger 26-50) - the HIS 1129 rules: D.events 50-crossed (17 per table), base at ws60r's
own level (h6b). One function per entry: returns meta, f(d) -> (preds, base_preds), yes(r1, r3).

run:  python3 ideas2.py N ["learned text"]  [--dry]
"""
import sys
import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06')
import h6, h6b, ideas as I1

STD_YES = h6b.STD_YES
std_yes = h6b.std_yes
E1_TXT = I1.E1_TXT
S1_TXT = 'the prediction lasts until the next ws60r-to-oob (50-crossed)'
S2_TXT = ('the prediction lasts from its known row until the predictor line\'s next E1 extremum of the opposite kind is '
          'known (for E1: until the line crosses back through 50); correct only when the first ws60r-to-oob after T is '
          'the predicted kind AND comes before that row')
I = {}


def idea(n):
    def w(f):
        I[n] = f
        return f
    return w


def ex_preds(ex):
    return [(e['known'], e['side']) for e in ex]


def with_end(ex, keep=None):
    """S2 windows: each extremum of ex lasts until the next opposite-kind extremum of ex is known."""
    out = []
    for i, e in enumerate(ex):
        end = None
        for f in ex[i + 1:]:
            if f['side'] != e['side']:
                end = f['known']; break
        if keep is None or keep(e):
            out.append((e['known'], e['side'], end))
    return out


def lastev_opp(d, T, s):
    return d['lastev'][T] == -s


@idea(26)
def i26():
    meta = dict(idea='a ws10r extremum whose kind is opposite to the latest ws60r-to-oob (a trough after an under23, a '
                     'peak after an over77) - the event sequence itself as the condition',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough known while the latest ws60r-to-oob (50-crossed) at or before T is an under23 '
                          '-> over77; a ws10r peak known while the latest is an over77 -> under23; ' + S1_TXT,
                yes_if=STD_YES)

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        return [(e['known'], e['side']) for e in ex if lastev_opp(d, e['known'], e['side'])], ex_preds(ex)
    return meta, f, std_yes


@idea(27)
def i27():
    meta = dict(idea='a ws30r extremum opposite to the latest ws60r-to-oob, its prediction lasting only while ws30r stays '
                     'on the side of 50 it just crossed to (timing now counts)',
                lines=['ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws30r)',
                condition='a ws30r trough (known at its cross over 50) while the latest ws60r-to-oob is an under23 -> '
                          'over77; a ws30r peak (known at its cross under 50) while the latest is an over77 -> under23; '
                          + S2_TXT + '; base = every ws30r E1 extremum with the same window',
                yes_if=STD_YES)

    def f(d):
        ex = h6.ext_close(d, 'ws30r')
        return with_end(ex, lambda e: lastev_opp(d, e['known'], e['side'])), with_end(ex)
    return meta, f, std_yes


def deep(e, lo=20, hi=80):
    return (e['side'] == 1 and e['val'] <= lo) or (e['side'] == -1 and e['val'] >= hi)


@idea(28)
def i28():
    meta = dict(idea='idea 27 kept only when the ws30r extremum itself is deep (trough <= 20, peak >= 80)',
                lines=['ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws30r)',
                condition='a ws30r trough <= 20 (known at its cross over 50) while the latest ws60r-to-oob is an under23 '
                          '-> over77; a ws30r peak >= 80 while the latest is an over77 -> under23; ' + S2_TXT +
                          '; base = every ws30r E1 extremum with the same window',
                yes_if=STD_YES)

    def f(d):
        ex = h6.ext_close(d, 'ws30r')
        return with_end(ex, lambda e: lastev_opp(d, e['known'], e['side']) and deep(e)), with_end(ex)
    return meta, f, std_yes


W60_TXT = ('the prediction lasts from its known row T until ws60r\'s next cross against it (a trough: the next row '
           'after T where ws60r crosses under 50; a peak: the next cross over 50); correct only when the first '
           'ws60r-to-oob after T is the predicted kind AND comes before that row')


def w60_end(d):
    """per row t and side: the first row > t where ws60r crosses under 50 (side +1) / over 50 (side -1)."""
    if 'w60_end' in d:
        return d['w60_end']
    dn, up = h6.cross50(d['ws60r'])
    n = len(d['ws60r'])
    out = {}
    for s, arr in ((1, dn), (-1, up)):
        e = np.full(n, n, int)
        k = len(arr) - 1
        nxt = n
        for t in range(n - 1, -1, -1):
            while k >= 0 and arr[k] > t:
                nxt = arr[k]; k -= 1
            e[t] = nxt
        out[s] = e
    d['w60_end'] = out
    return out


def w60(d, ex, keep=None):
    e = w60_end(d); n = len(d['ws60r'])
    return [(x['known'], x['side'], (int(e[x['side']][x['known']]) if e[x['side']][x['known']] < n else None))
            for x in ex if keep is None or keep(x)]


@idea(29)
def i29():
    meta = dict(idea='a ws10r extremum opposite to the latest ws60r-to-oob, its prediction lasting until ws60r crosses '
                     '50 against it (timing counts; ws60r\'s own swing is the window)',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 -> over77; a ws10r peak while the '
                          'latest is an over77 -> under23; ' + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES)

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        return w60(d, ex, lambda e: lastev_opp(d, e['known'], e['side'])), w60(d, ex)
    return meta, f, std_yes


def agree50(d, T, s, ctxs):
    return all(h6.phase(d[c])[T] == s for c in ctxs)


def phases(d):
    if 'ph' not in d:
        d['ph'] = {l: h6.phase(d[l]) for l in h6.LINES}
    return d['ph']


@idea(30)
def i30():
    meta = dict(idea='idea 29 plus the ws15r and ws30r 50-side gate (both lines\' latest 50-cross on the predicted side)',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND the latest 50-cross of ws15r '
                          'and of ws30r was over 50 -> over77; peaks mirror -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= idea 29 precision + 0.05 on both tables (0.829 1min, 0.817 3min)')

    def f(d):
        ex = h6.ext_close(d, 'ws10r'); ph = phases(d)
        k = lambda e: lastev_opp(d, e['known'], e['side']) and ph['ws15r'][e['known']] == e['side'] and \
            ph['ws30r'][e['known']] == e['side']
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.829 and r3['precision'] >= 0.817
    return meta, f, y


def exs(d):
    if 'ex1' not in d:
        d['ex1'] = {l: h6.ext_close(d, l) for l in h6.FAST}
    return d['ex1']


def last_deep(d, line, T, s, lo=20, hi=80):
    l = I1.last_ext_before(exs(d)[line], T, s)
    return bool(l) and deep(l, lo, hi)


@idea(31)
def i31():
    meta = dict(idea='idea 29 kept only when ws30r\'s latest same-kind extremum is deep (trough <= 20 / peak >= 80)',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws30r\'s latest E1 trough known '
                          'at or before T is <= 20 -> over77; peaks mirror (ws30r latest peak >= 80) -> under23; '
                          + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= idea 29 precision + 0.05 on both tables (0.829 1min, 0.817 3min)')

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        k = lambda e: lastev_opp(d, e['known'], e['side']) and last_deep(d, 'ws30r', e['known'], e['side'])
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.829 and r3['precision'] >= 0.817
    return meta, f, y


@idea(32)
def i32():
    meta = dict(idea='the union of idea 30 (ws15r+ws30r 50-side) and idea 31 (ws30r deep last extremum), both on '
                     'alternation-gated ws10r extrema with the ws60r 50-cross window',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND EITHER (ws15r and ws30r latest '
                          '50-cross over 50) OR (ws30r latest E1 trough <= 20) -> over77; peaks mirror -> under23; '
                          + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 (1min) / 0.817 (3min) (idea 29 + 0.05) AND events_predicted '
                                 '> 9 on both tables (idea 31)')

    def f(d):
        ex = h6.ext_close(d, 'ws10r'); ph = phases(d)
        k = lambda e: lastev_opp(d, e['known'], e['side']) and (
            (ph['ws15r'][e['known']] == e['side'] and ph['ws30r'][e['known']] == e['side']) or
            last_deep(d, 'ws30r', e['known'], e['side']))
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.829 and r3['precision'] >= 0.817 and \
            r1['events_predicted'] > 9 and r3['events_predicted'] > 9
    return meta, f, y


@idea(33)
def i33():
    meta = dict(idea='idea 29 kept only when ws15r\'s latest same-kind extremum is deep (trough <= 20 / peak >= 80)',
                lines=['ws10r', 'ws15r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws15r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws15r\'s latest E1 trough <= 20 '
                          '-> over77; peaks mirror (ws15r latest peak >= 80) -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 (1min) / 0.817 (3min) (idea 29 + 0.05)')

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        k = lambda e: lastev_opp(d, e['known'], e['side']) and last_deep(d, 'ws15r', e['known'], e['side'])
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.829 and r3['precision'] >= 0.817
    return meta, f, y


@idea(34)
def i34():
    meta = dict(idea='idea 29 kept only when BOTH ws15r\'s and ws30r\'s latest same-kind extremum are deep (<= 20 / >= 80)',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND the latest E1 troughs of ws15r '
                          'and ws30r are both <= 20 -> over77; peaks mirror (both >= 80) -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05) AND median lead >= idea 31\'s '
                                 '(365 1min, 345 3min)')

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        k = lambda e: lastev_opp(d, e['known'], e['side']) and last_deep(d, 'ws15r', e['known'], e['side']) and \
            last_deep(d, 'ws30r', e['known'], e['side'])
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.829 and r3['precision'] >= 0.817 and \
            r1['median_lead_min'] >= 365 and r3['median_lead_min'] >= 345
    return meta, f, y


def gate31(d, pred):
    ex = h6.ext_close(d, pred)
    k = lambda e: lastev_opp(d, e['known'], e['side']) and last_deep(d, 'ws30r', e['known'], e['side'])
    return w60(d, ex, k), w60(d, ex)


@idea(35)
def i35():
    meta = dict(idea='idea 31\'s gates (alternation + ws30r deep last extremum + ws60r 50-cross window) on ws3r extrema',
                lines=['ws3r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws3r and ws30r)',
                condition='a ws3r trough while the latest ws60r-to-oob is an under23 AND ws30r\'s latest E1 trough <= 20 '
                          '-> over77; peaks mirror -> under23; ' + W60_TXT + '; base = every ws3r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 on 1min / 3min')

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.829 and r3['precision'] >= 0.817
    return meta, (lambda d: gate31(d, 'ws3r')), y


@idea(36)
def i36():
    meta = dict(idea='idea 31 without the alternation gate: the ws30r deep-last-extremum gate alone on ws10r extrema, '
                     'with the ws60r 50-cross window (no read of the latest ws60r-to-oob)',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r)',
                condition='a ws10r trough while ws30r\'s latest E1 trough <= 20 -> over77; a ws10r peak while ws30r\'s '
                          'latest E1 peak >= 80 -> under23; ' + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES)

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        return w60(d, ex, lambda e: last_deep(d, 'ws30r', e['known'], e['side'])), w60(d, ex)
    return meta, f, std_yes


@idea(37)
def i37():
    meta = dict(idea='idea 31 with a looser ws30r depth: latest same-kind extremum trough <= 25 / peak >= 75',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws30r\'s latest E1 trough <= 25 '
                          '-> over77; peaks mirror (>= 75) -> under23; ' + W60_TXT + '; base = every ws10r E1 extremum',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 AND events_predicted > 9 on both tables (idea 31)')

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        k = lambda e: lastev_opp(d, e['known'], e['side']) and last_deep(d, 'ws30r', e['known'], e['side'], 25, 75)
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.829 and r3['precision'] >= 0.817 and \
            r1['events_predicted'] > 9 and r3['events_predicted'] > 9
    return meta, f, y


def last_shallow_opp(d, line, T, s, lo=30, hi=70):
    """the line's latest OPPOSITE-kind extremum is shallow: for a trough prediction the latest peak <= hi; for a peak
    prediction the latest trough >= lo."""
    l = I1.last_ext_before(exs(d)[line], T, -s)
    return bool(l) and ((s == 1 and l['val'] <= hi) or (s == -1 and l['val'] >= lo))


@idea(38)
def i38():
    meta = dict(idea='idea 29 kept only when ws30r\'s latest OPPOSITE-kind extremum is shallow (for a trough: ws30r\'s '
                     'latest peak <= 70; for a peak: ws30r\'s latest trough >= 30)',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws30r\'s latest E1 peak <= 70 '
                          '-> over77; a ws10r peak while the latest is an over77 AND ws30r\'s latest E1 trough >= 30 -> '
                          'under23; ' + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05)')

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        k = lambda e: lastev_opp(d, e['known'], e['side']) and last_shallow_opp(d, 'ws30r', e['known'], e['side'])
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.829 and r3['precision'] >= 0.817
    return meta, f, y


@idea(39)
def i39():
    meta = dict(idea='x-axis, one line: idea 29 kept only when the ws10r extremum sits <= 60 min (one ws60r bar) before '
                     'its known row (a quick return through 50 after the trough / peak)',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND (known row - trough row) <= 60 '
                          'min -> over77; peaks mirror -> under23; ' + W60_TXT + '; base = every ws10r E1 extremum. The '
                          'feature was picked from an orientation scan of idea 29 (median 40 min); 60 min is ws60r\'s bar',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05)')

    def f(d):
        ex = h6.ext_close(d, 'ws10r'); lim = 60 // d['step']
        k = lambda e: lastev_opp(d, e['known'], e['side']) and (e['known'] - e['at']) <= lim
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.829 and r3['precision'] >= 0.817
    return meta, f, y


def quick(d, e, mins=60):
    return (e['known'] - e['at']) <= mins // d['step']


@idea(40)
def i40():
    meta = dict(idea='idea 39 (quick return) AND idea 32\'s union gate (ws15r+ws30r 50-side OR ws30r deep last extremum)',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND (known row - trough row) <= 60 '
                          'min AND EITHER (ws15r and ws30r latest 50-cross over 50) OR (ws30r latest E1 trough <= 20) -> '
                          'over77; peaks mirror -> under23; ' + W60_TXT + '; base = every ws10r E1 extremum',
                yes_if=STD_YES + '; AND precision >= 0.886 / 0.870 (idea 39 + 0.05) on 1min / 3min AND '
                                 'events_predicted >= 12 on both (idea 32)')

    def f(d):
        ex = h6.ext_close(d, 'ws10r'); ph = phases(d)
        k = lambda e: lastev_opp(d, e['known'], e['side']) and quick(d, e) and (
            (ph['ws15r'][e['known']] == e['side'] and ph['ws30r'][e['known']] == e['side']) or
            last_deep(d, 'ws30r', e['known'], e['side']))
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.886 and r3['precision'] >= 0.870 and \
            r1['events_predicted'] >= 12 and r3['events_predicted'] >= 12
    return meta, f, y


@idea(41)
def i41():
    meta = dict(idea='idea 40 without the alternation gate (lines only + the ws60r 50-cross window): no read of the '
                     'latest ws60r-to-oob',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r)',
                condition='a ws10r trough with (known row - trough row) <= 60 min AND EITHER (ws15r and ws30r latest '
                          '50-cross over 50) OR (ws30r latest E1 trough <= 20) -> over77; peaks mirror -> under23; '
                          + W60_TXT + '; base = every ws10r E1 extremum',
                yes_if=STD_YES)

    def f(d):
        ex = h6.ext_close(d, 'ws10r'); ph = phases(d)
        k = lambda e: quick(d, e) and (
            (ph['ws15r'][e['known']] == e['side'] and ph['ws30r'][e['known']] == e['side']) or
            last_deep(d, 'ws30r', e['known'], e['side']))
        return w60(d, ex, k), w60(d, ex)
    return meta, f, std_yes


@idea(42)
def i42():
    meta = dict(idea='idea 33 (ws15r deep last extremum, the long-lead gate) plus idea 39\'s quick return of the ws10r '
                     'extremum',
                lines=['ws10r', 'ws15r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws15r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws15r\'s latest E1 trough <= 20 '
                          'AND (known row - trough row) <= 60 min -> over77; peaks mirror -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum',
                yes_if=STD_YES + '; AND precision >= 0.879 / 0.850 (idea 33 + 0.05) AND median lead >= 400 on both')

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        k = lambda e: lastev_opp(d, e['known'], e['side']) and quick(d, e) and \
            last_deep(d, 'ws15r', e['known'], e['side'])
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.879 and r3['precision'] >= 0.850 and \
            r1['median_lead_min'] >= 400 and r3['median_lead_min'] >= 400
    return meta, f, y


@idea(43)
def i43():
    meta = dict(idea='x-axis, two lines: idea 29 kept only when the ws10r extremum sits on a LATER row than ws30r\'s '
                     'latest same-kind extremum (ws30r made its trough / peak first)',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND its row > the row of ws30r\'s '
                          'latest E1 trough known at or before T -> over77; peaks mirror -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05)')

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        def k(e):
            l = I1.last_ext_before(exs(d)['ws30r'], e['known'], e['side'])
            return lastev_opp(d, e['known'], e['side']) and bool(l) and e['at'] > l['at']
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.829 and r3['precision'] >= 0.817
    return meta, f, y


@idea(44)
def i44():
    meta = dict(idea='idea 32\'s gates on a ws10r extremum known EARLIER: E2 (a 10-point turn inside the 50-side '
                     'stretch) instead of the 50 re-cross',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=I1.E2_TXT(10) + ' (on ws10r); ws30r by E1',
                condition='a ws10r trough (E2, delta 10) while the latest ws60r-to-oob is an under23 AND EITHER (ws15r '
                          'and ws30r latest 50-cross over 50) OR (ws30r latest E1 trough <= 20) -> over77; peaks mirror '
                          '-> under23; ' + W60_TXT + '; base = every ws10r E2 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.865 / 0.839 (idea 32) AND median lead > 295 / 294 (idea 32)')

    def f(d):
        ex = h6.ext_turn(d, 'ws10r', 10); ph = phases(d)
        k = lambda e: lastev_opp(d, e['known'], e['side']) and (
            (ph['ws15r'][e['known']] == e['side'] and ph['ws30r'][e['known']] == e['side']) or
            last_deep(d, 'ws30r', e['known'], e['side']))
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.865 and r3['precision'] >= 0.839 and \
            r1['median_lead_min'] > 295 and r3['median_lead_min'] > 294
    return meta, f, y


@idea(45)
def i45():
    meta = dict(idea='idea 40 with ws15r\'s deep last extremum (idea 33, the long-lead gate) added to the union',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND (known row - trough row) <= 60 '
                          'min AND ANY of (ws15r and ws30r latest 50-cross over 50), (ws30r latest E1 trough <= 20), '
                          '(ws15r latest E1 trough <= 20) -> over77; peaks mirror -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum',
                yes_if=STD_YES + '; AND precision >= 0.886 / 0.870 (idea 39 + 0.05) AND events_predicted >= 13 AND '
                                 'median lead >= 300 on both tables')

    def f(d):
        ex = h6.ext_close(d, 'ws10r'); ph = phases(d)
        k = lambda e: lastev_opp(d, e['known'], e['side']) and quick(d, e) and (
            (ph['ws15r'][e['known']] == e['side'] and ph['ws30r'][e['known']] == e['side']) or
            last_deep(d, 'ws30r', e['known'], e['side']) or last_deep(d, 'ws15r', e['known'], e['side']))
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.886 and r3['precision'] >= 0.870 and \
            r1['events_predicted'] >= 13 and r3['events_predicted'] >= 13 and \
            r1['median_lead_min'] >= 300 and r3['median_lead_min'] >= 300
    return meta, f, y


def since_last_ev_ext(d, T, s):
    """ws60r's lowest (trough prediction) / highest (peak prediction) value from the latest ws60r-to-oob row to T."""
    a = int(d['ev_i'][d['nxt'][T] - 1]) if d['nxt'][T] > 0 else (int(d['ev_i'][-1]) if d['nxt'][T] < 0 else 0)
    seg = d['ws60r'][a:T + 1]
    return seg.min() if s == 1 else seg.max()


@idea(46)
def i46():
    meta = dict(idea='depth of ws60r itself: idea 29 kept only when ws60r went deep past the oob after the latest '
                     'ws60r-to-oob (trough prediction: ws60r\'s lowest since the latest under23 <= 10; peak: highest '
                     'since the latest over77 >= 90)',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ws60r\'s running extreme from the latest '
                                                               'ws60r-to-oob row to T',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND min(ws60r over [that event '
                          'row, T]) <= 10 -> over77; peaks mirror (max >= 90) -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum. 10/90 from the orientation scan of idea 29 (median 9.4)',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05)')

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        def k(e):
            T, s = e['known'], e['side']
            if not lastev_opp(d, T, s):
                return False
            v = since_last_ev_ext(d, T, s)
            return v <= 10 if s == 1 else v >= 90
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.829 and r3['precision'] >= 0.817
    return meta, f, y


def deep60(d, T, s):
    v = since_last_ev_ext(d, T, s)
    return v <= 10 if s == 1 else v >= 90


@idea(47)
def i47():
    meta = dict(idea='idea 40 (quick return + union gate) AND idea 46 (ws60r deep past the oob after the latest event)',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r); ws60r\'s '
                                                                         'running extreme since the latest event',
                condition='idea 40 AND (trough: min(ws60r since the latest under23) <= 10; peak: max(ws60r since the '
                          'latest over77) >= 90); ' + W60_TXT + '; base = every ws10r E1 extremum',
                yes_if=STD_YES + '; AND precision > idea 40 (0.933 1min, 0.920 3min) AND events_predicted >= 9 on both')

    def f(d):
        ex = h6.ext_close(d, 'ws10r'); ph = phases(d)
        k = lambda e: lastev_opp(d, e['known'], e['side']) and quick(d, e) and deep60(d, e['known'], e['side']) and (
            (ph['ws15r'][e['known']] == e['side'] and ph['ws30r'][e['known']] == e['side']) or
            last_deep(d, 'ws30r', e['known'], e['side']))
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] > 0.9333 and r3['precision'] > 0.92 and \
            r1['events_predicted'] >= 9 and r3['events_predicted'] >= 9
    return meta, f, y


@idea(48)
def i48():
    meta = dict(idea='idea 39 (quick return, all 15 reachable events) AND idea 46 (ws60r deep past the oob after the '
                     'latest event), no ws15r / ws30r gate',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ws60r\'s running extreme since the latest '
                                                               'event',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND (known row - trough row) <= 60 '
                          'min AND min(ws60r since that under23) <= 10 -> over77; peaks mirror (max >= 90) -> under23; '
                          + W60_TXT + '; base = every ws10r E1 extremum',
                yes_if=STD_YES + '; AND precision >= 0.886 / 0.870 (idea 39 + 0.05) AND events_predicted >= 10 on both')

    def f(d):
        ex = h6.ext_close(d, 'ws10r')
        k = lambda e: lastev_opp(d, e['known'], e['side']) and quick(d, e) and deep60(d, e['known'], e['side'])
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.886 and r3['precision'] >= 0.870 and \
            r1['events_predicted'] >= 10 and r3['events_predicted'] >= 10
    return meta, f, y


def n50_since_ev(d, T):
    a = int(d['ev_i'][d['nxt'][T] - 1]) if d['nxt'][T] > 0 else (int(d['ev_i'][-1]) if d['nxt'][T] < 0 else 0)
    seg = d['ws60r'][a:T + 1]
    return int(((seg[:-1] - 50) * (seg[1:] - 50) < 0).sum())


@idea(49)
def i49():
    meta = dict(idea='idea 40 OR (alternation + quick return + ws60r has crossed 50 at least twice since the latest '
                     'ws60r-to-oob, i.e. at least one ws60r swing across 50 came back)',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND (known row - trough row) <= 60 '
                          'min AND ANY of (ws15r and ws30r latest 50-cross over 50), (ws30r latest E1 trough <= 20), '
                          '(ws60r crossed 50 >= 2 times between the latest event row and T) -> over77; peaks mirror -> '
                          'under23; ' + W60_TXT + '; base = every ws10r E1 extremum',
                yes_if=STD_YES + '; AND precision >= 0.886 / 0.870 (idea 39 + 0.05) AND events_predicted >= 14 on both')

    def f(d):
        ex = h6.ext_close(d, 'ws10r'); ph = phases(d)
        k = lambda e: lastev_opp(d, e['known'], e['side']) and quick(d, e) and (
            (ph['ws15r'][e['known']] == e['side'] and ph['ws30r'][e['known']] == e['side']) or
            last_deep(d, 'ws30r', e['known'], e['side']) or n50_since_ev(d, e['known']) >= 2)
        return w60(d, ex, k), w60(d, ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.886 and r3['precision'] >= 0.870 and \
            r1['events_predicted'] >= 14 and r3['events_predicted'] >= 14
    return meta, f, y


@idea(50)
def i50():
    meta = dict(idea='idea 49\'s gates with the long window: the prediction lasts until the next ws60r-to-oob (S1), '
                     'beside idea 26 (alternation alone, same window)',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r)',
                condition='idea 49\'s rule (alternation + quick return + ANY of the ws15r/ws30r 50-side pair, ws30r deep '
                          'last trough / peak, ws60r crossed 50 >= 2 times since the latest event); ' + S1_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision > idea 26 (0.926 1min, 0.917 3min) AND events_predicted >= 14 on both')

    def f(d):
        ex = h6.ext_close(d, 'ws10r'); ph = phases(d)
        k = lambda e: lastev_opp(d, e['known'], e['side']) and quick(d, e) and (
            (ph['ws15r'][e['known']] == e['side'] and ph['ws30r'][e['known']] == e['side']) or
            last_deep(d, 'ws30r', e['known'], e['side']) or n50_since_ev(d, e['known']) >= 2)
        return [(e['known'], e['side']) for e in ex if k(e)], ex_preds(ex)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] > 0.9265 and r3['precision'] > 0.9167 and \
            r1['events_predicted'] >= 14 and r3['events_predicted'] >= 14
    return meta, f, y


if __name__ == '__main__':
    n = int(sys.argv[1])
    learned = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else ''
    meta, f, yes = I[n]()
    h6b.run(n, meta, f, yes, dry='--dry' in sys.argv, learned=learned)
