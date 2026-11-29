"""agent03 chat round 1: ONE scorer for every candidate's predictions (auth_*.json from chat1_dump.py, mine_*.json from
chat1_mine.py). Standard reading: a prediction at row p is correct when the next ws60r-to-oob after p is its kind; it
lasts until that event. (row, kind) pairs are counted once.
Per table it prints:
  C/P            correct / predictions
  ev             events with >= 1 correct prediction in the gap before them (of 17)
  clean          events with >= 1 correct AND no wrong prediction in the gap before them (of 17) = episodes right
  wrongep        events whose gap holds >= 1 wrong prediction
  lead           median over the predicted events of the EARLIEST correct prediction's lead (min)
  called         median over the called events of the lead from the first row of the unbroken run of correct
                 predictions that ends at the event (agent04's 'called' lead); an event is called when that run exists
  lead17         median over all 17 events of the earliest correct lead, a missed event = 0 min
  cover          sum of earliest correct leads / sum of the 17 gaps (gap = event ts - previous event ts; the first
                 event's gap runs from the window open 2026-09-28 00:00:00)
  order          the event-order control at the same rows: 'the opposite kind of the last ws60r-to-oob' is correct
  base           every R1 extremum of the trigger lines, same kind, at ws60r's level (H.base_at_level_kind)
  held           days (of 7) whose precision > that day's base at level
python3 chat1_score.py [CID ...]"""
import json, os, sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H

DIR = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03/chat1'
L5 = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r']
TRIG = {'C1': ['ws3r'], 'C2': ['ws3r'], 'C3': ['ws3r'], 'C4': ['ws3r'], 'C5': ['ws3r'],
        'C6': ['ws3r', 'ws15r', 'ws30r'], 'C7': ['ws3r', 'ws15r', 'ws30r'], 'C8': ['ws3r', 'ws15r', 'ws30r'],
        'C9': ['ws3r'], 'C10': ['ws3r', 'ws15r', 'ws30r'], 'C11': L5, 'C12': ['ws3r'], 'C13': ['ws3r'],
        'C14': ['ws3r'], 'C15': ['ws5r'], 'C16': L5, 'C17': ['ws3r', 'ws5r', 'ws30r'], 'C18': ['ws3r', 'ws30r'],
        'C19': ['ws3r', 'ws5r'], 'C20': ['ws5r', 'ws30r'], 'C36': ['ws3r'], 'C38': L5, 'C39': ['ws5r'],
        'C46': ['ws3r', 'ws5r', 'ws10r'], 'C47': ['ws3r', 'ws5r', 'ws10r'], 'C48': ['ws3r'],
        'C49': ['ws3r', 'ws5r', 'ws10r'], 'C50': ['ws5r']}


def trig_of(cid):
    if cid in TRIG:
        return TRIG[cid]
    m = json.load(open('%s/mine_%s.json' % (DIR, cid)))
    return m.get('_trig', ['ws3r'])


def preds_rows(d, P):
    idx = {int(t): i for i, t in enumerate(d['ts_ms'])}
    return sorted(set((idx[int(t)], k) for t, k in P))


def score(d, preds, trig):
    r = H.score_x(d, preds)
    ev_row, ev_kind, ts = d['ev_row'], d['ev_kind'], d['ts_ms']
    per = {j: [] for j in range(len(ev_row))}
    for p, k, ok in r['_rows']:
        per[int(np.searchsorted(ev_row, p, side='right'))].append((p, ok))
    gaps, first, called = [], {}, {}
    w0 = int(np.flatnonzero(d['in_window'])[0])
    for j in range(len(ev_row)):
        prev = ev_row[j - 1] if j else w0
        gaps.append((ts[ev_row[j]] - ts[prev]) / 60000.0)
        rows = sorted(per[j])
        oks = [p for p, ok in rows if ok]
        if oks:
            first[j] = (ts[ev_row[j]] - ts[oks[0]]) / 60000.0
        run = None
        for p, ok in rows:
            if ok and run is None:
                run = p
            elif not ok:
                run = None
        if run is not None:
            called[j] = (ts[ev_row[j]] - ts[run]) / 60000.0
    wrong = [j for j in per if any(not ok for p, ok in per[j])]
    clean = [j for j in first if j not in wrong]
    l17 = [first.get(j, 0.0) for j in range(len(ev_row))]
    base_preds = []
    for L in trig:
        base_preds += H.ext_preds(H.ext_stretch(d, L))
    base_preds = sorted(set(base_preds))
    b = H.score_x(d, base_preds)
    lv, pdb, atl, bkl, mixed = H.base_at_level_kind(d, b, r)
    oc, on = H.order_rate(d, r)
    return dict(C=r['correct'], P=r['predictions'], prec=r['precision'], ev=len(first), clean=len(clean),
                wrongep=len(wrong), lead=r['median_lead_min'],
                called=float(np.median(list(called.values()))) if called else None, ncalled=len(called),
                lead17=float(np.median(l17)), mean17=float(np.mean(l17)), cover=sum(l17) / sum(gaps),
                order=(oc, on), base=lv, held=H.held_level(r, pdb), per_day=r['per_day'],
                first={int(j): v for j, v in first.items()}, wrong=wrong, gaps=gaps,
                nwrong=r['predictions'] - r['correct'])


def load_preds(cid):
    for pre in ('auth_', 'mine_', ''):
        p = '%s/%s%s.json' % (DIR, pre, cid)
        if os.path.exists(p):
            return json.load(open(p)), pre
    raise SystemExit('no preds for ' + cid)


def run(cid, src=None):
    P, pre = load_preds(cid) if src is None else (json.load(open(src)), 'x')
    P = {k: v for k, v in P.items() if not k.startswith('_')}
    out = {}
    for k in ('1min', '3min'):
        d = H.get(k)
        out[k] = score(d, preds_rows(d, P[k]), trig_of(cid))
    return out


def fmt(cid, o):
    s = '%-6s' % cid
    for k in ('1min', '3min'):
        x = o[k]
        s += ' | %s %d/%d=%.3f ev%d clean%d wep%d lead%s called%s(%d) l17 %.0f cov %.2f ord %d/%d=%.3f base %.2f h%d' % (
            k[:2], x['C'], x['P'], x['prec'] or 0, x['ev'], x['clean'], x['wrongep'], x['lead'], x['called'],
            x['ncalled'], x['lead17'], x['cover'], x['order'][0], x['order'][1],
            x['order'][0] / x['order'][1] if x['order'][1] else -1, x['base'] or -1, x['held'])
    return s


if __name__ == '__main__':
    ids = sys.argv[1:] or sorted(TRIG, key=lambda c: int(c[1:]))
    allo = {}
    for c in ids:
        o = run(c); allo[c] = o
        print(fmt(c, o))
    json.dump(allo, open(DIR + '/scored_%s.json' % ('all' if not sys.argv[1:] else '_'.join(ids)), 'w'))
