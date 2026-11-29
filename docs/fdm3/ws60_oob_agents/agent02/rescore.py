"""re-run sitting-1 ideas (ledger 1-25) on the HIS 1129 rules: D.events 50-crossed (17 events), base at ws60r level.
The ideas' 'last ws60r-to-oob' reads (swing scope, 2nd fire, troughs after the last event) now read the 50-crossed
events (h2.last_event50). Writes rescore_s1.jsonl (NOT the ledger: the ledger entries stay as they were run).
run: python3 rescore.py 3 5 9 ..."""
import json
import sys

import h2
import ideas

ideas.last_event_kind = lambda d: h2.last_event50(d)[0]
ideas.last_event_row = lambda d: h2.last_event50(d)[1]


def short(tag, r, b):
    return ('%s P %4d C %4d prec %5s | base %5s lvlK %5s lvlM %5s | ev %2d/17 lead %6s | first %d/%d | stable %6s | held %d' % (
        tag, r['predictions'], r['correct'], r['precision'], b['precision'],
        None if b['level_precision'] is None else round(b['level_precision'], 3), None if b['lvm'][0] is None else round(b['lvm'][0], 3), r['events_predicted'],
        r['median_lead_min'], r['first_correct'], r['first_total'], r['stable_median_lead_min'], h2.held(r, b, r['_d'])))


if __name__ == '__main__':
    out = []
    for n in map(int, sys.argv[1:]):
        spec = ideas.IDEAS[n]()
        e, res, bases = h2.run_idea(n, spec['idea'], spec['lines'], spec['extremum_rule'], spec['condition'],
                                    spec['yes_if'], spec['make'], spec['yes_fn'], 'ideas.py::i%02d' % n, show=False)
        print('%2d' % n, short('1m', res['1min'], bases['1min']))
        print('  ', short('3m', res['3min'], bases['3min']))
        e['rescore_of'] = n
        out.append(e)
    with open(h2.DIR + 'rescore_s1.jsonl', 'a') as f:
        for e in out:
            f.write(json.dumps(e) + '\n')
