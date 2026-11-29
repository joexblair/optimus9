"""Chat round 1 (agent04): score every captured candidate with ONE scorer, both tables, and check it against the numbers
its author reported. Scoring = the brief's standard reading: a prediction (row T where it is known, kind) is correct when
the next ws60r-to-oob (D.events, 50-crossed) after T is its kind (agent06's W60 ideas carry their own end row h: correct
only when that event comes at or before h). In-window rows with a next event only; (row, kind) counted once.
Columns:
  P/C          predictions / correct
  evp, lead    events with >= 1 correct prediction / median over those events of the EARLIEST correct prediction's lead
               (the authors' convention)
  called, clead  events whose predictions END in an unbroken run of correct ones / median lead from the first row of
               that run (every prediction from then to the event points at it)
  m17          mean called lead over all 17 events, an event not called = 0 min (one number for reach x coverage)
  gw           gaps (events) with >= 1 wrong prediction pointing at them
  fig          the first prediction after each event (or the window open) is right: correct / gaps with a prediction
  alt          event-order control at the SAME rows: the opposite of the last ws60r-to-oob at or before T; rows before the
               first event in the window have no last event and are left out (n shown)
  lvl          base at ws60r level (D.base_at_level) from the author's own base rows, re-run here
  held         days (of 7) whose precision > that day's level base (a day where both are 1.000 holds)
Run: python3 score.py            -> prints the table and writes chat1/score.json"""
import json
import os
import sys

