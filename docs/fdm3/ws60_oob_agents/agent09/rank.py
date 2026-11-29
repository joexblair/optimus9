"""rank every ledger idea on the 50-crossed events (entries 26+ from ledger.jsonl, entries 1-25 from their re-run in
rerun_s1.jsonl). Score = min over tables of precision x min of median lead (min) x min of events_predicted / 17."""
import json
H = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/'
R = {}
for l in open(H + 'rerun_s1.jsonl'):
    e = json.loads(l); R[e['n']] = {'src': 'rerun', '1min': e['1min'], '3min': e['3min'], 'b1': e['base_1min'], 'b3': e['base_3min']}
for l in open(H + 'ledger.jsonl'):
    e = json.loads(l)
    if e['n'] >= 26:
        R[e['n']] = {'src': 'ledger', '1min': e['1min'], '3min': e['3min'], 'b1': e['base']['1min'], 'b3': e['base']['3min']}
S = []
for n, v in R.items():
    a, b = v['1min'], v['3min']
    if not a['predictions'] or not b['predictions'] or a['median_lead_min'] is None or b['median_lead_min'] is None: continue
    p = min(a['precision'], b['precision']); ld = min(a['median_lead_min'], b['median_lead_min']); ev = min(a['events_predicted'], b['events_predicted'])
    S.append((p * ld * ev / 17, n, p, ld, ev, v))
S.sort(reverse=True)
for s, n, p, ld, ev, v in S[:10]:
    a, b = v['1min'], v['3min']
    print('%2d score %.1f | 1min %d/%d=%.3f base %.3f ev %d/17 lead %.1f held %d | 3min %d/%d=%.3f base %.3f ev %d/17 lead %.1f held %d | %s' % (n, s, a['correct'], a['predictions'], a['precision'], v['b1']['precision_at_level'], a['events_predicted'], a['median_lead_min'], a['days_held'], b['correct'], b['predictions'], b['precision'], v['b3']['precision_at_level'], b['events_predicted'], b['median_lead_min'], b['days_held'], v['src']))
