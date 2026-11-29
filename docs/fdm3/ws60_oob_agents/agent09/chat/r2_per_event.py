"""round 2: earliest correct lead per event (min, 1min / 3min; w = wrong calls in that gap) from r2_scores.json."""
import json, sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09')
import io; _o = sys.stdout; sys.stdout = io.StringIO(); import h9; sys.stdout = _o
R = json.load(open('r2_scores.json'))
ids = sys.argv[1:]
d = h9.load('1min')
print('| event (1min row) | kind | ' + ' | '.join(i.replace('|', ' OR ') for i in ids) + ' |')
print('|---|---|' + '---|' * len(ids))
for j, e in enumerate(d['ev']):
    cells = []
    for i in ids:
        a, b = R[i]['1min'], R[i]['3min']
        wa = a['wr'].get(str(j)); wb = b['wr'].get(str(j))
        cells.append('%g%s / %g%s' % (a['L'][j], '(%dw)' % wa if wa else '', b['L'][j], '(%dw)' % wb if wb else ''))
    print('| %s | %s | %s |' % (e['ts_utc'], e['kind'], ' | '.join(cells)))
print('| lead17 | | ' + ' | '.join('%.1f / %.1f' % (R[i]['1min']['lead17'], R[i]['3min']['lead17']) for i in ids) + ' |')