import numpy as np

ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ROOT)
import io
_o = sys.stdout; sys.stdout = io.StringIO()
import data as D
sys.stdout = _o
HERE = os.path.dirname(os.path.abspath(__file__))
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')
STEP = {'1min': 1, '3min': 3}
# reported: id -> (P, C, evp, lead, held, base) per table, from the round-1 candidate list
REP = {
 'C1': ((158, 158, 17, 477, 7, .615), (116, 116, 17, 462, 7, .626)),
 'C2': ((155, 155, 15, 536, 7, .622), (116, 116, 15, 534, 7, .634)),
 'C3': ((167, 164, 17, 480, 7, .612), (125, 122, 17, 462, 7, .624)),
 'C4': ((104, 104, 14, 567, 7, .649), (79, 79, 13, 597, 7, .653)),
 'C5': ((61, 61, 17, 234, 7, .562), (43, 43, 17, 198, 7, .581)),
 'C6': ((282, 270, 17, 465, 7, .596), (207, 199, 17, 465, 7, .616)),
 'C7': ((269, 252, 17, 480, 7, .584), (201, 188, 17, 480, 7, .597)),
 'C8': ((199, 194, 15, 465, 7, .664), (149, 146, 15, 465, 7, .68)),
 'C9': ((178, 168, 15, 536, 7, .646), (138, 130, 15, 534, 7, .649)),
 'C10': ((140, 132, 17, 320, 7, .543), (94, 89, 17, 324, 7, .561)),
 'C11': ((400, 399, 17, 486, 7, .6056), (276, 276, 17, 486, 7, .6184)),
 'C12': ((204, 203, 17, 486, 7, .5355), (155, 153, 17, 486, 7, .5371)),
 'C13': ((197, 196, 17, 477, 7, .5414), (152, 150, 17, 462, 7, .5411)),
 'C14': ((177, 176, 17, 477, 7, .5335), (138, 136, 17, 462, 7, .5328)),
 'C15': ((112, 111, 15, 520, 7, .6355), (76, 76, 15, 519, 7, .6775)),
 'C16': ((149, 149, 15, 536, 7, .495), (131, 131, 15, 534, 7, .487)),
 'C17': ((109, 109, 15, 536, 7, .51), (94, 94, 15, 534, 7, .496)),
 'C18': ((67, 67, 14, 567, 7, .517), (60, 60, 14, 565.5, 7, .507)),
 'C19': ((83, 83, 14, 565.5, 7, .498), (75, 75, 14, 526.5, 7, .482)),
 'C20': ((69, 69, 14, 560, 7, .522), (56, 56, 14, 559.5, 7, .517)),
 'C21': ((17, 16, 16, 402.5, 7, .495), (16, 16, 16, 433.5, 7, .488)),
 'C22': ((16, 15, 15, 416, 7, .57), (16, 15, 15, 417, 7, .595)),
 'C23': ((15, 15, 15, 336, 7, .486), (15, 15, 15, 336, 7, .478)),
 'C24': ((57, 53, 14, 330, 7, .491), (52, 45, 14, 330, 7, .481)),
 'C25': ((38, 37, 11, 365, 7, .49), (32, 29, 11, 345, 7, .48)),
 'C26': ((68, 63, 15, 488, 6, .5813), (60, 55, 15, 486, 6, .5629)),
 'C27': ((59, 56, 15, 390, 6, .5624), (55, 53, 15, 423, 6, .5674)),
 'C28': ((63, 59, 15, 390, 7, .4732), (59, 55, 15, 390, 7, .4757)),
 'C29': ((25, 23, 8, 381.5, 5, .4555), (20, 18, 8, 354, 5, .4618)),
 'C30': ((29, 27, 9, 365, 5, .4533), (24, 22, 9, 345, 5, .4559)),
 'C31': ((20, 20, 15, 357, 7, .593), (20, 20, 15, 357, 7, .589)),
 'C32': ((37, 37, 15, 358, 7, .62), (32, 32, 15, 357, 7, .607)),
 'C33': ((16, 16, 14, 289.5, 7, .587), (16, 16, 14, 285, 7, .582)),
 'C34': ((15, 15, 9, 418, 6, .568), (13, 12, 9, 414, 6, .55)),
 'C35': ((32, 32, 5, 515, 5, .571), (23, 23, 5, 504, 5, .589)),
 'C36': ((75, 72, 15, 536, 7, .498), (70, 67, 15, 519, 7, .486)),
 'C37': ((37, 36, 12, 523.5, 7, .506), (32, 31, 12, 523.5, 7, .495)),
 'C38': ((255, 240, 15, 536, 7, .495), (225, 211, 15, 534, 7, .487)),
 'C39': ((65, 62, 15, 520, 7, .5), (57, 54, 15, 510, 7, .485)),
 'C40': ((110, 105, 15, 477, 7, .499), (99, 94, 15, 462, 7, .492)),
 'C41': ((64, 64, 16, 295, 7, .5), (44, 44, 15, 309, 7, .503)),
 'C42': ((102, 95, 16, 275, 7, .502), (70, 64, 15, 270, 7, .506)),
 'C43': ((115, 108, 16, 275, 7, .5), (68, 64, 14, 274.5, 7, .498)),
 'C44': ((60, 54, 14, 275, 7, .505), (40, 36, 14, 274.5, 7, .509)),
 'C45': ((47, 45, 12, 328, 7, .504), (30, 29, 11, 345, 7, .508)),
 'C46': ((294, 292, 17, 480, 7, .6336), (209, 209, 17, 465, 7, .6446)),
 'C47': ((384, 380, 17, 477, 7, .5322), (268, 266, 17, 468, 7, .5465)),
 'C48': ((213, 209, 17, 477, 7, .5653), (161, 159, 17, 462, 7, .5738)),
 'C49': ((396, 387, 15, 536, 7, .5972), (274, 268, 15, 534, 7, .6044)),
 'C50': ((77, 77, 15, 535, 7, .691), (54, 54, 13, 576, 7, .7224)),
}
_D = {}


def get(k):
    if k not in _D:
        _o = sys.stdout; sys.stdout = io.StringIO()
        d = D.load(k)
        sys.stdout = _o
        ev = D.events(d)
        evi = np.array([e['i'] for e in ev], int)
        evk = np.array([e['kind'] for e in ev])
        idx = {t: i for i, t in enumerate(d['ts_utc'])}
        _D[k] = (d, ev, evi, evk, idx)
    return _D[k]


def resolve(k, P):
    """P: [[ts, kind, h_ts|None]] -> sorted unique list of (row, kind, ok, j) for in-window rows with a next event."""
    d, ev, evi, evk, idx = get(k)
    seen, out = set(), []
    for ts, kind, h in P:
        r = idx[ts]
        if not d['in_window'][r] or (r, kind) in seen:
            continue
        j = int(np.searchsorted(evi, r, side='right'))
        if j >= len(evi):
            continue
        seen.add((r, kind))
        ok = evk[j] == kind and (h is None or evi[j] <= idx[h])
        out.append((r, kind, bool(ok), j))
    out.sort()
    return out


