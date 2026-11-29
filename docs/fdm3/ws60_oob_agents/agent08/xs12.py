"""agent08 chat round 4: my fresh builds against agent10's round-4 stored files (agent10/xc/*.json, read only).
python3 -B xs12.py"""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402
from xs5 import a10_file  # noqa: E402
from xs7 import U, T  # noqa: E402
A10 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10/xc/'
PAIRS = [('C56T', ('C48c4', 'TL:ws3r')), ('C12T3', ('C12', 'TL:ws3r')), ('T3', ('TL:ws3r',)),
         ('T3_15_30', ('TL:ws3r,ws15r,ws30r',)), ('T5', ('TL:ws3r,ws5r,ws10r,ws15r,ws30r',)), ('T52', ('A10i52',)),
         ('U2', ('C1', 'C16', 'C41c', 'TL:ws3r,ws5r,ws10r,ws15r,ws30r')), ('C78', ('C1', 'C16', 'C41c', 'A10i52')),
         ('C79', ('A01NEW2', 'C41c', 'T4'))]
print('| agent10 file | my build | pairs 1min / 3min (mine, theirs) | rows in one and not the other |')
print('|---|---|---|---|')
for f, mem in PAIRS:
    try:
        b = a10_file(A10 + f + '.json')
    except Exception as e:  # noqa: BLE001
        print('| %s | %s | - | read failed: %s |' % (f, '+'.join(mem), e)); continue
    a = U(*mem)
    print('| %s | %s | %d, %d / %d, %d | %d / %d |' % (f, ' + '.join(mem), len(a['1min']), len(b['1min']), len(a['3min']),
                                                   len(b['3min']), len(set(a['1min']) ^ b['1min']), len(set(a['3min']) ^ b['3min'])))
