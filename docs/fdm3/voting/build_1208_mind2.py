"""build_1208_mind2.py: his 2026-12-08 *"gate on a minimum of 2 `D`'s"* + *"go"*; was build_1208_dp.py, his 2026-12-08 *"yes thanks"* (the strictest 'dp-honor-htf-1r-rev' applied to the voting walk, the sheet
built from his 2026-12-07 23:04:20 save) + *"add a column to the left of the timestamp to show if a row  was created by this
mech"*. The walk rows: ww_0829_0903_<side>_dp_ruled.pkl (full_run_dp.py on the banked defaults). The new column, headed
'dp-honor-htf-1r-rev', prints "yes" on a row the mech made and is empty on every other row (his 'rsi diff' flag style).
usage: build_1208_dp.py [write]  - write refuses while Excel holds the wip or if he saved it meanwhile."""
import os, sys, shutil, time, zipfile, pickle, re, glob
os.chdir('/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/vote')
T = '/mnt/c/Users/Administrator/Documents/__transfer/261204_fdm3_voting_wip.xlsx'; LOCK = '/mnt/c/Users/Administrator/Documents/__transfer/~$261204_fdm3_voting_wip.xlsx'
WRITE = sys.argv[1:] == ['write']
SIDE = 1
exec(open('walk.py').read())
HT = '2026-08-29 14:20:00'; hand_rsi = {(HT, 'long'): rsi_aligned(HT)}
exec(open('walk_sheet.py').read())
MT = os.stat(T).st_mtime; src = 'his_wip_1208_save_%s.xlsx' % time.strftime('%m%d_%H%M%S', time.gmtime(MT)); shutil.copyfile(T, src)
print('his save', time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(MT)), src)
RUNS = {sd: pickle.load(open('ww_0829_0903_%s_dp_mind2.pkl' % sd, 'rb')) for sd in ('long', 'short')}
assert all(R['knobs'] == dict(DP_HONOR=1, DP_HONOR_MIN_D=2, DP_HONOR_EVERY=0, DP_HONOR_LINES=1, DP_HONOR_USES=1, DP_HONOR_REF=0) for R in RUNS.values())
LONG, SHORT = RUNS['long']['rows'], RUNS['short']['rows']
for sd, R in RUNS.items():                                    # a dp row shares its (time, trade) with no other row: the flag is keyed by it
    for w in R['rows']:
        if w['cp'] in R['DP']: assert w['T'] == w['cp'] and w['off'] == 0 and sum(x['T'] == w['T'] for x in R['rows']) == 1, w['cp']
z = zipfile.ZipFile(src); s0 = z.read('xl/worksheets/sheet1.xml').decode(); st0 = _strs({'xl/sharedStrings.xml': z.read('xl/sharedStrings.xml')})
r10 = re.search(r'<row r="1".*?</row>', s0, re.S).group(0)
step = src
if _norm(_val(r10, 'A', 1, st0)) == _norm(INFO['DP']):         # a later build: his save already has the column at A
    front_col(src, 'step_d0.xlsx', False, INFO['DP']); step = 'step_d0.xlsx'
harvest2(step, 'the walk', ('long', 'short'), write=True)
INFOV = {}
for sd, R in (('long', LONG), ('short', SHORT)):
    for w in R:
        a, b = stall_counts(w['T'], 1 if sd == 'long' else -1)
        INFOV[(w['T'], sd)] = dict(SH=a, SL=b, DP='yes' if w['cp'] in RUNS[sd]['DP'] else '')
a, b = stall_counts(HT, 1); INFOV[(HT, 'long')] = dict(SH=a, SL=b, DP='')
z = zipfile.ZipFile(step); L0 = layout(z.read('xl/worksheets/sheet1.xml').decode(), _strs({'xl/sharedStrings.xml': z.read('xl/sharedStrings.xml')}))
if 'DP' not in L0['icol']:
    append_voter_col(step, 'step_d1.xlsx', INFO['DP'], None); step = 'step_d1.xlsx'
r = build2(step, 'wb_1208_mind2_pre.xlsx', {'long': LONG, 'short': SHORT}, 'the walk', rsi_hand=hand_rsi, info=INFOV)
print('rows', r['rows'], 'last', r['last'], 'stored', r['stored'], 'placed', r['placed'], 'unplaced', {k: v for k, v in r['unplaced'].items() if v}, 'dropped', len(r['dropped']))
front_col('wb_1208_mind2_pre.xlsx', 'step_d2.xlsx', True, INFO['DP'])
#   width: the new column A takes his 'rsi diff' column's width and style (his other yes / empty column), now one right
zz = zipfile.ZipFile('step_d2.xlsx'); FF = {i.filename: zz.read(i.filename) for i in zz.infolist()}; sx = FF['xl/worksheets/sheet1.xml'].decode()
k = _ci(L0['fcols'][0]) + 1 if 'DP' in L0['icol'] else _ci(L0['fcols'][0]) + 1
assert _norm(_val(re.search(r'<row r="1".*?</row>', sx, re.S).group(0), _cl(k), 1, _strs(FF))) == 'rsi diff'
cs = re.search(r'<col min="%d" max="%d"([^>]*)/>' % (k, k), sx); ca = re.search(r'<col min="1" max="1"([^>]*)/>', sx); assert cs and ca
sx = sx[:ca.start()] + '<col min="1" max="1"%s/>' % cs.group(1) + sx[ca.end():]
FF['xl/worksheets/sheet1.xml'] = sx.encode(); _write('wb_1208_mind2.xlsx', FF, [i.filename for i in zz.infolist()])
assert zipfile.ZipFile('wb_1208_mind2.xlsx').testzip() is None
pickle.dump(dict(r=r, INFOV=INFOV, MT=MT, src=src), open('wb_1208_mind2_res.pkl', 'wb'))
if WRITE:
    assert os.stat(T).st_mtime == MT and not glob.glob(LOCK), 'he saved or opened it meanwhile'
    shutil.copyfile('wb_1208_mind2.xlsx', T); print('written', time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(os.stat(T).st_mtime)))
