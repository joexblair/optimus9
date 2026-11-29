"""round 4, test K: a 0-wrong rule inside C47's line set (ws3r ws5r ws10r ws60r)?

C47's only wrong calls are 4 / 2 under23 calls in the gap before 2026-09-29 08:00:00 (its idea 57 half). C1's band part
cleared that gap with ws10r + ws15r + ws30r agreement, but ws15r and ws30r are not in C47's line set.

K47 = every call of:
  (a) the turn-rule fence part on ws3r ws5r ws10r (agent10 i52 = A10i52, the half C47 already holds);
  (b) the xback fence part on ws3r ws5r ws10r: an xback trough known while ws60r[T] < 23 calls over77, a peak known while
      ws60r[T] > 77 calls under23;
  (c) C1's band part read on C47's lines: a ws3r xback trough whose last known ws5r and ws10r xback extrema are troughs,
      AND ws60r's last 60-min seam jump > 0, calls over77; peaks with a jump < 0 call under23;
  (b) and (c) kept only when the called kind is armed at T (as in C1).
K47j = K47 without the jump in (c).

yes_if, set before the run: on BOTH tables 0 gaps with a wrong call and 17 / 17 events, and mean17 on the lower table
above C47's (530.1, 3min).
python3 -B test4b.py
"""
import contextlib
import io
import sys

sys.dont_write_bytecode = True
A1 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01'
sys.path.insert(0, A1 + '/r4')
with contextlib.redirect_stdout(io.StringIO()):
    import score4 as S
    import h2
    import h5
    import new as N

fj = S.fj
L3 = ('ws3r', 'ws5r', 'ws10r')
S.MINE['K47bc'] = lambda d: h5.arm_filter(d, N.fence_on(d, L3) + h2.conf(d, 'ws3r', ['ws10r', 'ws5r'], filt=fj))
S.MINE['K47bcj'] = lambda d: h5.arm_filter(d, N.fence_on(d, L3) + h2.conf(d, 'ws3r', ['ws10r', 'ws5r']))
S.ALIAS['K47'] = 'K47bc+A10i52'
S.ALIAS['K47j'] = 'K47bcj+A10i52'

if __name__ == '__main__':
    print('| id | table | C/P | events | median lead | gaps with a wrong | mean17 |')
    print('|---|---|---|---|---|---|---|')
    R = {}
    for c in ('C47', 'K47', 'K47j'):
        for k in ('1min', '3min'):
            x = R[(c, k)] = S.score(c, k)
            print('| %s | %s | %d/%d | %d / 17 | %s | %d | %s |' % (c, k, x['C'], x['P'], x['ev'], x['lead'], x['wgaps'], x['mean17']))
    for c in ('K47', 'K47j'):
        ok = all(R[(c, k)]['wgaps'] == 0 and R[(c, k)]['ev'] == 17 for k in ('1min', '3min'))
        ok &= min(R[(c, k)]['mean17'] for k in ('1min', '3min')) > 530.1
        print(c, 'yes_if', 'yes' if ok else 'no', 'wrong gaps', [R[(c, k)]['wgap_events'] for k in ('1min', '3min')])