def score(k, P, B):
    d, ev, evi, evk, idx = get(k)
    st = STEP[k]
    R = resolve(k, P)
    Bq = resolve(k, B)
    C = sum(x[2] for x in R)
    byj, first = {}, {}
    for r, kind, ok, j in R:
        byj.setdefault(j, []).append((r, ok))
        if ok and j not in first:
            first[j] = r
    called = {}
    for j, L in byj.items():
        run = None
        for r, ok in L:
            if ok and run is None:
                run = r
            elif not ok:
                run = None
        if run is not None:
            called[j] = (evi[j] - run) * st
    leads = {j: (evi[j] - r) * st for j, r in first.items()}
    gw = sum(1 for j, L in byj.items() if any(not ok for r, ok in L))
    fig = (sum(1 for j, L in byj.items() if L[0][1]), len(byj))
    # event-order control at the same rows
    an, ac = 0, 0
    for r, kind, ok, j in R:
        if j == 0:
            continue
        an += 1
        alt = 'over77' if evk[j - 1] == 'under23' else 'under23'
        ac += evk[j] == alt
    # level base from the author's base rows
    lvl, held, per_day = None, 0, {}
    br = [x[0] for x in Bq]; bo = [x[2] for x in Bq]; ir = [x[0] for x in R]
    if ir and br:
        rate, _ = D.base_at_level(d, br, bo, ir)
        lvl = float(rate)
    for dd in DAYS:
        m = [x for x in R if d['date'][x[0]] == dd]
        c, p = sum(x[2] for x in m), len(m)
        per_day[dd] = [c, p]
        if not p:
            continue
        bm = [x for x in Bq if d['date'][x[0]] == dd]
        if not bm:
            continue
        lb, _ = D.base_at_level(d, [x[0] for x in bm], [x[2] for x in bm], [x[0] for x in m])
        if lb != lb:
            continue
        if c / p > lb or (lb == 1.0 and c == p):
            held += 1
    med = lambda v: float(np.median(list(v))) if v else None
    return {'P': len(R), 'C': int(C), 'prec': C / len(R) if R else None, 'evp': len(first), 'lead': med(leads.values()),
            'called': len(called), 'clead': med(called.values()),
            'm17': float(sum(called.values()) / len(ev)), 'm17e': float(sum(leads.values()) / len(ev)),
            'gw': gw, 'fig': fig, 'alt': (ac, an), 'lvl': lvl, 'held': held, 'per_day': per_day,
            'per_event': {d['ts_utc'][evi[j]][5:16] + ' ' + evk[j]: [leads.get(j), called.get(j)] for j in range(len(ev))}}


def main():
    out = {}
    hdr = ('| id | table | P/C reported | P/C re-run | evp rep / re-run | lead rep / re-run | held rep / re-run | lvl rep / re-run '
           '| match | called | called lead | m17 | gaps with a wrong | first-in-gap | event-order control at same rows |')
    print(hdr); print('|' + '---|' * hdr.count('|')[:-1] if False else '|' + '---|' * (hdr.count('|') - 1))
    for i in range(1, 51):
        cid = 'C%d' % i
        p = os.path.join(HERE, 'preds', cid + '.json')
        if not os.path.exists(p):
            continue
        g = json.load(open(p))
        out[cid] = {}
        for t, k in enumerate(('1min', '3min')):
            s = score(k, g[k], g['b' + k])
            rp = REP[cid][t]
            match = (s['P'] == rp[0] and s['C'] == rp[1] and s['evp'] == rp[2] and s['lead'] is not None
                     and abs(s['lead'] - rp[3]) < 0.01)
            s['match'] = match
            out[cid][k] = s
            print('| %s | %s | %d/%d | %d/%d | %d / %d | %s / %s | %d / %d | %.3f / %s | %s | %d/17 | %s | %.1f | %d | %d/%d | %d/%d = %.3f |' % (
                cid, k, rp[1], rp[0], s['C'], s['P'], rp[2], s['evp'], rp[3], s['lead'], rp[4], s['held'], rp[5],
                '-' if s['lvl'] is None else '%.3f' % s['lvl'], 'yes' if match else 'NO', s['called'], s['clead'],
                s['m17'], s['gw'], s['fig'][0], s['fig'][1], s['alt'][0], s['alt'][1],
                s['alt'][0] / s['alt'][1] if s['alt'][1] else float('nan')))
    json.dump(out, open(os.path.join(HERE, 'score.json'), 'w'), indent=0, default=lambda o: o.item() if hasattr(o, 'item') else str(o))


if __name__ == '__main__':
    main()
