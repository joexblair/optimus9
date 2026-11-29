"""agent08 chat round 2: score C51-C64 (and causal variants) from the captured parts (cap.py / cap2.py) with xs.score.
python3 -B xs2.py  -> prints the tables, writes capt/xs2.json

Union = every (row, kind) of every member; a pair counts once. Members come from their authors' own builders.
Columns as in xs.py. ev_any / lead_any = events with >= 1 correct call / median earliest-correct lead (the authors'
reading). mean17 = mean over all 17 events of the unbroken-correct-run lead (0 when the event's last call is wrong).
held = days (of 7) whose precision is above the author's reported base.
"""
import json
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402

ME = xs.ME
T = xs.T


def P(cid):
    z = json.load(open(ME + 'capt/%s.json' % cid))
    return {k: [tuple(p) for p in z[k]['preds']] for k in T}


def U(*ids):
    G = [P(c) for c in ids]
    return {k: sorted(set(p for g in G for p in g[k])) for k in T}


# id -> (members, author's reported numbers from the candidate list: (C, P, ev, lead) per table, author's base)
NEW = {
    'C51': (('A01NEW1',), ((338, 338, 17, 477), (240, 240, 17, 465)), (0.653, 0.662)),
    'C63': (('V3',), ((338, 338, 17, 477), (240, 240, 17, 465)), (0.6531, 0.6624)),
    'C52': (('A01NEW2',), ((266, 266, 17, 477), (191, 191, 17, 465)), (0.641, 0.65)),
    'C64': (('V4',), ((266, 266, 17, 477), (191, 191, 17, 465)), (0.6472, 0.6584)),
    'C53': (('A03NEW1x',), ((314, 314, 17, 477), (230, 230, 17, 465)), (0.6478, 0.6558)),
    'C54': (('C1', 'C16', 'C41c'), ((282, 282, 17, 536), (217, 217, 17, 534)), (0.4964, 0.4961)),
    'C55': (('C1', 'C41c'), ((183, 183, 17, 536), (133, 133, 17, 534)), (0.5025, 0.5056)),
    'C56': (('C48c4',), ((212, 216, 17, 477), (161, 165, 17, 462)), (0.5045, 0.5058)),
    'C57': (('C16', 'C41', 'C1'), ((282, 282, 17, 536), (218, 218, 17, 534)), (0.496, 0.488)),
    'C58': (('C32', 'C41'), ((100, 100, 16, 378), (76, 76, 16, 379.5)), (0.593, 0.599)),
    'C59': (('C48c',), ((212, 216, 17, 477), (161, 165, 17, 462)), (0.5668, 0.5758)),
    'C60': (('A01NEW1', 'C41'), ((354, 354, 17, 536), (253, 253, 17, 534)), (0.499, 0.499)),
    'C61': (('A01NEW2', 'C41'), ((282, 282, 17, 536), (204, 204, 17, 534)), (0.502, 0.506)),
    'C62': (('C41', 'C32'), ((100, 100, 16, 378), (76, 76, 16, 379.5)), (0.501, 0.505)),
    # causal variants (C41 -> C41c), not candidates yet
    'C57c': (('C16', 'C41c', 'C1'), None, None),
    'C58c': (('C32', 'C41c'), None, None),
    'C60c': (('A01NEW1', 'C41c'), None, None),
    'C61c': (('A01NEW2', 'C41c'), None, None),
    'C53+C41c': (('A03NEW1x', 'C41c'), None, None),
    'C53+C16+C41c': (('A03NEW1x', 'C16', 'C41c'), None, None),
    'C41': (('C41',), ((64, 64, 16, 295), (44, 44, 15, 309)), (0.5, 0.503)),
    'C41c': (('C41c',), None, None),
}


def held(r, base):
    n = 0
    for x in xs.DAYS:
        c, p = r['per_day'][x]
        n += bool(p) and c / p > base
    return n


if __name__ == '__main__':
    out = {}
    print('| id | members | table | author C/P, ev, lead | C/P | ev_any | lead_any | ev_clean | mean17 | wrong by event | held (author base) | match |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid, (mem, auth, base) in NEW.items():
        pr = U(*mem)
        out[cid] = {}
        for i, k in enumerate(T):
            r = xs.score(k, pr[k])
            out[cid][k] = r
            a = auth[i] if auth else None
            m = '-' if a is None else ('yes' if (r['C'], r['P'], r['ev_any'], r['lead_any']) == a else 'NO')
            print('| %s | %s | %s | %s | %d/%d | %d | %s | %d | %.1f | %s | %s | %s |' % (
                cid, '+'.join(mem), k, '-' if a is None else '%d/%d, %d, %s' % a, r['C'], r['P'], r['ev_any'],
                r['lead_any'], r['ev_clean'], r['mean17'], r['wrong_by_event'] or '-',
                '-' if base is None else '%d/7 (%.3f)' % (held(r, base[i]), base[i]), m))
    json.dump(out, open(ME + 'capt/xs2.json', 'w'), indent=0)
    # identity checks
    for a, b in (('A01NEW1', 'V3'), ('A01NEW2', 'V4'), ('A03NEW1', 'A03NEW1x'), ('C48c', 'C48c4')):
        pa, pb = P(a), P(b)
        print(a, 'vs', b, {k: (len(set(pa[k]) ^ set(pb[k])), len(pa[k]), len(pb[k])) for k in T})
