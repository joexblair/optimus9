"""set the learned field of ledger entry argv[1] to argv[2]."""
import sys, json
p = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06/ledger.jsonl'
n = int(sys.argv[1]); L = [json.loads(l) for l in open(p)]
hit = 0
for r in L:
    if r['n'] == n:
        r['learned'] = sys.argv[2]; hit += 1
assert hit == 1
with open(p, 'w') as fh:
    for r in L:
        fh.write(json.dumps(r) + '\n')
print('learned set on', n)
