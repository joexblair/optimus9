"""sitting 2: re-run of the sitting-1 ideas on the HIS 1129 rules (50-crossed events, base at ws60r level).
Written to reruns.jsonl (n = the old ledger n), never to ledger.jsonl: the ledger keeps the every-cross results."""
import h, h2, json
w60 = lambda d: d['ws60r']
def i6(d):
    A, B = h.extrema(d, 'ws15r'), h.extrema(d, 'ws30r'); out = []
    for e in A:
        if not h.beyond60(d, e): continue
        f = h.last_ext(B, e['known'])
        if f and f['kind'] == e['kind'] and h.beyond60(d, f): out.append((e['known'], h.pk(e)))
    return out
def i24(d):
    A = h.extrema(d, 'ws10r', 'turn', 10.0); O = [h.extrema(d, L) for L in ('ws30r', 'ws15r')]; out = []
    for e in A:
        T = e['known']
        if all((f := h.last_ext(B, T)) and f['kind'] == e['kind'] for B in O): out.append((T, h.pk(e)))
    return h2.far_half(d, out)
R = {
 6: (i6, lambda d: h.allext(d, 'ws15r')),
 12: (lambda d: h.confluence(d, 'ws15r', ['ws30r'], rule='lb2h'), lambda d: h.allext(d, 'ws15r', 'lb2h')),
 18: (lambda d: h2.agree(d, 'ws10r', ['ws30r']), lambda d: h.allext(d, 'ws10r')),
 20: (lambda d: h2.agree(d, 'ws10r', ['ws30r', 'ws15r']), lambda d: h.allext(d, 'ws10r')),
 21: (lambda d: h2.far_half(d, h2.agree(d, 'ws10r', ['ws30r', 'ws15r'])), lambda d: h.allext(d, 'ws10r')),
 22: (lambda d: h2.far_half(d, h2.agree(d, 'ws10r', ['ws30r'])), lambda d: h.allext(d, 'ws10r')),
 23: (lambda d: h2.far_half(d, h2.agree(d, 'ws5r', ['ws30r', 'ws15r'])), lambda d: h.allext(d, 'ws5r')),
 24: (i24, lambda d: h.allext(d, 'ws10r', 'turn', 10.0)),
 25: (lambda d: h2.far_half(d, h2.agree(d, 'ws3r', ['ws30r', 'ws15r'])), lambda d: h.allext(d, 'ws3r')),
}
old = {json.loads(r)['n']: json.loads(r) for r in open(h.DIR + '/ledger.jsonl')}
for n, (p, b) in R.items():
    print('== rerun', n)
    o = old[n]
    res = h2.run(n, o['idea'], o['lines'], o['extremum_rule'], o['condition'], o['yes_if'], o['script'].split('/')[-1], p, b,
                 path='reruns.jsonl')
