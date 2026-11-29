"""round 1: per candidate, 'clean' gaps = events whose gap holds calls and every call in it is the event's kind (the gap
is the unit: 17 per table). inside = rows with 23 <= ws60r[k] <= 77. Score = clean_in(min over tables)/17 x inside lead (min)."""
import sys, json; sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09'); sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat')
import numpy as np, h9, r1_score as S
def clean(d, P):
    ev = d['ev']; ei = np.array([e['i'] for e in ev]); ek = [e['kind'] for e in ev]; by = {}
    for k, kind in sorted(set(P)):
        if d['in_window'][k]:
            j = int(np.searchsorted(ei, k, side='right'))
            if j < len(ei): by.setdefault(j, []).append(kind)
    return sum(1 for j, L in by.items() if all(q == ek[j] for q in L))
def run(name, get):
    out = {}
    for k in ('1min', '3min'):
        d = h9.load(k); P = get(k); w = d['ws60r']
        ins = [(a, b) for a, b in P if 23 <= w[a] <= 77]
        I = S.block(d, ins)
        out[k] = (clean(d, P), clean(d, ins), I['lead'] or 0, I['c'], I['p'], I['ev'])
    c_in = min(out[k][1] for k in out); ld = min(out[k][2] for k in out)
    return name, c_in, ld, c_in / 17 * ld, out
if __name__ == '__main__':
    import os
    ids = sorted((f[:-5] for f in os.listdir(S.P_DIR)), key=lambda s: int(s[1:]))
    rows = [run(c, lambda k, c=c: S.load_cid(c)[k][0]) for c in ids]
    def un(ids2):
        return lambda k: sorted(set().union(*[set(S.load_cid(c)[k][0]) for c in ids2]))
    rows += [run('NEW1=C5+C41', un(['C5', 'C41'])), run('NEW2=C1+C41', un(['C1', 'C41']))]
    rows.sort(key=lambda r: -r[3])
    print('| id | clean gaps all rows 1min / 3min | clean gaps inside 1min / 3min | inside correct/pred 1min / 3min | inside events 1min / 3min | inside lead 1min / 3min | clean_in/17 x lead |')
    print('|---|---|---|---|---|---|---|')
    for name, c_in, ld, sc, o in rows:
        a, b = o['1min'], o['3min']
        print('| %s | %d / %d | %d / %d | %d/%d / %d/%d | %d / %d | %s / %s | %.1f |' % (name, a[0], b[0], a[1], b[1], a[3], a[4], b[3], b[4], a[5], b[5], a[2], b[2], sc))
