"""Re-score the ledger on data.py's current events (HIS 1129 '50-crossed', 17 per table) with the base at the same
ws60r level, using each idea's own gen/base (i01.py .. i25.py) and the yes_if in yes50.py (written before this run).
The first run's yes_if and result (every-cross events, 72 / 56) are kept in each entry as `first_run`."""
import importlib
import json
import sys

import numpy as np

import h10 as H
from yes50 import YES

KEYS = ('events', 'events_predicted', 'predictions', 'correct', 'pending', 'precision', 'median_lead_min', 'per_day',
        'by_kind', 'fresh_events', 'fresh_predicted', 'fresh_median_lead_min', 'episodes')


def clean(r):
    return {k: r[k] for k in KEYS}


def main(first_path):
    old = {json.loads(s)['n']: json.loads(s) for s in open(first_path)}
    for o in old.values():                       # an entry already re-scored carries its first run in first_run
        if 'first_run' in o:
            o['yes_if'], o['result'] = o['first_run']['yes_if'], o['first_run']['result']
    E, out = {}, []
    for n in sorted(old):
        m = importlib.import_module('i%02d' % n)
        R = H.evaluate(m.gen, m.base)
        txt, fn = YES[n]
        yes = fn(R, E)
        o = old[n]
        ent = {'n': n, 'idea': o['idea'], 'lines': o['lines'], 'extremum_rule': o['extremum_rule'],
               'condition': o['condition'], 'yes_if': txt,
               'events_rule': "data.py events() default '50-crossed' (HIS 1129), 17 per table",
               'base': {k: dict(clean(R['base'][k]), precision_at_level=R['base'][k]['precision_at_level'],
                                precision_at_level_pooled=R['base'][k]['precision_at_level_pooled'],
                                level_rates=R['base'][k]['level_rates'],
                                per_day_at_level=R['base'][k]['per_day_at_level']) for k in ('1min', '3min')}}
        for k in ('1min', '3min'):
            ent[k] = dict(clean(R[k]), days_held=R[k]['days_held'])
        ent['result'] = 'yes' if yes else 'no'
        ent['script'] = o['script']
        ent['first_run'] = {'events_rule': 'every cross (72 / 56)', 'yes_if': o['yes_if'], 'result': o['result']}
        ent['learned'] = ''
        E[n] = ent
        out.append(ent)
        for k in ('1min', '3min'):
            r, b = ent[k], ent['base'][k]
            print('%2d %s %d/%d=%s ev %d/17 lead %s ep %s held %d | base %s lvl %s | %s (first %s)'
                  % (n, k, r['correct'], r['predictions'], r['precision'], r['events_predicted'],
                     r['median_lead_min'], r['episodes'], r['days_held'], b['precision'], b['precision_at_level'],
                     ent['result'] if k == '3min' else '', o['result'] if k == '3min' else ''))
    with open(H.HERE + '/ledger.jsonl', 'w') as f:
        for e in out:
            f.write(json.dumps(e) + '\n')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else H.HERE + '/ledger.jsonl')
