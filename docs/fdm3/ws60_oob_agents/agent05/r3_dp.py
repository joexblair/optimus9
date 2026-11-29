"""round 3 (agent05): knob test of the turn rule's dp (agent10's 10 points) inside U1 (C54 + i52), U4 (C65 + turn rule on ws3r ws10r ws15r ws30r) and U3
(C65 + turn rule on ws3r ws10r). Bar set before the run: the union holds when it keeps 0 wrong and 17 / 17 on both
tables at the nearest dp step each side (7.5 and 12.5). Every step is printed.
python3 -B r3_dp.py
"""
import sys

sys.dont_write_bytecode = True
HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05'
sys.path.insert(0, HERE)
sys.argv = sys.argv[:1] + ['/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/r3preds']
import io  # noqa: E402
import r2_score as R  # noqa: E402

C54 = ('C1', 'C16', 'C41c'); C65 = ('A01NEW2', 'C41c')
rows = []
for dp in ('5', '7.5', '10', '12.5', '15', '20'):
    rows.append(('U1', dp, C54 + ('A10i52dp:' + dp,), R.L5))
    rows.append(('U3', dp, C65 + ('A10i52dp:%s:ws3r,ws10r' % dp,), R.L4))
    rows.append(('U4', dp, C65 + ('A10i52dp:%s:ws3r,ws10r,ws15r,ws30r' % dp,), R.L4))
R.CANDS.clear()
for u, dp, m, L in rows:
    R.CANDS['%s dp %s' % (u, dp)] = (m, L, None)
o = sys.stdout; sys.stdout = io.StringIO()
res = R.main(list(R.CANDS))
sys.stdout = o
print('| union | dp | 1min C/P | 3min C/P | events 1m / 3m | wrong gaps 1m ; 3m | lead17 1m / 3m |')
print('|---|---|---|---|---|---|---|')
for u, dp, m, L in rows:
    k = '%s dp %s' % (u, dp); a, b = res['1min'][k], res['3min'][k]
    print('| %s | %s | %d/%d | %d/%d | %d / %d | %s ; %s | %.1f / %.1f |' % (
        u, dp, a['C'], a['P'], b['C'], b['P'], a['ev'], b['ev'], ' '.join(map(str, a['wrong_gaps'])) or '-',
        ' '.join(map(str, b['wrong_gaps'])) or '-', a['lead17'], b['lead17']))
