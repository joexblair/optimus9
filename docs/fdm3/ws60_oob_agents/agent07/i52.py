"""idea 52 (the seam jump, HIS 1129): idea 47 predictions kept only when ws30r's post-jump direction agrees: the last
ws30r 30-min seam whose 10-minute post-jump window is complete by T showed ws30r rising (trough -> over77) / falling
(peak -> under23). Base = every extremum of the four-line union (as idea 47)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
tr = lambda w, d, j, e, ex: C2.TR47(w, d, j, e, ex) and C3.post_jump(w, 'ws30r', 10)[1][e['known']] == 1
pk = lambda w, d, j, e, ex: C2.PK47(w, d, j, e, ex) and C3.post_jump(w, 'ws30r', 10)[1][e['known']] == -1
R = H.union(52, 'The seam jump: idea 47 predictions kept only when ws30r post-jump direction (the 10 min after its last 30-min seam) points the predicted way.', C2.LS4,
        tr, pk, C2.TXT4 + C2.TXT47 + '; AND ws30r post-jump direction: for the last ws30r 30-min seam (midnight grid) whose window is complete by T, ws30r at the last read <= 10 min after the seam minus ws30r at the first read after the seam is > 0 for a trough -> over77, < 0 for a peak -> under23',
        'yes if precision >= 93.9% on 1min and >= 92.7% on 3min (idea 47 + 2 points), days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 300 min on both',
        __file__, lines=C2.LS4 + ['ws30r'],
        yes=lambda R: C2.lead_yes(R, 10, 6, 14, {'1min': 300, '3min': 300}) and R['1min']['precision'] >= 93.9 and R['3min']['precision'] >= 92.7)
C3.show()
