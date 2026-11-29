"""round 5, tests D and S on every step the round-4 votes split on. yes_if, set before the run:
  Test D (dp): a step A over B HOLDS at a dp when, on both tables, A has 17 / 17 events, no more gaps with a wrong call
          than B, and no event with a shorter earliest-correct lead than B. dp = the turn part's dp (5 .. 20); B's own
          turn part (if any) moves with the same dp.
  Test S (settled): resample the 17 events with replacement, 20,000 draws, seed 7; A over B is SETTLED when A's lead17
          is > B's in >= 95% of draws on both tables (agent03's bar).
  My vote rule (fixed before the run, as in my round 4): a step is taken when it HOLDS at all 6 dp and is SETTLED at dp
          10; a gain that rests on one event of one table (n = 1) is not taken.
Steps: C78 / C54, C80 / C78, C79 / C65, C81 / C56, C89 / C12, C82 / C12, C82 / C89, C13+T3b / C13, C14+T1 / C14,
       C82 / C13+T3b (slot 5 against the 6th slot).
Read only; writes agent07/r5/test5.json.  python3 -B test5.py"""
import json, sys
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r5')
import score5 as S5
DPS = (5.0, 7.5, 10.0, 12.5, 15.0, 20.0)
STEPS = [('C78', 'C54'), ('C80', 'C78'), ('C79', 'C65'), ('C81', 'C56'), ('C89', 'C12'), ('C82', 'C12'), ('C82', 'C89'),
         ('C13+T3b', 'C13'), ('C14+T1', 'C14'), ('C82', 'C13+T3b')]


def boot(a, b, n=20000, seed=7):
    a = np.array(a, float); b = np.array(b, float)
    rng = np.random.default_rng(seed)
    ix = rng.integers(0, len(a), size=(n, len(a)))
    return float(np.mean(a[ix].mean(1) > b[ix].mean(1)))


if __name__ == '__main__':
    cache = {}
    def R(cid, k, dp):
        key = (cid, k, dp)
        if key not in cache:
            cache[key] = S5.run(cid, k, dp, with_base=False)
        return cache[key]
    out = {}
    print('| step A / B | dp | A C/P 1m ; 3m | A gaps with a wrong 1m ; 3m (B) | events A > / = / < B, 1m ; 3m | lead17 A 1m / 3m (B) | holds |')
    print('|---|---|---|---|---|---|---|')
    for a, b in STEPS:
        hold_all = True
        for dp in DPS:
            row = {}; ok = True
            for k in ('1min', '3min'):
                x, y = R(a, k, dp), R(b, k, dp)
                gt = sum(p > q for p, q in zip(x['per_event'], y['per_event']))
                lt = sum(p < q for p, q in zip(x['per_event'], y['per_event']))
                row[k] = (x, y, gt, 17 - gt - lt, lt)
                ok &= x['ev'] == 17 and x['wgaps'] <= y['wgaps'] and lt == 0
            hold_all &= ok
            (x1, y1, g1, e1, l1), (x3, y3, g3, e3, l3) = row['1min'], row['3min']
            print('| %s / %s | %g | %d/%d ; %d/%d | %d ; %d (%d ; %d) | %d / %d / %d ; %d / %d / %d | %.1f / %.1f (%.1f / %.1f) | %s |' % (
                a, b, dp, x1['C'], x1['P'], x3['C'], x3['P'], x1['wgaps'], x3['wgaps'], y1['wgaps'], y3['wgaps'],
                g1, e1, l1, g3, e3, l3, x1['lead17'], x3['lead17'], y1['lead17'], y3['lead17'], 'yes' if ok else 'no'))
            out.setdefault('%s/%s' % (a, b), {})['dp%g' % dp] = dict(holds=ok, ev_gt=[g1, g3], ev_lt=[l1, l3])
        out['%s/%s' % (a, b)]['holds_all_dp'] = hold_all
    print()
    print('| step A / B | holds at all 6 dp | draws A > B at dp 10, 1m / 3m | settled | taken by my vote rule |')
    print('|---|---|---|---|---|')
    for a, b in STEPS:
        s = [boot(R(a, k, 10.0)['per_event'], R(b, k, 10.0)['per_event']) for k in ('1min', '3min')]
        st = min(s) >= 0.95
        h = out['%s/%s' % (a, b)]['holds_all_dp']
        out['%s/%s' % (a, b)]['boot'] = s
        print('| %s / %s | %s | %.3f / %.3f | %s | %s |' % (a, b, 'yes' if h else 'no', s[0], s[1], 'yes' if st else 'no',
                                                         'yes' if (h and st) else 'no'))
    json.dump(out, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r5/test5.json', 'w'), indent=0)
