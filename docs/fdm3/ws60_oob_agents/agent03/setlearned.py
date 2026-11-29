"""python3 setlearned.py N "text" -> sets the learned field of ledger entry N (only that field)."""
import sys, json
P = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03/ledger.jsonl'
n, txt = int(sys.argv[1]), sys.argv[2]
L = [json.loads(l) for l in open(P)]
assert L[n - 1]['n'] == n
L[n - 1]['learned'] = txt
with open(P, 'w') as f:
    for e in L:
        f.write(json.dumps(e) + '\n')
print('set', n)
