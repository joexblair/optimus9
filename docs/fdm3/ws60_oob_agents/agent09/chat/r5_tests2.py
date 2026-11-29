"""round 5: the OWN vs FAST reading (r5_tests.py C) at every dp, slots 1, 2 and 5. Prints a markdown table."""
import io, sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat')
_o = sys.stdout; sys.stdout = io.StringIO()
import r5_score as S
sys.stdout = _o
for _dp in ('', 'dp5', 'dp7.5', 'dp12.5', 'dp15', 'dp20'):
    S.LINES['C65|T2f' + _dp] = 'ws3r ws10r ws15r ws30r ws60r'
SL = [('all six', 'C1|C16|C41c|T5%s', 'C1|C16|C41c|T52%s'), ('ws3r ws10r ws15r ws30r ws60r', 'C65|T4%s', 'C65|T2f%s'),
      ('ws3r ws15r ws30r ws60r', 'C12|T3q%s', 'C12|T3%s')]
print('| slot | dp | OWN wrong gaps 1m+3m | FAST wrong gaps 1m+3m | OWN longer / shorter 1m ; 3m | lead17 lower table OWN / FAST |')
print('|---|---|---|---|---|---|')
for sl, o, f in SL:
    for dp in ('5', '7.5', '10', '12.5', '15', '20'):
        x = '' if dp == '10' else 'dp' + dp
        R = {k: (S.one(o % x, k), S.one(f % x, k)) for k in ('1min', '3min')}
        c = ['%d / %d' % (sum(a > b + 1e-9 for a, b in zip(R[k][0]['L'], R[k][1]['L'])), sum(a < b - 1e-9 for a, b in zip(R[k][0]['L'], R[k][1]['L']))) for k in ('1min', '3min')]
        print('| %s | %s | %d+%d | %d+%d | %s ; %s | %.1f / %.1f |' % (sl, dp, R['1min'][0]['wrong_gaps'], R['3min'][0]['wrong_gaps'], R['1min'][1]['wrong_gaps'],
              R['3min'][1]['wrong_gaps'], c[0], c[1], min(R['1min'][0]['lead17'], R['3min'][0]['lead17']), min(R['1min'][1]['lead17'], R['3min'][1]['lead17'])))
