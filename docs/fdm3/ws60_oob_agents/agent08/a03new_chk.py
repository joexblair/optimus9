"""agent08 chat round 1: rebuild agent03's round-1 NEW1 (C11 + its 5-10 min post-seam ws60r filter inside 23..77) from
MY capture of C11 (capt/C11.json) and agent03's own intent() / filt(). Writes capt/A03NEW1.json. python3 -B a03new_chk.py"""
import contextlib, io, json
import cap
cap.into('agent03')
with contextlib.redirect_stdout(io.StringIO()):
    import h3 as H
    import chat1_seam as Q
c11 = json.load(cap._open(cap.ME + 'capt/C11.json'))
out = {}
for k in cap.T:
    d = H.get(k)
    P = Q.filt(d, [(int(t), s) for t, s in c11[k]['preds']], Q.intent(d))
    r = H.score(d, P)
    out[k] = {'preds': cap.pack(P), 'author': cap.num(r)}
    print(k, out[k]['author'])
with cap._open(cap.ME + 'capt/A03NEW1.json', 'w') as fh:
    json.dump(out, fh, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
