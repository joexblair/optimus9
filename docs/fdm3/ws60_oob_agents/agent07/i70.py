"""idea 70 (the first alarm): idea 59 with only the FIRST prediction of each kind inside each ws30r stretch (the rows
between two ws30r crosses of 50) kept: is the earliest prediction itself reliable? Base = every ws3r / ws10r / ws15r
extremum (as idea 59)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond21 as C, cond3 as C3


def pr(w):
    d, _ = H.get(w); out = []
    for L in C3.L3:
        ex = H.ex_of(w, L, 'rise', 10)
        out += H.to_preds(ex, keep=lambda j, e: C2.TR47(w, d, j, e, ex) if e['kind'] == 'trough' else C2.PK47(w, d, j, e, ex))
    up, dn = C.lc(w)
    seen, keep = set(), []
    for t, k in sorted(set(out)):
        if not d['in_window'][t]:
            continue
        key = (max(up[t], dn[t]), k)
        if key not in seen:
            seen.add(key); keep.append((t, k))
    return keep


def bs(w):
    d, _ = H.get(w); out = []
    for L in C3.L3:
        out += H.to_preds(H.ex_of(w, L, 'rise', 10))
    return out


R = H.run(70, 'The first alarm: only the first idea 59 prediction of each kind in each ws30r stretch between two 50 crosses is kept, and it alone is 90%+ reliable at the same lead.', C3.L3 + ['ws30r'],
          'for each of ws3r, ws10r, ws15r: ' + H.rule_text('the line', 'trough', 'rise', 10) + ' | ' + H.rule_text('the line', 'peak', 'rise', 10),
          'the idea 59 prediction stream [any of ws3r / ws10r / ws15r' + C2.TXT47 + '], then only the first prediction of each kind (over77 / under23) after each ws30r cross of 50 is kept, until the next ws30r cross of 50; each lasts until the next ws60r-to-oob',
          'yes if precision >= 90% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 5 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 340 min on both',
          __file__, pr, bs, lambda R: C2.lead_yes(R, 10, 5, 14, {'1min': 340, '3min': 340}) and all(R[w]['precision'] >= 90 for w in H.TABLES))
C3.show()
