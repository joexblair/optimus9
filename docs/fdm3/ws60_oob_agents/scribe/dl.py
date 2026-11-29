import sys, os, pickle
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D
HERE = os.path.dirname(os.path.abspath(__file__))
def load(k):
    p = os.path.join(HERE, 'tab_%s.pkl' % k)
    if os.path.exists(p):
        return pickle.load(open(p, 'rb'))
    d = dict(D.load(k))
    pickle.dump(d, open(p, 'wb'))
    return d
