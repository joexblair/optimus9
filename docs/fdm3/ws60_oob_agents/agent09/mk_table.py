"""build agent09/ledger_table.md from ledger.jsonl (one row per entry). Entries 1-25: every-cross events, raw base.
Entries 26+: 50-crossed events (17 per table), base at ws60r level."""
import json
H = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/'
rows = [json.loads(l) for l in open(H + 'ledger.jsonl')]
out = ['| n | events rule | result | lines | 1min correct/pred | 1min base | 1min events pred | 1min median lead (min) | 1min held | 3min correct/pred | 3min base | 3min events pred | 3min median lead (min) | 3min held |', '|' + '---|' * 14]
for e in rows:
    c = [str(e['n']), e.get('events_rule', 'every-cross'), e['result'], ' + '.join(e['lines'])]
    for k in ('1min', '3min'):
        r, b = e[k], e['base'][k]
        bp = b.get('precision_at_level', b.get('precision'))
        c += ['%d/%d = %s' % (r['correct'], r['predictions'], r['precision']), str(bp), '%d/%d' % (r['events_predicted'], r['events']), str(r['median_lead_min']), '%d/7' % r['days_held']]
    out.append('| ' + ' | '.join(c) + ' |')
open(H + 'ledger_table.md', 'w').write('\n'.join(out) + '\n')
print(len(rows), 'rows;', sum(e['result'] == 'yes' for e in rows), 'yes')
