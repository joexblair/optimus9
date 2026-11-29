"""round 2 knob curve, part A (agent01's own modules, read only): C1's band part with its ws60r 60-min seam jump read at
a threshold x (trough: jump > x, peak: jump < -x; C1 uses x = 0). Builds C1(x) = armed(ws3r fence part + band(x)) and
C52(x) = armed(ws3r ws10r ws15r ws30r fence part + band(x)), C51(x) = the same with the fence part on all five on both tables -> r2_knob/a01_<x>.json"""
import json, os, runpy, sys
sys.dont_write_bytecode = True
A1 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01'
os.chdir(A1); sys.path.insert(0, A1); sys.path.insert(1, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import h, h2, h5
g = runpy.run_path(A1 + '/r1/new.py', run_name='not_main')
OUT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat/r2_knob'
for x in [float(a) for a in sys.argv[1:]]:
    def fj(d, e, T, x=x):
        s = h5.last_step(d, 'ws60r', 60)[T]
        return (e['kind'] == 'trough' and s > x) or (e['kind'] == 'peak' and s < -x)
    r = {}
    for k in ('1min', '3min'):
        d = h2.load(k)
        band = h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj)
        r[k] = {'C1': sorted(set(h5.arm_filter(d, h5.fence(d) + band))),
                'C51': sorted(set(h5.arm_filter(d, g['fence_on'](d, g['L5']) + band))),
                'C52': sorted(set(h5.arm_filter(d, g['fence_on'](d, ('ws3r', 'ws10r', 'ws15r', 'ws30r')) + band)))}
    json.dump(r, open(OUT + '/a01_%g.json' % x, 'w'))
