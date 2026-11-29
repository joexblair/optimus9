"""sitting 3: re-run ledger ideas on the HIS 1129 rules (50-crossed events, base at ws60r level). Diagnostic, not ledger
entries. `python3 rerun_s3.py 15 45 39 ...` prints and writes rerun_s3.jsonl (one line per idea)."""
import json, sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05')
import h5n, ideas2  # noqa
IDEAS = ideas2.IDEAS
for a in sys.argv[1:]:
    n = int(a); I = IDEAS[n]
    out = h5n.run('#%d' % n, I['preds'], I['base'])
    e = {'n': n, 'events_rule': '50-crossed', 'base': {w: h5n.slim_base(out[w]['base']) for w in out}}
    for w in out:
        e[w] = h5n.slim(out[w]['res'])
    e['std_yes'] = h5n.yes_std(out)
    with open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05/rerun_s3.jsonl', 'a') as f:
        f.write(json.dumps(e) + '\n')
