import json, sys
import mine as M
X = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10/xc/%s.json'
PAIRS = [('C1', M.m_C1), ('C16', M.m_C16), ('C41c', M.m_C41c), ('A01NEW2', M.m_C52), ('C47', M.m_C47),
         ('C48c4', M.m_C56), ('C12', M.m_C12), ('T52', lambda d: M.m_turn(d, ('ws3r', 'ws5r', 'ws10r'))),
         ('T4', lambda d: M.m_turn(d, ('ws3r', 'ws10r', 'ws15r', 'ws30r'))), ('T3', lambda d: M.m_turn(d, ('ws3r',))),
         ('T3_15_30', lambda d: M.m_turn(d, ('ws3r', 'ws15r', 'ws30r'))),
         ('C78', M.CANDS['C78']), ('C79', M.CANDS['C79']), ('C56T', M.CANDS['C81']), ('C12T', M.CANDS['C82'])]
for name, f in PAIRS:
    cells = []
    for k in ('1min', '3min'):
        d = M.get(k)
        z = json.load(open(X % name))[k]
        his = {(int(r), kk) for r, kk in zip(z['rows'], z['kinds']) if d['in_window'][int(r)]}
        mine = {p for p in f(d) if d['in_window'][p[0]]}
        only_m, only_h = sorted(mine - his), sorted(his - mine)
        cells.append('%s mine %d his %d  only-mine %d only-his %d %s %s' % (k, len(mine), len(his), len(only_m), len(only_h),
                     [(d['ts_utc'][r], kk) for r, kk in only_m[:4]], [(d['ts_utc'][r], kk) for r, kk in only_h[:4]]))
    print(name); [print('   ', c) for c in cells]
