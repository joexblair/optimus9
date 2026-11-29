"""rank the whole ledger (sitting 3's ranking): rank of the 95% Wilson lower bound on episodes (correct / distinct
(event, kind) pairs, mean of both tables) + rank of the median lead (mean of both tables), over every entry with at
least 8 of 17 events predicted on both tables; one entry per line set (the best-ranked)."""
import json, math
import numpy as np

L = [json.loads(s) for s in open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10/ledger.jsonl')]


def wil(c, n, z=1.96):
    if n == 0:
        return 0.0
    p = c / n
    return (p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / (1 + z * z / n)


def rk(v):
    v = np.asarray(v, float)
    o = np.argsort(v, kind='stable'); r = np.empty(len(v)); r[o] = np.arange(1, len(v) + 1)
    for x in np.unique(v):                       # ties -> mean rank
        m = v == x; r[m] = r[m].mean()
    return r


rows = []
for e in L:
    a, b = e['1min'], e['3min']
    if a['events_predicted'] < 8 or b['events_predicted'] < 8:
        continue
    rows.append((e['n'], tuple(sorted(e['lines'])), np.mean([wil(*a['episodes']), wil(*b['episodes'])]),
                 np.mean([a['median_lead_min'], b['median_lead_min']]), a, b, e))
S = rk([-r[2] for r in rows]) + rk([-r[3] for r in rows])
seen = set()
for s, r in sorted(zip(S, rows), key=lambda z: z[0]):
    if r[1] in seen:
        continue
    seen.add(r[1])
    n, ln, w, ld, a, b, e = r
    print(n, s, ','.join(ln), 'wil %.3f lead %.1f' % (w, ld),
          '| 1m %d/%d ev %d ep %s lead %s held %d base %s | 3m %d/%d ev %d ep %s lead %s held %d base %s' % (
              a['correct'], a['predictions'], a['events_predicted'], a['episodes'], a['median_lead_min'], a['days_held'],
              e['base']['1min']['precision_at_level'], b['correct'], b['predictions'], b['events_predicted'],
              b['episodes'], b['median_lead_min'], b['days_held'], e['base']['3min']['precision_at_level']))
    if len(seen) >= 10:
        break


def rank2(top=10):
    """sitting 4 ranking: the failures counted per event as well as per wrong episode. Reliability = 95% Wilson lower
    bound of correct episodes / (distinct episodes + events not predicted), mean of both tables; plus the rank of the
    median lead (mean of both tables). Entries with >= 8 of 17 events on both tables; one entry per line set."""
    rows = []
    for e in L:
        a, b = e['1min'], e['3min']
        if a['events_predicted'] < 8 or b['events_predicted'] < 8:
            continue
        rel = np.mean([wil(x['episodes'][0], x['episodes'][1] + x['events'] - x['events_predicted']) for x in (a, b)])
        rows.append((e['n'], tuple(sorted(e['lines'])), rel, np.mean([a['median_lead_min'], b['median_lead_min']]), a,
                     b, e))
    S = rk([-r[2] for r in rows]) + rk([-r[3] for r in rows])
    seen = set(); out = []
    for s, r in sorted(zip(S, rows), key=lambda z: z[0]):
        if r[1] in seen:
            continue
        seen.add(r[1]); out.append((s, r))
        n, ln, w, ld, a, b, e = r
        print(n, s, ','.join(ln), 'rel %.3f lead %.1f' % (w, ld),
              '| 1m %d/%d ev %d ep %s lead %s | 3m %d/%d ev %d ep %s lead %s' % (
                  a['correct'], a['predictions'], a['events_predicted'], a['episodes'], a['median_lead_min'],
                  b['correct'], b['predictions'], b['events_predicted'], b['episodes'], b['median_lead_min']))
        if len(out) >= top:
            break
    return out


if __name__ == '__main__':
    print('--- rank2 (failures per event and per wrong episode)')
    rank2()
