"""full_run_dp.py: the rules 1-6 voting walk, 2026-08-29 00:00:00 .. 2026-09-03 23:59:30, with his 1207
'dp-honor-htf-1r-rev' checkpoint conversion. The control (W_FDM3_DP_HONOR=0, W_FDM3_EXPERIMENT=1) must reproduce the banked
'mixed-geq30 + hband-r-rev' walk ww_0829_0903_<side>_mg.pkl row for row.
usage: full_run_dp.py long|short tag -> ww_0829_0903_<side>_dp_<tag>.pkl"""
import sys, pickle, time
SIDE = {'long': 1, 'short': -1}[sys.argv[1]]
exec(open('walk_window.py').read())
assert WK.CP_COMBO_FIRST_ROW_ONLY == 1 and WK.POST_CP_VOTE_RETEST == 120 and W['CB'] == 15 and W['MG'] == 8 and WK.RSI_ALIGNED_ROWS == 3
t0 = time.time()
RES = run('2026-08-29 00:00:00', '2026-09-03 23:59:30')
RES['knobs'] = dict(DP_HONOR=WK.DP_HONOR, DP_HONOR_MIN_D=WK.DP_HONOR_MIN_D, DP_HONOR_EVERY=WK.DP_HONOR_EVERY, DP_HONOR_LINES=WK.DP_HONOR_LINES, DP_HONOR_USES=WK.DP_HONOR_USES, DP_HONOR_REF=WK.DP_HONOR_REF)
if not WK.DP_HONOR:
    B = pickle.load(open('ww_0829_0903_%s_mg.pkl' % sys.argv[1], 'rb'))
    key = lambda res: [(w['cp'], w['T'], w['off'], tot(w['v'])) for w in res['rows']]
    assert key(RES) == key(B), 'CONTROL FAILED: the dp-honor-off walk is not the banked mixed-geq30 walk'
    assert RES['kept'] == B['kept']
    print('CONTROL OK: the dp-honor-off walk reproduces the banked walk,', len(RES['rows']), 'rows')
pickle.dump(RES, open('ww_0829_0903_%s_dp_%s.pkl' % (sys.argv[1], sys.argv[2]), 'wb'))
print(sys.argv[1], sys.argv[2], RES['knobs'], 'kept', len(RES['kept']), 'rows', len(RES['rows']), 'dp conversions', len(RES['DP']), 'took %.0f s' % (time.time() - t0))
