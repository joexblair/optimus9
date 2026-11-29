"""agent03 sitting 4: rank the whole ledger (ideas 1-100) on the HIS 1129 rules (re-runs; no ledger write).
Per idea and table: precision, base at level, the event-order control (idea 26's rule at the idea's own rows, same
reading), events predicted, median lead, days held. Ideas 1-25 run on 50-crossed through ideas.py builds (as rerun.py).
score = min over the tables of (precision x events_predicted / 17) x min of the median leads; ranked only when
precision > base at level AND precision > the event-order control on both tables; best one per distinct line set.
python3 toprank4.py [--all]"""
import sys, json
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H, ideas as I1, ideas2 as I2, ideas3 as I3, ideas4 as I4

NOEXT = {19, 26, 100}     # no extremum (rows)
rows = []
for src, reg in ((1, I1.IDEAS), (2, I2.IDEAS), (3, I3.IDEAS), (4, I4.IDEAS)):
    for n in sorted(reg):
        if n in NOEXT:
            continue
        meta, build = reg[n]
        ok = meta.get('ok', 'next') if src >= 3 else 'next'
        out = H.run3(build, ok=ok)
        t = {}
        for k in ('1min', '3min'):
            r, b = out[k]; oc, on = r['order_control']
            t[k] = dict(c=r['correct'], p=r['predictions'], prec=r['precision'] or 0, base=b['base_at_level'],
                        order=(oc / on if on else None), oc=oc, on=on, ev=r['events_predicted'], lead=r['median_lead_min'],
                        held=r['days_held'], bc=b['correct'], bp=b['predictions'], pe=r)
        ok_rank = all(t[k]['p'] and t[k]['base'] is not None and t[k]['prec'] > t[k]['base'] and
                      (t[k]['order'] is None or t[k]['c'] / t[k]['p'] > t[k]['order'] + 1e-12) and t[k]['lead'] for k in t)
        score = (min(t[k]['prec'] * t[k]['ev'] / 17 for k in t) * min(t[k]['lead'] for k in t)) if ok_rank else None
        rows.append(dict(n=n, src=src, ok=ok, lines=tuple(meta['lines']), t=t, score=score))
rows.sort(key=lambda x: -(x['score'] or -1))
seen = set(); top = []
for x in rows:
    if x['score'] is None:
        continue
    if x['lines'] in seen:
        continue
    seen.add(x['lines']); top.append(x)
def fmt(x):
    s = '%2d %-4s %-38s' % (x['n'], x['ok'], ' '.join(x['lines']))
    for k in ('1min', '3min'):
        v = x['t'][k]
        s += ' | %d/%d=%.3f b%.2f o%s ev%d L%s h%d' % (v['c'], v['p'], v['prec'], v['base'] or -1,
             'NA' if v['order'] is None else '%.3f' % v['order'], v['ev'], v['lead'], v['held'])
    return s + ' | score %s' % (None if x['score'] is None else round(x['score'], 1))
print('TOP per line set:')
for x in top[:8]:
    print(fmt(x))
if '--all' in sys.argv:
    print('ALL ranked:')
    for x in rows:
        if x['score'] is not None:
            print(fmt(x))
json.dump([dict(n=x['n'], ok=x['ok'], lines=x['lines'], score=x['score'],
                t={k: {kk: vv for kk, vv in x['t'][k].items() if kk != 'pe'} for k in x['t']}) for x in rows],
          open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03/toprank4.json', 'w'))
