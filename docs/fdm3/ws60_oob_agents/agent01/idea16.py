"""idea 16: a ws30r trough above the previous ws30r trough predicts over77; a ws30r peak below the previous ws30r peak predicts under23 (lb2h)."""
import h
def pred(d):
    E = h.extrema(d, 'ws30r', 'lb2h'); out = []; prev = {}
    for e in E:
        p = prev.get(e['kind'])
        if p is not None and ((e['kind'] == 'trough' and e['val'] > p['val']) or (e['kind'] == 'peak' and e['val'] < p['val'])):
            out.append((e['known'], h.pk(e)))
        prev[e['kind']] = e
    return out
base = lambda d: h.allext(d, 'ws30r', 'lb2h')
h.run(16, 'A ws30r trough above the previous ws30r trough predicts over77; a ws30r peak below the previous ws30r peak predicts under23.', ['ws30r'],
      'lb2h on ws30r (idea 12); previous trough = the ws30r trough before it in the list',
      'ws30r trough val > previous ws30r trough val -> over77; ws30r peak val < previous peak val -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea16.py', pred, base, h.std_yes, show_days=True)
