"""Chat round 1: the vote table, built from r1_score on both tables.
  wrong gaps  gaps (one per event) holding a wrong call, 1min + 3min
  m17         mean stable lead over all 17 events (0 for an event with no stable lead), minutes
  m16         the same over events 1-16 (event 0's gap starts at the window open 2026-09-28 00:00:00, so its lead is capped by the window, not the lines)
  ev2         stable lead on 2026-09-29 08:00:00, the only same-kind pair (over77 after over77)
Run: python3 r1_top.py cid ..."""
import json
import sys
import r1_score as S
P = S.load_all()
P.update(json.load(open(S.R1 + '/preds_controls.json')))
print('| id | lines | table | C/P | events | wrong gaps | median lead (earliest) | m17 | m16 | event 0 | ev2 |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
for c in sys.argv[1:]:
    for k in ('1min', '3min'):
        s = S.score(k, P[c][k])
        st = s['_stab']
        m16 = sum(v for j, v in st.items() if j >= 1) / 16.0
        print('| %s | | %s | %d/%d | %d/17 | %d | %s | %.1f | %.1f | %s | %s |' % (c, k, s['C'], s['P'], s['ev'], s['gaps'] - s['clean'], s['lead1'], s['m17'], m16,
              st.get(0, '-'), st.get(2, '-')))
