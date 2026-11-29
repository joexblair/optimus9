"""round 2 (agent05): the knob test. Every 0-wrong candidate rests on knobs its author picked on this week. Move ONE knob
at a time, rebuild the candidate from its author's code (r2_build.py), and score it with r1_score.score on both tables.

  C41c knobs (inside C54 = C1 + C16 + C41c, and inside NEW1 = C52 + C41c):
    dep  = the ws30r 2 h start trough <= dep / start peak >= 100 - dep (one depth for both kinds, as C41)   C41: 35
    maxage = ws30r side age <= maxage min                                                                 C41: 240
    lo   = ws30r side age > lo min                                                                        C41: 30
    maxa = a ws3r peak row needs ws10r side age <= maxa min                                               C41: 120
    m30 / m15 = the ws30r / ws15r seam-step block at mult x the running median |step| (inf = no block)    C41: 1.0
    sym15 = 1: over77 rows also need the last ws15r stretch extremum to be a trough (C41: under23 only)   C41: 0
  agent01's seam jump (inside C54 via C1, inside C51 and C52): trough needs the jump > th, peak < -th      agent01: 0
  agent03's post-seam window (C53): ws60r at the last row read <= b min after hh:00 minus the last row
    read <= a min after it                                                                              agent03: 5, 10

Printed per variant: wrong gaps (event index whose gap holds a wrong call; 0 = window open -> 2026-09-28 03:00:00,
2 = the gap before 2026-09-29 08:00:00), events, run17, and the run lead on event 2 and event 0.
python3 r2_knobs.py
"""
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05'
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
sys.path.insert(0, HERE)
import h5n  # noqa: E402
import r1_score as RS  # noqa: E402

PD = '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/r2preds'


def calls(name, w, d):
    s = open(os.path.join(PD, name + '.out')).read()
    z = json.loads(s.split('@@JSON@@', 1)[1])[w]
    assert z['ts0'] == int(d['ts_ms'][0]) and z['n'] == len(d['ts_ms']), (name, w)
    return set((int(a), b) for a, b in z['P'])


def rows():
    R = []
    K = ['K41'] + ['K41:dep=%d,dpk=%d' % (v, v) for v in (25, 30, 40, 45)] + \
        ['K41:maxage=%d' % v for v in (180, 210, 270, 300, 360)] + ['K41:lo=%d' % v for v in (0, 15, 20, 45, 60)] + \
        ['K41:maxa=%s' % v for v in ('60', '90', '150', '180', 'inf')] + \
        ['K41:m30=%s' % v for v in ('0.5', '0.75', '1.25', '1.5', 'inf')] + \
        ['K41:m15=%s' % v for v in ('0.5', '0.75', '1.25', '1.5', 'inf')] + ['K41:sym15=1']
    for k in K:
        lab = 'C41 default' if k == 'K41' else k[4:]
        R.append(('C41c ' + lab, 'C41c alone', (k,)))
        R.append(('C41c ' + lab, 'C54 = C1 + C16 + C41c', ('C1', 'C16', k)))
        R.append(('C41c ' + lab, 'NEW1 = C52 + C41c', ('A01NEW2', k)))
    for th in ('-2', '-1', '0', '1', '2', '4'):
        lab = 'jump th %s' % th
        R.append((lab, 'C54 = C1 + C16 + C41c', ('J01:C1:' + th, 'C16', 'C41c')))
        R.append((lab, 'C51', ('J01:NEW1:' + th,)))
        R.append((lab, 'C52', ('J01:NEW2:' + th,)))
        R.append((lab, 'NEW1 = C52 + C41c', ('J01:NEW2:' + th, 'C41c')))
    for w in ('5,10', '4,10', '6,10', '3,10', '5,9', '5,11', '5,12', '5,15', '4,9', '6,11', '3,8'):
        R.append(('window %s' % w, 'C53', ('C53',) if w == '5,10' else ('C53w:' + w,)))
    return R


def main():
    D = {w: h5n.load(w) for w in ('1min', '3min')}
    out = []
    print('| knob | candidate | C/P 1min ; 3min | ev 1m / 3m | wrong gaps 1m ; 3m | run17 1m / 3m | run lead #2 1m / 3m | run lead #0 1m / 3m |')
    print('|' + '---|' * 8)
    for lab, cand, mem in rows():
        if not all(os.path.exists(os.path.join(PD, m + '.out')) for m in mem):
            print('| %s | %s | missing build |' % (lab, cand))
            continue
        S = {}
        for w, d in D.items():
            P = set()
            for m in mem:
                P |= calls(m, w, d)
            S[w] = RS.score(d, sorted(P))
        a, b = S['1min'], S['3min']
        g = lambda s, j: s['run_ev'].get(j, 0.0)
        print('| %s | %s | %d/%d ; %d/%d | %d / %d | %s ; %s | %.1f / %.1f | %.0f / %.0f | %.0f / %.0f |' % (
            lab, cand, a['C'], a['P'], b['C'], b['P'], a['ev'], b['ev'], ' '.join(map(str, a['wrong_gaps'])) or '-',
            ' '.join(map(str, b['wrong_gaps'])) or '-', a['run17'], b['run17'], g(a, 2), g(b, 2), g(a, 0), g(b, 0)))
        out.append({'knob': lab, 'cand': cand, 'members': mem,
                    'S': {w: {k: v for k, v in s.items() if k != 'per_day'} for w, s in S.items()}})
    json.dump(out, open(os.path.join(HERE, 'r2_knobs.json'), 'w'), indent=0, default=str)


if __name__ == '__main__':
    main()
