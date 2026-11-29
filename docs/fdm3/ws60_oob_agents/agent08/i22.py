"""idea 22 (control, 50-crossed rules): does the source extremum add anything over the idea-21 ws60r gate read on every row?"""
import h8, i21
N = 22
IDEA = 'the idea-21 gate fires only on source-line extremum rows; read on EVERY row (no extremum) it is the comparison: the extremum is useful if it lifts precision or lead'
RULE = 'X50b on each of the five lines (idea 21) against no extremum'
COND = 'idea 21; base here = every in-window row where the idea-21 gate holds for exactly one side'
YES_IF = 'idea-21 precision >= every-row precision + 0.03 on both tables, OR idea-21 median lead >= every-row median lead + 30 min on both tables'
def every_row(tb):
    g = h8.get(tb); out = []
    for t in range(g['w0'], len(g['d']['ws60r'])):
        tr, pk = h8.gate12(tb, t, arm=True)
        if tr and not pk:
            out.append((t, 'over77'))
        elif pk and not tr:
            out.append((t, 'under23'))
    return out
judge = lambda r: all(r[tb][0]['precision'] >= r[tb][1]['precision'] + 0.03 for tb in r) or all((r[tb][0]['median_lead_min'] or 0) >= (r[tb][1]['median_lead_min'] or 0) + 30 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, i21.f, every_row, judge, 'agent08/i22.py')
    for tb in ('1min', '3min'):
        r = h8.score(tb, every_row(tb)); print(tb, 'every-row: ev %d/%d lead %s' % (r['events_predicted'], r['events'], r['median_lead_min']))
