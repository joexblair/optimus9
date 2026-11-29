"""append a pending idea result to the ledger with its learned line: python3 fin.py NN "learned" """
import sys, json
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09')
import h9
n = int(sys.argv[1]); learned = sys.argv[2]
p = json.load(open(h9.FOLDER + 'pending_%02d.json' % n))
e = p['entry']; e['learned'] = learned
h9.append(e, p['out'], p['yes'])
