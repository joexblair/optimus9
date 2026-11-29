"""round 2 knob curve, part B (my own modules): C41c with both seam-step blocks at f x the causal running median
(keep a call when jump x sign(kind) >= -f x M[k], on ws30r and on ws15r; C41c uses f = 1; f = 'none' drops both blocks)
-> r2_knob/a09_<f>.json"""
import io, json, sys
sys.dont_write_bytecode = True
R = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, R); sys.path.insert(0, R + '/agent09'); sys.path.insert(0, R + '/agent04/chat1')
import numpy as np
_o = sys.stdout; sys.stdout = io.StringIO()
import h9, s4, idea80, idea89, c41_causal as Q
sys.stdout = _o
core = idea89.mk(idea80.mk(35))
OUT = R + '/agent09/chat/r2_knob'
for a in sys.argv[1:]:
    r = {}
    for k in ('1min', '3min'):
        d = h9.load(k); P = core(d)
        if a != 'none':
            f = float(a)
            for line in ('ws30r', 'ws15r'):
                J = s4.jump_at(d, line); M = Q.run_med(d, line)
                P = s4.filt(P, lambda t, kd, J=J, M=M: J[t] * s4.kind_sign(kd) >= -f * M[t])
        r[k] = sorted(set((int(t), q) for t, q in P))
    json.dump(r, open(OUT + '/a09_%s.json' % a, 'w'))
