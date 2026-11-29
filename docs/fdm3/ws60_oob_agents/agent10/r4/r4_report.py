"""round 4 (agent10): the per-day and per-event tables for the round-4 message, from agent10/xc/score.json (written by
xc_score.py) plus each new candidate's own base.

python3 -B r4/r4_report.py  -> prints markdown, writes agent10/r4/report_r4.md

Own base for NEW1 / NEW2 (the brief's "the same kind of extremum without the idea's condition"): every ws3r
cross-rule extremum plus every ws3r turn-rule extremum (dp 10), per kind at ws60r's level, weighted by the idea's
calls (h10.at_level). For C78 / C79: every cross-rule extremum of the trigger lines plus every turn-rule extremum of
the turn part's lines.
"""
import json
import sys

import numpy as np

sys.dont_write_bytecode = True
MY = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10'
sys.path.insert(0, MY)
import xc_dump  # noqa: E402,F401  (write guard)
import h10 as H  # noqa: E402

S = json.load(open(MY + '/xc/score.json'))
SHOW = [('C78', 'C78'), ('C79', 'C79'), ('C54', 'C54'), ('U61c', 'C65'), ('C47', 'C47'), ('C56T', 'NEW1'),
        ('C48c4', 'C56'), ('C12T3', 'NEW2'), ('C12', 'C12')]
OWNB = {'C56T': {'cross': ('ws3r',), 'turn': ('ws3r',)}, 'C12T3': {'cross': ('ws3r',), 'turn': ('ws3r',)},
        'C78': {'cross': H.LINES5, 'turn': ('ws3r', 'ws5r', 'ws10r')},
        'C79': {'cross': ('ws3r', 'ws10r', 'ws15r', 'ws30r'), 'turn': ('ws3r', 'ws10r', 'ws15r', 'ws30r')}}


def own_base(cid, w):
    d = H.load(w)
    bi, bk = [], []
    for rule, lines in (('cross', OWNB[cid]['cross']), ('turn', OWNB[cid]['turn'])):
        for ln in lines:
            e = H.extrema(d, ln, rule)
            bi += e['known'].tolist(); bk += e['kind'].tolist()
    u = sorted(set(zip(bi, bk)))
    b = H.score(d, [x[0] for x in u], [x[1] for x in u])
    z = json.load(open(MY + '/xc/%s.json' % cid))[w]
    idea = H.score(d, z['rows'], [H.OVER if q == 'over77' else H.UNDER for q in z['kinds']])
    H.at_level(d, b, idea)
    lr = b['level_rates']
    return b['precision_at_level'], lr


def main():
    o = []
    o.append('| id | 1min C/P | 3min C/P | events 1m / 3m | median lead 1m / 3m | lead17 1m / 3m | wrong gaps 1m ; 3m | common base 1m / 3m | days held 1m / 3m |')
    o.append('|---|---|---|---|---|---|---|---|---|')
    for cid, lab in SHOW:
        a, b = S[cid]['1min'], S[cid]['3min']
        o.append('| %s | %d/%d | %d/%d | %d / %d | %g / %g | %.1f / %.1f | %d ; %d | %.3f / %.3f | %d / %d |' % (
            lab, a['C'], a['P'], b['C'], b['P'], a['evp'], b['evp'], a['med_lead'], b['med_lead'], a['lead17_mean'],
            b['lead17_mean'], len(a['wrong_events']), len(b['wrong_events']), a['base_common'], b['base_common'],
            a['held'], b['held']))
    o.append('\nOwn base at level (same kind, ws60r level):\n')
    o.append('| id | 1min | 3min |')
    o.append('|---|---|---|')
    for cid in OWNB:
        r = [own_base(cid, w) for w in ('1min', '3min')]
        lab = dict(SHOW)[cid]
        o.append('| %s | %.4f %s | %.4f %s |' % (lab, r[0][0], r[0][1], r[1][0], r[1][1]))
    o.append('\nPer day, C/P:\n')
    days = sorted(S['C78']['1min']['per_day'])
    o.append('| id | table | ' + ' | '.join(days) + ' |')
    o.append('|---|---|' + '---|' * len(days))
    for cid, lab in SHOW:
        for w in ('1min', '3min'):
            pd = S[cid][w]['per_day']
            o.append('| %s | %s | ' % (lab, w) + ' | '.join('%d/%d' % tuple(pd[x]) for x in days) + ' |')
    o.append('\nEarliest-correct lead per event (min), 1min / 3min:\n')
    d = H.load('1min')
    ev = d['ev_i']
    o.append('| # | event (1min row) | kind | ' + ' | '.join(lab for _, lab in SHOW) + ' |')
    o.append('|---|---|---|' + '---|' * len(SHOW))
    for e in range(17):
        cells = ['%g / %g' % (S[c]['1min']['early'][e], S[c]['3min']['early'][e]) for c, _ in SHOW]
        o.append('| %d | %s | %s | ' % (e, d['ts_utc'][ev[e]], 'over77' if d['ev_k'][e] == H.OVER else 'under23')
                 + ' | '.join(cells) + ' |')
    txt = '\n'.join(o)
    print(txt)
    open(MY + '/r4/report_r4.md', 'w').write(txt + '\n')


if __name__ == '__main__':
    main()
