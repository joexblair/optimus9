"""round 1: unions of candidates whose every call is correct on both tables (0 gaps with a wrong call), scored by h9."""
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09'); sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat')
import h9, r1_score as S, r1_table as T
def union(ids, k):
    P = set()
    for c in ids:
        P |= set(S.load_cid(c)[k][0])
    return sorted(P)
for ids in (['C5', 'C41'], ['C1', 'C41'], ['C5', 'C41', 'C32'], ['C5', 'C32'], ['C5', 'C2'], ['C5', 'C41', 'C2'], ['C1', 'C41', 'C32']):
    for k in ('1min', '3min'):
        d = h9.load(k); P = union(ids, k); w = d['ws60r']
        ins = [(a, b) for a, b in P if 23 <= w[a] <= 77]
        A, I = S.block(d, P), S.block(d, ins)
        hit, ng, wg = T.ev_hits(d, P)
        print('+'.join(ids), k, 'all %d/%d ev %d lead %s wrong gaps %d | inside %d/%d ev %d lead %s' % (A['c'], A['p'], A['ev'], A['lead'], wg, I['c'], I['p'], I['ev'], I['lead']))
