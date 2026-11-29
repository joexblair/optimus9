"""agent08 chat round 5: the one call behind the slot-1 split (C80 vs C78, 3min event 2026-10-04 16:03:00), which
turn-rule line makes it, and ws60r around it.  python3 -B xs17.py"""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402
from xs7 import U  # noqa: E402
F = lambda *m: U(*m, folder='capt5')  # noqa: E731
k = '3min'
d, E, K = xs.get(k)
c78 = set(F('C1', 'C16', 'C41c', 'A10i52')[k]); c80 = set(F('C1', 'C16', 'C41c', 'TL:ws3r,ws5r,ws10r,ws15r,ws30r')[k])
lo, hi = '2026-10-04 07:45:00', '2026-10-04 08:30:00'
print('| ts_utc | ws60r | ws15r | ws30r | in C78 | in C80 | turn line(s) |')
print('|---|---|---|---|---|---|---|')
L = {ln: set(F('TL:' + ln)[k]) for ln in ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')}
for t in range(len(d['ts_utc'])):
    s = str(d['ts_utc'][t])
    if lo <= s <= hi:
        a = [q for q in ('over77', 'under23') if (t, q) in c78]; b = [q for q in ('over77', 'under23') if (t, q) in c80]
        lines = [ln for ln in L if (t, 'under23') in L[ln] or (t, 'over77') in L[ln]]
        print('| %s | %.2f | %.2f | %.2f | %s | %s | %s |' % (s, d['ws60r'][t], d['ws15r'][t], d['ws30r'][t],
              ','.join(a) or '-', ','.join(b) or '-', ','.join(lines) or '-'))
