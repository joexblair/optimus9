"""walk_sheet.py: his voting workbook, by SHEET NAME (his 1205 *"rename 'the walk' to 'pre-rule6 walk'"* / *"create a new
'the walk' sheet that carries the rules1-6"* / *"rename the 'not in use' column to 'rules WIP'"* / *"these values/marks will
need to be in your backing db table"*).
- add_walk_sheet: one-off restructure - the old sheet renamed, a copy of it placed first under the old name.
- build: refill a named sheet from walk rows - his 2 hand rows kept, column A ascending, D from the marks table, G (rules
  WIP) from the rules WIP table, E's cached value = the row's own F..U x row 2, hidden when E is not over -5 (his filter).
- harvest: read D and G off a named sheet of his save into the two tables; a blank cell clears that row's entry."""
import zipfile, re, calendar, time, uuid, json
from xml.sax.saxutils import escape, unescape
_unesc = lambda v: unescape(v, {'&quot;': '"', '&apos;': "'"})
exec(open('walkdb.py').read())
T_WIP = 'fdm3_walk_rules_wip'
DDL_WIP = """CREATE TABLE IF NOT EXISTS %s (
  row_ts DATETIME NOT NULL COMMENT 'the sheet row time, UTC - the ltf row''s open',
  trade_dir VARCHAR(5) NOT NULL COMMENT 'long / short, as column C prints it',
  checkpoint_ts DATETIME NULL COMMENT 'HIS 1206 the checkpoint the row belongs to; NULL on his hand rows',
  value VARCHAR(255) NOT NULL COMMENT 'his rules WIP cell (column G of ''the walk''), as typed',
  first_seen_row INT NULL COMMENT 'the sheet row it was on, when first read',
  read_from VARCHAR(160) NULL COMMENT 'the xlsx it was read from',
  recorded_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (row_ts, trade_dir)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci""" % T_WIP
W = dict(D=2, E=0, R6=10, CB=15, MG=8, F=1, G=6, H=3, I=2, J=1, K=0.5, L=3, M=2, N=1, O=2, P=1, Q=2, R=1, S=0.5)   # walk voters -> weights
#   HIS 1206 *"this new column will sit to the right of "rules WEIP""*: the rule 6 voter R6 is column H, the voters after it
#   one column right of where they were (F I..V; until 1206 F..U)
COL = dict(zip(W, ['F', 'G', 'H'] + [chr(ord('I') + k) for k in range(len(W) - 3)]))            # walk voter -> sheet column
VCOLS = [COL[c] for c in W]                                                                 # F..W (his 1206 combo I)
WIPCOL = COL['E']                                                                           # G
#   1207: his 16:55:00 +120 hand row left the sheet at his *"for the ~duplicates, retain the highest summed vote data"* - the walk's
#   checkpoint 16:53:00 row prints on the same time and offset (summed vote 3.5 against his -0.5); its cells are in
#   his_hand_rows_1207_0200.json and the notes. Off this list, a (16:55:00, 120) row is the walk's, not a hand row.
HIS = (('2026-08-29 14:20:00', 60),)
serial = lambda T: calendar.timegm(time.strptime(T, '%Y-%m-%d %H:%M:%S')) / 86400 + 25569
unser = lambda v: time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(round((float(v) - 25569) * 86400)))

def _read(src):
    zin = zipfile.ZipFile(src)
    return zin, {n: zin.read(n) for n in zin.namelist()}, [zipfile.ZipInfo(i.filename, i.date_time) for i in zin.infolist()]
def _write(dst, F, order):
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zo:
        for n in order: zo.writestr(n, F[n])
    assert zipfile.ZipFile(dst).testzip() is None
def sheet_part(F, name):
    """-> (part, sheetId, position) of the sheet called `name`."""
    wb = F['xl/workbook.xml'].decode(); sheets = re.findall(r'<sheet name="([^"]*)" sheetId="(\d+)" r:id="(rId\d+)"/>', wb)
    pos = [s[0] for s in sheets].index(name); rid = sheets[pos][2]
    tgt = re.search(r'Id="%s" Type="[^"]*/worksheet" Target="([^"]+)"' % rid, F['xl/_rels/workbook.xml.rels'].decode()).group(1)
    return 'xl/' + tgt, int(sheets[pos][1]), pos
def _cell(row, col, n):
    m = re.search(r'<c r="%s%d"[^>]*?(?:/>|>.*?</c>)' % (col, n), row, re.S); return m
def _val(row, col, n, strs):
    m = _cell(row, col, n)
    if not m: return None
    c = m.group(0)
    if ' t="s"' in c: return re.sub('<[^>]+>', '', strs[int(re.search(r'<v>(\d+)</v>', c).group(1))])
    if 'inlineStr' in c: return ''.join(re.findall(r'<t[^>]*>(.*?)</t>', c, re.S))
    v = re.search(r'<v>([^<]*)</v>', c)
    return v.group(1) if v else None
def _strs(F): return re.findall(r'<si>(.*?)</si>', F['xl/sharedStrings.xml'].decode(), re.S)

def add_walk_sheet(src, dst, new='the walk', old='pre-rule6 walk'):
    zin, F, order = _read(src); names = [i.filename for i in order]
    part, sid, pos = sheet_part(F, new); assert (part, sid, pos) == ('xl/worksheets/sheet1.xml', 1, 0)
    assert 'xl/worksheets/sheet3.xml' not in F
    wb = F['xl/workbook.xml'].decode(); rels = F['xl/_rels/workbook.xml.rels'].decode()
    assert 'Id="rId7"' not in rels and 'sheetId="3"' not in wb
    a = '<sheet name="%s" sheetId="1" r:id="rId1"/>' % new; assert wb.count(a) == 1
    wb = wb.replace(a, '<sheet name="%s" sheetId="3" r:id="rId7"/><sheet name="%s" sheetId="1" r:id="rId1"/>' % (new, old))
    m = re.search(r'<definedName name="_xlnm._FilterDatabase" localSheetId="0" hidden="1">\'%s\'!(\$A\$1:\$U\$\d+)</definedName>' % new, wb)
    wb = wb.replace(m.group(0), '<definedName name="_xlnm._FilterDatabase" localSheetId="0" hidden="1">\'%s\'!%s</definedName>'
                    '<definedName name="_xlnm._FilterDatabase" localSheetId="1" hidden="1">\'%s\'!%s</definedName>' % (new, m.group(1), old, m.group(1)))
    assert "'%s'!" % new in wb and wb.count('_xlnm._FilterDatabase') == 2
    F['xl/workbook.xml'] = wb.encode()
    F['xl/_rels/workbook.xml.rels'] = rels.replace('</Relationships>', '<Relationship Id="rId7" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet3.xml"/></Relationships>').encode()
    ct = F['[Content_Types].xml'].decode(); o2 = '<Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
    assert ct.count(o2) == 1; F['[Content_Types].xml'] = ct.replace(o2, o2 + o2.replace('sheet2.xml', 'sheet3.xml')).encode()
    app = F['docProps/app.xml'].decode()
    app = app.replace('<vt:i4>2</vt:i4>', '<vt:i4>3</vt:i4>', 1)
    t = '<vt:vector size="2" baseType="lpstr"><vt:lpstr>%s</vt:lpstr>' % new; assert app.count(t) == 1
    F['docProps/app.xml'] = app.replace(t, '<vt:vector size="3" baseType="lpstr"><vt:lpstr>%s</vt:lpstr><vt:lpstr>%s</vt:lpstr>' % (new, old)).encode()
    s1 = F[part].decode(); uid = re.search(r'xr:uid="(\{[^}]+\})"', s1).group(1)
    s3 = s1.replace(uid, '{%s}' % str(uuid.uuid4()).upper())
    F[part] = s1.replace('<sheetView tabSelected="1" ', '<sheetView ', 1).encode()
    g1 = re.search(r'<c r="G1"( s="\d+")? t="s"><v>(\d+)</v></c>', s3); assert re.sub('<[^>]+>', '', _strs(F)[int(g1.group(2))]) == 'not in use'
    s3 = s3.replace(g1.group(0), '<c r="G1"%s t="inlineStr"><is><t>rules WIP</t></is></c>' % (g1.group(1) or ''))
    F['xl/worksheets/sheet3.xml'] = s3.encode()
    F['xl/worksheets/_rels/sheet3.xml.rels'] = F['xl/worksheets/_rels/sheet1.xml.rels']
    i = names.index('xl/worksheets/sheet2.xml')
    names[i + 1:i + 1] = ['xl/worksheets/sheet3.xml']
    j = names.index('xl/worksheets/_rels/sheet2.xml.rels'); names[j + 1:j + 1] = ['xl/worksheets/_rels/sheet3.xml.rels']
    _write(dst, F, names)

def _keyed(rows, col):
    """HIS 1206 *"if my marks still belong to a cp, then you should be able to line them up with the new offsets"*: a mark
    (or rules WIP value) on a walk row belongs to its CHECKPOINT and goes on whatever row that checkpoint prints on now;
    one on a hand row (checkpoint_ts NULL) stays on that row's time. -> (by checkpoint, by row time, every row key)."""
    f = lambda t: t.strftime('%Y-%m-%d %H:%M:%S')
    by_cp, by_row, every = {}, {}, set()
    for x in rows:
        rk = (f(x['row_ts']), x['trade_dir']); every.add(rk)
        if x['checkpoint_ts'] is not None and not x.get('hand_row'):       # 1207 key: a hand row carries hand_row 1
            ck = (f(x['checkpoint_ts']), x['trade_dir'])
            assert ck not in by_cp, ('two entries on one checkpoint', ck, by_cp[ck][0], rk)
            by_cp[ck] = (rk, x[col])
        else:
            by_row[rk] = (rk, x[col])
    return by_cp, by_row, every


def _find(K, x):
    """the stored entry for sheet record x: a hand row by its time, a walk row by its checkpoint (an entry stored
    before checkpoints were kept, by its time)."""
    by_cp, by_row, _ = K
    if x['his']:
        return by_row.get((x['T'], 'long'))
    return by_cp.get((x['cp'], 'long')) or by_row.get((x['T'], 'long'))


def build(src, dst, walkrows, name='the walk'):
    zin, F, order = _read(src); names = [i.filename for i in order]
    part, sid, pos = sheet_part(F, name); s = F[part].decode(); strs = _strs(F)
    assert _val(s, 'G', 1, strs) == 'rules WIP', _val(s, 'G', 1, strs)
    m = re.search(r'<f t="shared" ref="E3:[^"]*" si="0">(.*?)</f>', s, re.S) or re.search(r'<c r="E3"[^>]*><f>(.*?)</f>', s, re.S)
    master = m.group(1); assert master.startswith('SUM(F3*$F$2)') and ('SUM(%s3*$%s$2)' % (VCOLS[-1], VCOLS[-1])) in master, master
    FML = lambda n: re.sub(r'(?<![$A-Z])([A-Z]{1,2})3(?=\*)', lambda q: q.group(1) + str(n), master)
    assert all(('SUM(%s3*$%s$2)' % (c, c)) in master for c in VCOLS)
    rows = {int(re.search(r'<row r="(\d+)"', r).group(1)): r for r in re.findall(r'<row r="\d+".*?</row>', s, re.S)}
    w2 = {c: float(_val(rows[2], c, 2, strs) or 0) for c in VCOLS}
    assert all(w2[COL[c]] == W[c] for c in W if c != 'E'), w2              # the walk picked its rows on these weights
    def explicit(r, n):
        r = re.sub(r'<c r="E%d"([^>]*)><f[^>]*?(?:/>|>.*?</f>)' % n, lambda q: '<c r="E%d"%s><f>%s</f>' % (n, q.group(1), FML(n)), r, flags=re.S)
        assert r.count('<f>') == 1, n
        return r
    def renum(r, a, b):
        r = r.replace('<row r="%d"' % a, '<row r="%d"' % b, 1)
        r = re.sub(r'<c r="([A-Z]+)%d"' % a, lambda q: '<c r="%s%d"' % (q.group(1), b), r)
        return r.replace('<f>%s</f>' % FML(a), '<f>%s</f>' % FML(b))
    his, tmpl = [], None
    for n in sorted(rows):
        if n < 3: continue
        r = explicit(rows[n], n); off = int(float(_val(r, 'B', n, strs))); T = unser(_val(r, 'A', n, strs))
        if (T, off) in HIS:
            cpT = time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(calendar.timegm(time.strptime(T, '%Y-%m-%d %H:%M:%S')) - off))
            his.append(dict(T=T, cp=cpT, xml=r, n0=n, his=True))
        elif tmpl is None:
            tmpl = re.sub(r'<row r="%d"([^>]*?) hidden="1"' % n, r'<row r="%d"\1' % n, r); tn = n
    assert len(his) == 2, his
    recs = list(his)
    for w in walkrows:
        r = tmpl
        r = re.sub(r'(<c r="A%d"[^>]*><v>)[^<]*' % tn, lambda q: q.group(1) + repr(serial(w['T'])), r)
        r = re.sub(r'(<c r="B%d"[^>]*><v>)[^<]*' % tn, lambda q: q.group(1) + str(w['off']), r)
        for c in W:
            if c != 'E': r = re.sub(r'(<c r="%s%d"[^>]*><v>)[^<]*' % (COL[c], tn), lambda q: q.group(1) + '%g' % w['v'][c], r)
        recs.append(dict(T=w['T'], cp=w['cp'], xml=r, n0=tn, his=False, walk_tot=sum(w['v'][c] * W[c] for c in W)))
    recs.sort(key=lambda x: (x['T'], x['cp'], not x['his']))
    d = db()
    try:
        MK = _keyed(d.execute('SELECT row_ts, trade_dir, checkpoint_ts, mark FROM %s' % T_MARK, fetch=True), 'mark')
        WIP = _keyed(d.execute('SELECT row_ts, trade_dir, checkpoint_ts, value FROM %s' % T_WIP, fetch=True), 'value')
    finally:
        d.disconnect()
    #   his filter: rows hide only while the sheet's filter holds his E criterion (his 1205 "leave the excel filter disabled")
    fm = re.search(r'<autoFilter[^>]*>\s*<filterColumn colId="4"><customFilters><customFilter operator="greaterThan" val="(-?[\d.]+)"/>', s)
    crit = float(fm.group(1)) if fm else None
    out = {1: rows[1], 2: rows[2]}; placed, wplaced = set(), set(); nh = 0; tots = []
    for i, x in enumerate(recs):
        n = 3 + i; r = renum(x['xml'], x['n0'], n)
        r = re.sub(r'<c r="D%d"[^>]*?(?:/>|>.*?</c>)' % n, '', r, flags=re.S)
        mk = _find(MK, x)
        if mk: placed.add(mk[0]); mk = mk[1]
        if mk:
            c = _cell(r, 'C', n)
            r = r[:c.end()] + '<c r="D%d" s="9" t="inlineStr"><is><t>%s</t></is></c>' % (n, escape(mk)) + r[c.end():]
        g = _cell(r, WIPCOL, n)
        if g is None:                                                   # Excel drops an empty G cell on save: put one after F
            f = _cell(r, 'F', n); r = r[:f.end()] + '<c r="%s%d"/>' % (WIPCOL, n) + r[f.end():]; g = _cell(r, WIPCOL, n)
        st = re.search(r' s="(\d+)"', g.group(0)); st = ' s="%s"' % st.group(1) if st else ''
        wv = _find(WIP, x)
        if wv: wplaced.add(wv[0]); wv = wv[1]
        if wv is None: gx = '<c r="%s%d"%s/>' % (WIPCOL, n, st)
        else:
            try: float(wv); gx = '<c r="%s%d"%s><v>%s</v></c>' % (WIPCOL, n, st, wv)
            except ValueError: gx = '<c r="%s%d"%s t="inlineStr"><is><t>%s</t></is></c>' % (WIPCOL, n, st, escape(wv))
        r = r[:g.start()] + gx + r[g.end():]
        num = lambda c: (lambda v: float(v) if v not in (None, '') and re.match(r'^-?[\d.]+(E-?\d+)?$', v) else 0.0)(_val(r, c, n, strs))
        tot = sum(num(c) * w2[c] for c in VCOLS)
        if not x['his'] and wv is None: assert abs(tot - x['walk_tot']) < 1e-9, (x['T'], tot, x['walk_tot'])
        r = re.sub(r'(<c r="E%d"[^>]*><f>.*?</f>)(?:<v>[^<]*</v>)?' % n, lambda q: q.group(1) + '<v>%s</v>' % ('%.10g' % tot), r, flags=re.S)
        r = re.sub(r'(<row r="%d"[^>]*?) hidden="1"' % n, r'\1', r)
        if crit is not None and not tot > crit: r = r.replace('<row r="%d"' % n, '<row r="%d" hidden="1"' % n, 1); nh += 1
        out[n] = r; tots.append((x['T'], tot))
    last = 2 + len(recs)
    s = s.replace(re.search(r'<sheetData>.*</sheetData>', s, re.S).group(0), '<sheetData>' + ''.join(out[n] for n in sorted(out)) + '</sheetData>')
    s = re.sub(r'<dimension ref="A1:([A-Z]+)\d+"', lambda q: '<dimension ref="A1:%s%d"' % (q.group(1), last), s)
    s = re.sub(r'<autoFilter ref="A1:%s\d+"' % VCOLS[-1], '<autoFilter ref="A1:%s%d"' % (VCOLS[-1], last), s)
    F[part] = s.encode()
    wb = F['xl/workbook.xml'].decode()
    dn = re.compile(r'(<definedName name="_xlnm._FilterDatabase" localSheetId="%d" hidden="1">\'%s\'!\$A\$1:\$%s\$)\d+' % (pos, re.escape(name), VCOLS[-1]))
    assert len(dn.findall(wb)) == 1; F['xl/workbook.xml'] = dn.sub(lambda q: q.group(1) + str(last), wb).encode()
    cc = F['xl/calcChain.xml'].decode(); keep, cur = [], None
    for e in re.findall(r'<c [^>]*/>', cc):
        im = re.search(r' i="(\d+)"', e); cur = int(im.group(1)) if im else cur
        if cur != sid: keep.append(re.sub(r' l="1"', '', e) if ' i="' in e else e.replace('/>', ' i="%d"/>' % cur))
    keep += ['<c r="E%d" i="%d"/>' % (n, sid) for n in range(3, last + 1)]
    F['xl/calcChain.xml'] = re.sub(r'(<calcChain[^>]*>).*(</calcChain>)', lambda q: q.group(1) + ''.join(keep) + q.group(2), cc, flags=re.S).encode()
    _write(dst, F, names)
    return dict(rows=len(recs), last=last, hidden=nh, marks=len(MK[2]), placed=len(placed), unplaced=sorted(set(MK[2]) - placed),
                wip=len(WIP[2]), wip_placed=len(wplaced), wip_unplaced=sorted(set(WIP[2]) - wplaced), tots=tots, g2=w2[WIPCOL])

def harvest(src, name='the walk', write=True):
    """D (his marks) and G (rules WIP) of every row on sheet `name` -> the two tables. A blank cell clears that row's entry."""
    zin, F, order = _read(src); part, sid, pos = sheet_part(F, name); s = F[part].decode(); strs = _strs(F)
    got = []
    for n, row in re.findall(r'<row r="(\d+)"(.*?)</row>', s, re.S):
        n = int(n)
        if n < 3: continue
        row = '<row r="%d"%s' % (n, row)
        T = unser(_val(row, 'A', n, strs)); dr = (_val(row, 'C', n, strs) or 'long').strip().lower()
        off = int(float(_val(row, 'B', n, strs)))
        cp = None if (T, off) in HIS else time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(calendar.timegm(time.strptime(T, '%Y-%m-%d %H:%M:%S')) - max(off, 0)))
        got.append((T, dr, n, (_val(row, 'D', n, strs) or '').strip(), (_val(row, WIPCOL, n, strs) or '').strip(), cp))
    if not write: return [g[:5] for g in got]
    d = db(); tag = '%s [%s]' % (src.split('/')[-1], name)
    try:
        d.execute(DDL_WIP)
        for T, dr, n, mk, wv, cp in got:
            for tbl, col, v in ((T_MARK, 'mark', mk), (T_WIP, 'value', wv)):
                #   HIS 1206 a walk row's entry belongs to its checkpoint: drop the checkpoint's entry stored under another row time
                if cp: d.execute('DELETE FROM %s WHERE checkpoint_ts = %%s AND trade_dir = %%s AND row_ts <> %%s' % tbl, (cp, dr, T))
                if v: d.execute('INSERT INTO %s (row_ts, trade_dir, checkpoint_ts, %s, first_seen_row, read_from) VALUES (%%s,%%s,%%s,%%s,%%s,%%s) '
                                'ON DUPLICATE KEY UPDATE %s = VALUES(%s), checkpoint_ts = VALUES(checkpoint_ts), read_from = VALUES(read_from)' % (tbl, col, col, col), (T, dr, cp, v, n, tag))
                else: d.execute('DELETE FROM %s WHERE row_ts = %%s AND trade_dir = %%s' % tbl, (T, dr))
    finally:
        d.disconnect()
    return got


def _ci(col):
    n = 0
    for ch in col: n = n * 26 + ord(ch) - 64
    return n
def _cl(n):
    s = ''
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s


def _unshare(s, col):
    """Excel saves a column of like formulas as shared ones (a master <f t="shared" ref=.. si=k>text</f>, the rest
    <f t="shared" si=k/>). -> the sheet with every `col` formula written out in full on its own row, the relative row
    numbers moved from the master's row to the cell's; $-anchored refs kept."""
    master = {}
    for m in re.finditer(r'<c r="%s(\d+)"[^>]*>\s*<f t="shared" ref="[^"]+" si="(\d+)">(.*?)</f>' % col, s, re.S):
        master[m.group(2)] = (int(m.group(1)), m.group(3))
    def one(q):
        n, si = int(q.group(2)), q.group(4)
        r0, text = master[si]
        text = re.sub(r'(?<![$A-Z])([A-Z]{1,3})%d(?![\d])' % r0, lambda z: '%s%d' % (z.group(1), n), text)
        return '%s<f>%s</f>' % (q.group(1), text)
    s2 = re.sub(r'(<c r="(%s)(\d+)"[^>]*>)\s*<f t="shared"(?: ref="[^"]+")? si="(\d+)"(?:/>|>.*?</f>)' % col,
                lambda q: one(type('Q', (), {'group': lambda self, i: {1: q.group(1), 2: q.group(3), 4: q.group(4)}[i]})()), s, flags=re.S)
    assert 't="shared"' not in ''.join(re.findall(r'<c r="%s\d+"[^>]*>.*?</c>' % col, s2, re.S)), 'a shared formula left'
    return s2


def insert_voter_col(src, dst, name, at, header, weight, hand=None):
    """HIS 1206: insert a voter column at `at` on sheet `name` - every cell, formula, column width, filter, dimension and
    view reference at or right of `at` moves one column right; row 1 gets `header` (G1's style), row 2 `weight` (G2's style),
    every data row a 0 (H's old style), and each row's E formula gets SUM(at{n}*$at$2) after its G term. `hand`: {row time:
    value} for his hand rows. -> dict of what moved."""
    zin, F, order = _read(src); names = [i.filename for i in order]
    part, sid, pos = sheet_part(F, name); s = _unshare(F[part].decode(), 'E'); k0 = _ci(at)
    assert not re.search(r'<mergeCell|<dataValidation|<hyperlink', s), 'a sheet feature this insert does not move'
    sh = lambda col: _cl(_ci(col) + 1) if _ci(col) >= k0 else col
    shref = lambda t: re.sub(r'(\$?)([A-Z]{1,3})(\$?)(\d+)', lambda q: q.group(1) + sh(q.group(2)) + q.group(3) + q.group(4), t)
    head, body, tail = re.match(r'(.*<sheetData>)(.*)(</sheetData>.*)', s, re.S).groups()
    #   the cells
    body = re.sub(r'<c r="([A-Z]+)(\d+)"', lambda q: '<c r="%s%s"' % (sh(q.group(1)), q.group(2)), body)
    body = re.sub(r'(<f[^>]*>)(.*?)(</f>)', lambda q: q.group(1) + shref(q.group(2)) + q.group(3), body, flags=re.S)
    body = re.sub(r'<f ([^>]*)ref="([^"]+)"', lambda q: '<f %sref="%s"' % (q.group(1), shref(q.group(2))), body)
    body = re.sub(r'spans="(\d+):(\d+)"', lambda q: 'spans="%s:%d"' % (q.group(1), int(q.group(2)) + (int(q.group(2)) >= k0)), body)
    prev = _cl(k0 - 1); out = []; nf = 0
    strs = _strs(F)
    for n, row in re.findall(r'<row r="(\d+)"(.*?</row>)', body, re.S):
        n = int(n); r = '<row r="%d"%s' % (n, row)
        g = _cell(r, prev, n)
        st = re.search(r' s="(\d+)"', g.group(0)).group(1) if g and re.search(r' s="(\d+)"', g.group(0)) else None
        if n == 1:
            cell = '<c r="%s1"%s t="inlineStr"><is><t>%s</t></is></c>' % (at, ' s="%s"' % st if st else '', escape(header))
        elif n == 2:
            cell = '<c r="%s2"%s><v>%g</v></c>' % (at, ' s="%s"' % st if st else '', weight)
        else:
            nx = _cell(r, sh(at), n); sx = re.search(r' s="(\d+)"', nx.group(0)) if nx else None
            T = unser(_val(r, 'A', n, strs))
            v = (hand or {}).get(T, 0)
            cell = '<c r="%s%d"%s><v>%g</v></c>' % (at, n, ' s="%s"' % sx.group(1) if sx else '', v)
            e = re.search(r'(<c r="E%d"[^>]*><f>)(.*?)(</f>)' % n, r, re.S)
            assert e and 'SUM(%s%d*$%s$2)' % (prev, n, prev) in e.group(2), n
            r = r[:e.start(2)] + e.group(2).replace('SUM(%s%d*$%s$2)+' % (prev, n, prev), 'SUM(%s%d*$%s$2)+SUM(%s%d*$%s$2)+' % (prev, n, prev, at, n, at), 1) + r[e.end(2):]
            nf += 1
        if g is None:                                              # no cell left of it: before the first cell right of it
            nxt = [q for q in re.finditer(r'<c r="([A-Z]+)%d"' % n, r) if _ci(q.group(1)) > k0]
            i = nxt[0].start() if nxt else r.index('</row>')
            r = r[:i] + cell + r[i:]
        else:
            g = _cell(r, prev, n); r = r[:g.end()] + cell + r[g.end():]
        out.append(r)
    body = ''.join(out)
    #   the rest of the sheet
    def cols(m):
        a, b = int(m.group(1)), int(m.group(2))
        if a >= k0: a, b = a + 1, b + 1
        elif b >= k0: b += 1
        return '<col min="%d" max="%d"' % (a, min(b, 16384))      # Excel's last column is 16384
    head = re.sub(r'<col min="(\d+)" max="(\d+)"', cols, head)
    head = re.sub(r'<dimension ref="([^"]+)"', lambda q: '<dimension ref="%s"' % shref(q.group(1)), head)
    head = re.sub(r'(topLeftCell|activeCell|sqref)="([^"]+)"', lambda q: '%s="%s"' % (q.group(1), shref(q.group(2))), head)
    tail = re.sub(r'<autoFilter ref="([^"]+)"', lambda q: '<autoFilter ref="%s"' % shref(q.group(1)), tail)
    tail = re.sub(r'sqref="([^"]+)"', lambda q: 'sqref="%s"' % shref(q.group(1)), tail)
    F[part] = (head + body + tail).encode()
    wb = F['xl/workbook.xml'].decode()
    dn = re.compile(r'(<definedName name="_xlnm._FilterDatabase" localSheetId="%d" hidden="1">\'%s\'!)([^<]+)' % (pos, re.escape(name)))
    assert len(dn.findall(wb)) == 1
    F['xl/workbook.xml'] = dn.sub(lambda q: q.group(1) + shref(q.group(2)), wb).encode()
    _write(dst, F, names)
    return dict(rows=len(out), formulas=nf)


# ---------------------------------------------------------------------------------------------------------------------
#   HIS 1207 LAYOUT: his 00:10 save added 'geq30 count' (E) and 'geq30 stalled' (F) and moved 'summed vote' to G, the voters
#   to H..Y. From here every column is found BY ITS HEADER in row 1, so a column he inserts moves with him. His hand
#   columns = every headed column that is not a voter, not A..C and not the summed vote: D 'profit able' (the marks
#   table) and the rest (the hand-columns table, one entry per header). HIS 1207 *"create the short results for the 08-29
#   to 09-01 full days and drop them in the wip file"*: the SHORT rows go on their own sheet 'short walk', column C short.
NAME = dict(D='htf lo: divpm r diff ws20-29', E='rules WIP', R6='rule 6', CB='ws5/ws10/geq30 combo', MG='mixed-geq30 + hband-r-rev', F='htf lo: last 1r diff ws20-29',
            G='if any geq30: last 1r diff', H='ws5/10/15 sameside oob', I='htf aw flip', J='htf b9 jump', K='htf lo: x cross ws20-30', L='vwap',
            M='ltf lo: divpm r diff of 5 (ws3-7)', N='ltf hi: divpm r diff of 8 ws8-15', O='ltf lo: last 1r diff of 5 ws3-7',
            P='ltf hi: last 1r diff of 8 ws8-15', Q='ltf aw flip', R='ltf b9 jump', S='ltf x cross')
_norm = lambda t: ' '.join((t or '').split())
T_HAND = 'fdm3_walk_hand_cols'
DDL_HAND = """CREATE TABLE IF NOT EXISTS %s (
  row_ts DATETIME NOT NULL COMMENT 'the sheet row time, UTC - the ltf row''s open',
  trade_dir VARCHAR(5) NOT NULL COMMENT 'long / short, as column C prints it',
  col_header VARCHAR(64) NOT NULL COMMENT 'HIS 1207 the header of his hand column, as row 1 prints it (eg geq30 count)',
  checkpoint_ts DATETIME NULL COMMENT 'the checkpoint the row belongs to; NULL on his hand rows',
  value VARCHAR(255) NOT NULL COMMENT 'his cell, as typed',
  first_seen_row INT NULL COMMENT 'the sheet row it was on, when first read',
  read_from VARCHAR(160) NULL COMMENT 'the xlsx it was read from',
  recorded_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (row_ts, trade_dir, col_header)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci""" % T_HAND


def layout(s, strs):
    """-> the sheet's columns by header: sum, vcol {voter: col}, vcols, wip, hand [cols], hdr {col: header}, last."""
    r1 = re.search(r'<row r="1".*?</row>', s, re.S).group(0); H = {}
    for c in re.finditer(r'<c r="([A-Z]+)1"', r1):
        h = _norm(_val(r1, c.group(1), 1, strs))
        if h: assert h not in H, ('two columns headed', h); H[h] = c.group(1)
    for h, c in (('time', 'A'), ('offset from checkpoint (s)', 'B'), ('trade dir', 'C')):
        assert H.get(h) == c, (h, H.get(h), 'HIS 1208 column A is the dp-honor marker: front_col(src, dst, False) first')
    MKC = H['profit able']                                      # his 1207 19:08 save moved 'profit able' D -> G: found by its header
    vcol = {k: H[_norm(NAME[k])] for k in W if _norm(NAME[k]) in H}; missing = [k for k in W if k not in vcol]   # 1207: a new voter, not yet on his sheet
    rcol = {k: H[RNAME[k]] for k in RNAME if RNAME[k] in H} if 'RNAME' in globals() else {}
    aug = H.get(AUGD) if 'AUGD' in globals() else None
    assert len(rcol) in (0, 4) and bool(rcol) == bool(aug), (rcol, aug)
    icol = {k: H[INFO[k]] for k in INFO if INFO[k] in H} if 'INFO' in globals() else {}      # 1207 the stall counts: mine to fill
    used = set(vcol.values()) | {'A', 'B', 'C', MKC, H['summed vote']} | set(rcol.values()) | ({aug} if aug else set()) | set(icol.values())
    rest = [c for c in H.values() if c not in used]
    #   his 1207 *"added a diff column for the rsi alignment tests"* ('rsi diff', a formula): a column of HIS FORMULAS is
    #   carried as his formula on every row, never stored as typed data
    fcols = sorted((c for c in rest if re.search(r'<c r="%s(?:[3-9]|\d\d+)"[^>]*>\s*<f' % c, s)), key=_ci)
    hand = sorted((c for c in rest if c not in fcols), key=_ci)
    return dict(sum=H['summed vote'], vcol=vcol, vcols=sorted(vcol.values(), key=_ci), wip=vcol['E'], hand=hand,
                hdr={c: h for h, c in H.items()}, last=max(vcol.values(), key=_ci), rcol=rcol, aug=aug, mark=MKC, fcols=fcols, missing=missing, icol=icol)


def _put(r, col, n, cx):
    """row xml r with column col's cell replaced by cx (None = removed), cells kept in column order."""
    r = re.sub(r'<c r="%s%d"[^>]*?(?:/>|>.*?</c>)' % (col, n), '', r, count=1, flags=re.S)
    if cx is None: return r
    k = _ci(col)
    for c in re.finditer(r'<c r="([A-Z]+)%d"' % n, r):
        if _ci(c.group(1)) > k: return r[:c.start()] + cx + r[c.start():]
    i = r.rindex('</row>'); return r[:i] + cx + r[i:]


def _txt(col, n, st, v):
    if v is None or v == '': return '<c r="%s%d"%s/>' % (col, n, st)
    try: float(v); return '<c r="%s%d"%s><v>%s</v></c>' % (col, n, st, v)
    except ValueError: return '<c r="%s%d"%s t="inlineStr"><is><t>%s</t></is></c>' % (col, n, st, escape(v))


def _find2(K, x, side):
    by_cp, by_row, _ = K
    if x['his']: return by_row.get((x['T'], side))
    return by_cp.get((x['cp'], side)) or by_row.get((x['T'], side))


def add_sheet(src, dst, from_name='the walk', new='short walk'):
    """a copy of sheet `from_name` added as the LAST sheet, named `new` (its rows are refilled by build2)."""
    zin, F, order = _read(src); names = [i.filename for i in order]
    part, sid, pos = sheet_part(F, from_name)
    wb = F['xl/workbook.xml'].decode(); rels = F['xl/_rels/workbook.xml.rels'].decode()
    sheets = re.findall(r'<sheet name="([^"]*)" sheetId="(\d+)" r:id="(rId\d+)"/>', wb); assert new not in [x[0] for x in sheets]
    nid = max(int(x[1]) for x in sheets) + 1; rid = 'rId%d' % (max(int(x) for x in re.findall(r'Id="rId(\d+)"', rels)) + 1)
    k = 1
    while 'xl/worksheets/sheet%d.xml' % k in F: k += 1
    npart = 'xl/worksheets/sheet%d.xml' % k
    last = sheets[-1]; a = '<sheet name="%s" sheetId="%s" r:id="%s"/>' % last; assert wb.count(a) == 1
    wb = wb.replace(a, a + '<sheet name="%s" sheetId="%d" r:id="%s"/>' % (escape(new), nid, rid))
    fd = re.search(r'<definedName name="_xlnm._FilterDatabase" localSheetId="%d" hidden="1">\'%s\'!([^<]+)</definedName>' % (pos, re.escape(from_name)), wb)
    wb = wb.replace(fd.group(0), fd.group(0) + '<definedName name="_xlnm._FilterDatabase" localSheetId="%d" hidden="1">\'%s\'!%s</definedName>'
                    % (len(sheets), escape(new), fd.group(1)))
    F['xl/workbook.xml'] = wb.encode()
    F['xl/_rels/workbook.xml.rels'] = rels.replace('</Relationships>', '<Relationship Id="%s" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet%d.xml"/></Relationships>' % (rid, k)).encode()
    ct = F['[Content_Types].xml'].decode(); o = '<Override PartName="/%s" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' % part
    assert ct.count(o) == 1; F['[Content_Types].xml'] = ct.replace(o, o + o.replace(part, npart)).encode()
    app = F['docProps/app.xml'].decode(); n0 = len(sheets)
    a1 = '<vt:i4>%d</vt:i4>' % n0; assert app.count(a1) == 1; app = app.replace(a1, '<vt:i4>%d</vt:i4>' % (n0 + 1))
    m = re.search(r'<vt:vector size="%d" baseType="lpstr">(.*?)</vt:vector>' % n0, app, re.S)
    app = app.replace(m.group(0), '<vt:vector size="%d" baseType="lpstr">%s<vt:lpstr>%s</vt:lpstr></vt:vector>' % (n0 + 1, m.group(1), escape(new)))
    F['docProps/app.xml'] = app.encode()
    s1 = F[part].decode(); uid = re.search(r'xr:uid="(\{[^}]+\})"', s1).group(1)
    s2 = s1.replace(uid, '{%s}' % str(uuid.uuid4()).upper()).replace('<sheetView tabSelected="1" ', '<sheetView ', 1)
    F[npart] = s2.encode()
    rp = part.replace('worksheets/', 'worksheets/_rels/') + '.rels'
    if rp in F: F[npart.replace('worksheets/', 'worksheets/_rels/') + '.rels'] = F[rp]
    i = max(j for j, x in enumerate(names) if x.startswith('xl/worksheets/sheet')); names[i + 1:i + 1] = [npart]
    if rp in F:
        i = max(j for j, x in enumerate(names) if x.startswith('xl/worksheets/_rels/')); names[i + 1:i + 1] = [npart.replace('worksheets/', 'worksheets/_rels/') + '.rels']
    _write(dst, F, names)
    return npart, nid


def build2(src, dst, walkrows, name='the walk', side='long', rsi_hand=None, info=None):
    """build, by header: refill sheet `name` from walk rows of trade `side`. LONG keeps his 2 hand rows; every hand column
    goes back on its checkpoint's row; the summed vote's cached value = the row's voters x row 2. HIS 1207 *"print the short
    walk on the "the walk" sheet.  ie long and short on the same sheet"*: walkrows may be {side: rows} - both sides on one
    sheet, column A ascending, column C each row's own side."""
    BY = walkrows if isinstance(walkrows, dict) else {side: walkrows}
    assert set(BY) <= {'long', 'short'}, BY.keys()
    zin, F, order = _read(src); names = [i.filename for i in order]
    part, sid, pos = sheet_part(F, name); strs = _strs(F); s0 = F[part].decode(); L = layout(s0, strs)
    S, VC, WP, MKC, FC = L['sum'], L['vcols'], L['wip'], L['mark'], L['fcols']
    assert not L['missing'], ('voter columns missing from the sheet', L['missing'])
    s = _unshare(s0, S)
    for c in FC: s = _unshare(s, c)
    rows = {int(re.search(r'<row r="(\d+)"', r).group(1)): r for r in re.findall(r'<row r="\d+".*?</row>', s, re.S)}
    m = re.search(r'<c r="%s3"[^>]*><f>(.*?)</f>' % S, rows[3], re.S); master = m.group(1)
    assert all(('SUM(%s3*$%s$2)' % (c, c)) in master for c in VC), master
    FML = lambda n: re.sub(r'(?<![$A-Z])([A-Z]{1,2})3(?=\*)', lambda q: q.group(1) + str(n), master)
    w2 = {c: float(_val(rows[2], c, 2, strs) or 0) for c in VC}
    FM = {c: re.search(r'<c r="%s3"[^>]*><f>(.*?)</f>' % c, rows[3], re.S).group(1) for c in FC}                 # his formula, row 3's
    FMn = lambda c, n: re.sub(r'(?<![$A-Z])([A-Z]{1,3})3(?![\d])', lambda q: q.group(1) + str(n), FM[c])
    def cv(r, c, n):
        m = re.search(r'<c r="%s%d"[^>]*>(?:<f>.*?</f>)?<v>([^<]*)</v>' % (c, n), r, re.S)
        return None if m is None else (lambda v: float(v) if re.match(r'^-?[\d.]+(E-?\d+)?$', v) else v)(m.group(1))
    assert all(w2[L['vcol'][k]] == W[k] for k in W if k != 'E'), w2
    def explicit(r, n):
        r = re.sub(r'<c r="%s%d"([^>]*)><f[^>]*?(?:/>|>.*?</f>)' % (S, n), lambda q: '<c r="%s%d"%s><f>%s</f>' % (S, n, q.group(1), FML(n)), r, flags=re.S)
        assert len(re.findall(r'<c r="%s%d"[^>]*><f>' % (S, n), r)) == 1, n                                      # 1207: rsi-augd and his formula columns hold the others
        assert r.count('<f>') == 1 + sum(len(re.findall(r'<c r="%s%d"[^>]*><f>' % (c, n), r)) for c in [L.get('aug') or '#'] + FC), n
        return r
    def renum(r, a, b):
        r = r.replace('<row r="%d"' % a, '<row r="%d"' % b, 1)
        r = re.sub(r'<c r="([A-Z]+)%d"' % a, lambda q: '<c r="%s%d"' % (q.group(1), b), r)
        return r.replace('<f>%s</f>' % FML(a), '<f>%s</f>' % FML(b))
    #   HIS 1207 *"I've reduced the font in "marks""*: his cells keep HIS style - the one his save gives that cell (by trade and
    #   checkpoint, so it follows a moved row), else the column's own style, else 9
    colsty = {}
    for cm in re.finditer(r'<col min="(\d+)" max="(\d+)"([^>]*)/>', s):
        st_ = re.search(r'style="(\d+)"', cm.group(3))
        if st_:
            for k in range(int(cm.group(1)), min(int(cm.group(2)), 702) + 1): colsty[_cl(k)] = st_.group(1)
    hsty, hrow = {}, {}
    for n0, r0 in rows.items():
        if n0 < 3: continue
        T0 = unser(_val(r0, 'A', n0, strs)); off0 = int(float(_val(r0, 'B', n0, strs))); sd0 = (_val(r0, 'C', n0, strs) or '').strip().lower()
        cp0 = None if (sd0 == 'long' and (T0, off0) in HIS) else time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(calendar.timegm(time.strptime(T0, '%Y-%m-%d %H:%M:%S')) - max(off0, 0)))
        for c in [MKC, WP] + L['hand']:
            g = _cell(r0, c, n0); m_ = re.search(r' s="(\d+)"', g.group(0)) if g else None
            if m_: hsty[(sd0, cp0, c)] = m_.group(1)
        #   1207: HIS ROW FORMATTING (his highlighted rows: the row's s / customFormat and every cell's style, empty cells too)
        #   follows the row's trade and checkpoint, as his entries do
        hrow[(sd0, cp0)] = (''.join(re.findall(r' (?:s|customFormat)="[^"]*"', re.match(r'<row [^>]*>', r0).group(0))),
                            dict(re.findall(r'<c r="([A-Z]+)%d"(?: s="(\d+)")?' % n0, r0)))
    his, tmpl, stale = [], None, []
    for n in sorted(rows):
        if n < 3: continue
        r = explicit(rows[n], n); off = int(float(_val(r, 'B', n, strs))); T = unser(_val(r, 'A', n, strs))
        if 'long' in BY and (T, off) in HIS:
            cpT = time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(calendar.timegm(time.strptime(T, '%Y-%m-%d %H:%M:%S')) - off))
            his.append(dict(T=T, cp=cpT, xml=r, n0=n, his=True, side='long'))
        else:
            stale.append((T, off))
            if tmpl is None: tmpl = re.sub(r'<row r="%d"([^>]*?) hidden="1"' % n, r'<row r="%d"\1' % n, r); tn = n
    assert len(his) <= (len(HIS) if 'long' in BY else 0), his         # 1207: a hand row can lose its time to a walk row
    cst = re.search(r' s="(\d+)"', _cell(tmpl, 'C', tn).group(0)); cst = ' s="%s"' % cst.group(1) if cst else ''
    for c in [MKC] + L['hand']: tmpl = _put(tmpl, c, tn, None)
    recs = list(his)
    for sd, w in [(sd, w) for sd in BY for w in BY[sd]]:
        r = _put(tmpl, 'C', tn, '<c r="C%d"%s t="inlineStr"><is><t>%s</t></is></c>' % (tn, cst, sd))
        r = re.sub(r'(<c r="A%d"[^>]*><v>)[^<]*' % tn, lambda q: q.group(1) + repr(serial(w['T'])), r)
        r = re.sub(r'(<c r="B%d"[^>]*><v>)[^<]*' % tn, lambda q: q.group(1) + str(w['off']), r)
        for k in W:
            if k != 'E':
                c = L['vcol'][k]; r2 = re.sub(r'(<c r="%s%d"[^>]*><v>)[^<]*' % (c, tn), lambda q: q.group(1) + '%g' % w['v'][k], r)
                if r2 == r and _val(r, c, tn, strs) != '%g' % w['v'][k]:           # an empty cell in the template row
                    st = re.search(r' s="(\d+)"', (_cell(r, c, tn) or re.match('', '')).group(0) or ''); st = ' s="%s"' % st.group(1) if st else ''
                    r2 = _put(r, c, tn, '<c r="%s%d"%s><v>%g</v></c>' % (c, tn, st, w['v'][k]))
                r = r2
        recs.append(dict(T=w['T'], cp=w['cp'], xml=r, n0=tn, his=False, side=sd, walk_tot=sum(w['v'][k] * W[k] for k in W), rsi=w.get('rsi')))
    recs.sort(key=lambda x: (x['T'], x['cp'], not x['his'], x['side']))
    d = db()
    try:
        d.execute(DDL_HAND)
        MK = _keyed(d.execute('SELECT row_ts, trade_dir, checkpoint_ts, hand_row, mark FROM %s' % T_MARK, fetch=True), 'mark')
        WIP = _keyed(d.execute('SELECT row_ts, trade_dir, checkpoint_ts, hand_row, value FROM %s' % T_WIP, fetch=True), 'value')
        HC = {c: _keyed(d.execute('SELECT row_ts, trade_dir, checkpoint_ts, hand_row, value FROM %s WHERE col_header = %%s' % T_HAND, (L['hdr'][c],), fetch=True), 'value')
              for c in L['hand']}
    finally:
        d.disconnect()
    #   HIS 1207 *"for the ~duplicates, retain the highest summed vote data"*: per (time, trade) one row - the higher summed vote
    #   (the sheet's: voters x row 2, rules WIP in); a tie keeps the earlier checkpoint's row (MINE, rule #4's precedent)
    import sys as _s
    if '/home/joe/thecodes/docs/fdm3' not in _s.path: _s.path.insert(0, '/home/joe/thecodes/docs/fdm3')
    import fdm3_walk_knobs as WK
    numv = lambda v: float(v) if v not in (None, '') and re.match(r'^-?[\d.]+(E-?\d+)?$', v) else 0.0
    def pretot(x):
        t = sum(numv(_val(x['xml'], c, x['n0'], strs)) * w2[c] for c in VC if c != WP)
        e = _find2(WIP, x, x['side']); return t + (numv(e[1]) if e else 0.0) * w2[WP]
    dropped = []
    if WK.SAME_TIME_KEEP_HIGHEST:
        grp = {}
        for x in recs: grp.setdefault((x['T'], x['side']), []).append(x)
        keep = set()
        for xs in grp.values():
            for x in xs: x['pre'] = pretot(x); x['off'] = int(float(_val(x['xml'], 'B', x['n0'], strs)))
            best = sorted(xs, key=lambda x: (-x['pre'], x['cp'], not x['his']))[0]
            keep.add(id(best))
            dropped += [dict(T=x['T'], side=x['side'], cp=x['cp'], off=x['off'], vote=x['pre'], his=x['his'],
                             kept_cp=best['cp'], kept_off=best['off'], kept_vote=best['pre'], kept_his=best['his']) for x in xs if x is not best]
        recs = [x for x in recs if id(x) in keep]
    mine = lambda K: {k for k in K[2] if k[1] in BY}
    fm = re.search(r'<autoFilter[^>]*>\s*<filterColumn colId="%d"><customFilters><customFilter operator="greaterThan" val="(-?[\d.]+)"/>' % (_ci(S) - 1), s)
    crit = float(fm.group(1)) if fm else None
    AG = L.get('aug'); augs = []
    wr = {c: float(_val(rows[2], c, 2, strs) or 0) for c in L.get('rcol', {}).values()}
    if AG: assert all(wr[L['rcol'][k]] == RW[k] for k in RW), wr
    out = {1: rows[1], 2: rows[2]}; placed = {MKC: set(), WP: set(), **{c: set() for c in L['hand']}}; nh = 0; tots = []
    for i, x in enumerate(recs):
        n = 3 + i; r = renum(x['xml'], x['n0'], n)
        for c, K in [(MKC, MK), (WP, WIP)] + [(c, HC[c]) for c in L['hand']]:
            e = _find2(K, x, x['side'])
            if e: placed[c].add(e[0]); v = e[1]
            else: v = None
            old = _cell(r, c, n); st = re.search(r' s="(\d+)"', old.group(0)) if old else None
            if st: st = ' s="%s"' % st.group(1)
            else:
                h = hsty.get((x['side'], None if x['his'] else x['cp'], c)) or (colsty.get(c) if c != WP else None)
                st = ' s="%s"' % h if h else (' s="9"' if c != WP else '')
            if c == WP or v is not None or old is not None: r = _put(r, c, n, _txt(c, n, st, v) if (v is not None or c == WP) else None)
        num = lambda c: (lambda v: float(v) if v not in (None, '') and re.match(r'^-?[\d.]+(E-?\d+)?$', v) else 0.0)(_val(r, c, n, strs))
        tot = sum(num(c) * w2[c] for c in VC)
        if not x['his'] and _find2(WIP, x, x['side']) is None: assert abs(tot - x['walk_tot']) < 1e-9, (x['T'], tot, x['walk_tot'])
        r = re.sub(r'(<c r="%s%d"[^>]*><f>.*?</f>)(?:<v>[^<]*</v>)?' % (S, n), lambda q: q.group(1) + '<v>%s</v>' % ('%.10g' % tot), r, flags=re.S)
        if AG:                                                    # HIS 1207 the rsi aligned columns and rsi-augd sum vote
            rv = x.get('rsi') if not x['his'] else (rsi_hand or {}).get((x['T'], x['side']))
            assert rv is not None, ('no rsi values', x['T'], x['side'])
            for k2, c2 in L['rcol'].items(): r = _put(r, c2, n, '<c r="%s%d" s="9"><v>%d</v></c>' % (c2, n, rv[k2]))
            aug = tot + sum(rv[k2] * wr[c2] for k2, c2 in L['rcol'].items()); augs.append(aug)
            r = _put(r, AG, n, '<c r="%s%d" s="9"><f>%s%d%s</f><v>%s</v></c>' % (AG, n, S, n, ''.join('+SUM(%s%d*$%s$2)' % (c2, n, c2) for c2 in sorted(L['rcol'].values(), key=_ci)), '%.10g' % aug))
        for k2, c2 in L['icol'].items():                          # HIS 1207 the stall counts, every row (his hand row too)
            iv = (info or {}).get((x['T'], x['side'])); assert iv is not None, ('no stall counts', x['T'], x['side'])
            r = _put(r, c2, n, _txt(c2, n, ' s="9"', iv[k2]) if isinstance(iv[k2], str) else '<c r="%s%d" s="9"><v>%d</v></c>' % (c2, n, iv[k2]))
        for c in FC:                                              # his formula, this row's; cached value for the one shape he uses
            f = FMn(c, n); old = _cell(r, c, n); st = re.search(r' s="(\d+)"', old.group(0)) if old else None
            q = re.match(r'^IF\(([A-Z]+)%d=([A-Z]+)%d,"([^"]*)","([^"]*)"\)$' % (n, n), f)
            assert q, ('a formula shape I do not evaluate', c, f)
            a, b = cv(r, q.group(1), n), cv(r, q.group(2), n); assert a is not None and b is not None, (c, n, a, b)
            r = _put(r, c, n, '<c r="%s%d"%s t="str"><f>%s</f><v>%s</v></c>' % (c, n, ' s="%s"' % st.group(1) if st else '', escape(f), escape(q.group(3) if a == b else q.group(4))))
        hr = None if x['his'] else hrow.get((x['side'], x['cp']))
        if hr:
            hd, cst = hr
            for c, sv in cst.items():
                g = re.search(r'<c r="%s%d"[^>]*?(?:/>|>.*?</c>)' % (c, n), r, re.S)
                if g:
                    o = re.match(r'<c [^>]*?/?>', g.group(0)).group(0); o2 = re.sub(r' s="\d+"', '', o)
                    o2 = o2.replace('<c r="%s%d"' % (c, n), '<c r="%s%d"%s' % (c, n, ' s="%s"' % sv if sv else ''), 1)
                    r = r[:g.start()] + o2 + g.group(0)[len(o):] + r[g.end():]
                else: r = _put(r, c, n, '<c r="%s%d"%s/>' % (c, n, ' s="%s"' % sv if sv else ''))
            r = re.sub(r'^(<row r="%d")([^>]*)>' % n, lambda q: q.group(1) + re.sub(r' (?:s|customFormat)="[^"]*"', '', q.group(2)) + hd + '>', r, count=1)
        r = re.sub(r'(<row r="%d"[^>]*?) hidden="1"' % n, r'\1', r)
        if crit is not None and not tot > crit: r = r.replace('<row r="%d"' % n, '<row r="%d" hidden="1"' % n, 1); nh += 1
        out[n] = r; tots.append((x['T'], tot))
    last = 2 + len(recs)
    s = s.replace(re.search(r'<sheetData>.*</sheetData>', s, re.S).group(0), '<sheetData>' + ''.join(out[n] for n in sorted(out)) + '</sheetData>')
    s = re.sub(r'<dimension ref="A1:([A-Z]+)\d+"', lambda q: '<dimension ref="A1:%s%d"' % (q.group(1), last), s)
    s, k_ = re.subn(r'<autoFilter ref="A1:([A-Z]+)\d+"', lambda q: '<autoFilter ref="A1:%s%d"' % (q.group(1), last), s); assert k_ == 1   # 1208: the filter's own end column
    F[part] = s.encode()
    wb = F['xl/workbook.xml'].decode()
    dn = re.compile(r'(<definedName name="_xlnm._FilterDatabase" localSheetId="%d" hidden="1">\'%s\'!\$A\$1:\$[A-Z]+\$)\d+' % (pos, re.escape(name)))
    assert len(dn.findall(wb)) == 1, (name, pos); F['xl/workbook.xml'] = dn.sub(lambda q: q.group(1) + str(last), wb).encode()
    cc = F['xl/calcChain.xml'].decode(); keep, cur = [], None
    for e in re.findall(r'<c [^>]*/>', cc):
        im = re.search(r' i="(\d+)"', e); cur = int(im.group(1)) if im else cur
        if cur != sid: keep.append(re.sub(r' l="1"', '', e) if ' i="' in e else e.replace('/>', ' i="%d"/>' % cur))
    keep += ['<c r="%s%d" i="%d"/>' % (S, n, sid) for n in range(3, last + 1)]
    if AG: keep += ['<c r="%s%d" i="%d"/>' % (AG, n, sid) for n in range(3, last + 1)]
    for c in FC: keep += ['<c r="%s%d" i="%d"/>' % (c, n, sid) for n in range(3, last + 1)]
    F['xl/calcChain.xml'] = re.sub(r'(<calcChain[^>]*>).*(</calcChain>)', lambda q: q.group(1) + ''.join(keep) + q.group(2), cc, flags=re.S).encode()
    _write(dst, F, names)
    unpl = {c: sorted(mine(K) - placed[c]) for c, K in [(MKC, MK), (WP, WIP)] + [(c, HC[c]) for c in L['hand']]}
    return dict(rows=len(recs), last=last, hidden=nh, dropped=dropped, augs=augs, layout=dict(sum=S, wip=WP, hand=L['hand'], last=L['last'], mark=MKC, fcols=FC),
                stored={c: len(mine(K)) for c, K in [(MKC, MK), (WP, WIP)] + [(c, HC[c]) for c in L['hand']]},
                placed={c: len(v) for c, v in placed.items()}, unplaced=unpl, tots=tots)


def harvest2(src, name='the walk', side='long', write=True):
    """harvest, by header: D, every hand column and rules WIP of sheet `name` into their tables; a blank cell clears."""
    zin, F, order = _read(src); part, sid, pos = sheet_part(F, name); strs = _strs(F); s = F[part].decode(); L = layout(s, strs)
    got = []
    for n, row in re.findall(r'<row r="(\d+)"(.*?)</row>', s, re.S):
        n = int(n)
        if n < 3: continue
        row = '<row r="%d"%s' % (n, row)
        sides = (side,) if isinstance(side, str) else tuple(side)
        T = unser(_val(row, 'A', n, strs)); dr = (_val(row, 'C', n, strs) or sides[0]).strip().lower(); assert dr in sides, (n, dr, sides)
        off = int(float(_val(row, 'B', n, strs)))
        cp = None if (dr == 'long' and (T, off) in HIS) else time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(calendar.timegm(time.strptime(T, '%Y-%m-%d %H:%M:%S')) - max(off, 0)))
        got.append(dict(T=T, dr=dr, n=n, cp=cp, cells={c: _unesc((_val(row, c, n, strs) or '').strip()) for c in [L['mark'], L['wip']] + L['hand']}))   # 1207: stored as typed, not as XML
    if not write: return got, L
    d = db(); tag = '%s [%s]' % (src.split('/')[-1], name)
    #   1207 KEY: (row time, side[, header], checkpoint, hand_row) - since his 1207 120 s offset two walk rows of one side can
    #   print on one time (a checkpoint at +120 and the next at its own time), so the row time alone no longer names a row.
    #   A hand row keeps hand_row 1 with its own time in checkpoint_ts.
    try:
        d.execute(DDL_WIP); d.execute(DDL_HAND)
        for g in got:
            T, dr, n, cp = g['T'], g['dr'], g['n'], g['cp']
            hr = 1 if cp is None else 0; ck = T if cp is None else cp
            for c, v in g['cells'].items():
                if c == L['mark']: tbl, col, extra, ek = T_MARK, 'mark', '', ()
                elif c == L['wip']: tbl, col, extra, ek = T_WIP, 'value', '', ()
                else: tbl, col, extra, ek = T_HAND, 'value', ' AND col_header = %s', (L['hdr'][c],)
                if not hr: d.execute('DELETE FROM %s WHERE checkpoint_ts = %%s AND trade_dir = %%s AND hand_row = 0 AND row_ts <> %%s%s' % (tbl, extra), (cp, dr, T) + ek)
                if v:
                    if tbl == T_HAND:
                        d.execute('INSERT INTO %s (row_ts, trade_dir, col_header, checkpoint_ts, hand_row, value, first_seen_row, read_from) VALUES (%%s,%%s,%%s,%%s,%%s,%%s,%%s,%%s) '
                                  'ON DUPLICATE KEY UPDATE value = VALUES(value), read_from = VALUES(read_from)' % tbl, (T, dr, L['hdr'][c], ck, hr, v, n, tag))
                    else:
                        d.execute('INSERT INTO %s (row_ts, trade_dir, checkpoint_ts, hand_row, %s, first_seen_row, read_from) VALUES (%%s,%%s,%%s,%%s,%%s,%%s,%%s) '
                                  'ON DUPLICATE KEY UPDATE %s = VALUES(%s), read_from = VALUES(read_from)' % (tbl, col, col, col), (T, dr, ck, hr, v, n, tag))
                else: d.execute('DELETE FROM %s WHERE row_ts = %%s AND trade_dir = %%s AND checkpoint_ts = %%s AND hand_row = %%s%s' % (tbl, extra), (T, dr, ck, hr) + ek)
    finally:
        d.disconnect()
    return got, L


# ---------------------------------------------------------------------------------------------------------------------
#   HIS 1207 *"move the "htf lo: divpm r diff " column to the left of ""htf lo: last 1r diff ws20-29""* and *"add 5 new
#   columns to the left of summed vote"*: rsi-augd sum vote, htf-lo rsi aligned, geq30 rsi aligned, ltf-lo rsi aligned,
#   ltf-hi rsi aligned - *"the weight on col2-5 is 2"*, *"'rsi-augd sum vote' prints the sum of col2-5 + 'summed vote'"*
#   (MINE: col2-5 times their row-2 weight, as the summed vote sums its voters; row 2 of rsi-augd prints 999, as summed vote's does)
RNAME = dict(RHL='htf-lo rsi aligned', RG='geq30 rsi aligned', RLL='ltf-lo rsi aligned', RLH='ltf-hi rsi aligned')
RW = dict(RHL=2, RG=2, RLL=2, RLH=2)
AUGD = 'rsi-augd sum vote'
_ci2 = lambda c: sum((ord(ch) - 64) * 26 ** i for i, ch in enumerate(reversed(c)))
def _cl(k):
    s = ''
    while k: k, r = divmod(k - 1, 26); s = chr(65 + r) + s
    return s
_REF = re.compile(r'(?<![A-Za-z_\d])(\$?)([A-Z]{1,3})(\$?)(\d+)(?![\d(A-Za-z_])')


def restructure_1207(src, dst, name='the walk'):
    """his 1207 column change on sheet `name`, once: 5 new columns at H (left of summed vote), htf lo divpm moved to the left
    of htf lo last 1r. Every cell, formula, width, conditional format, filter and name moves with its column."""
    zin, F, order = _read(src); names = [i.filename for i in order]
    part, sid, pos = sheet_part(F, name); strs = _strs(F); s = F[part].decode(); L0 = layout(s, strs)
    H0 = {v: k for k, v in L0['hdr'].items()}
    assert L0['sum'] == 'H' and H0['htf lo: divpm r diff ws20-29'] == 'I' and H0['htf lo: last 1r diff ws20-29'] == 'M', 'not the 18:28 layout'
    assert AUGD not in H0
    mp = lambda k: k if k <= 7 else 13 if k == 8 else 17 if k == 9 else k + 4 if k <= 12 else k + 5
    assert len({mp(k) for k in range(1, 200)}) == 199 and not ({mp(k) for k in range(1, 200)} & set(range(8, 13)))
    col = lambda c: _cl(mp(_ci2(c)))
    ref = lambda t: _REF.sub(lambda q: q.group(1) + col(q.group(2)) + q.group(3) + q.group(4), t)
    s = _unshare(s, 'H')
    assert '<f t="shared"' not in s and '<mergeCell' not in s and '<hyperlink' not in s and '<dataValidation' not in s
    def row_fix(m):
        head, body = m.group(1), m.group(2); n = int(re.search(r' r="(\d+)"', head).group(1))
        head = re.sub(r' spans="[^"]*"', '', head)
        cells = []
        for c in re.finditer(r'<c r="([A-Z]+)(\d+)"((?:[^>/]|/(?!>))*)(/>|>(.*?)</c>)', body, re.S):
            assert int(c.group(2)) == n
            nc = col(c.group(1)); inner = c.group(5)
            if inner is not None:
                inner = re.sub(r'(<f[^>]*>)(.*?)(</f>)', lambda f: f.group(1) + ref(f.group(2)) + f.group(3), inner, flags=re.S)
                cx = '<c r="%s%d"%s>%s</c>' % (nc, n, c.group(3), inner)
            else: cx = '<c r="%s%d"%s/>' % (nc, n, c.group(3))
            cells.append((_ci2(nc), cx))
        assert len(cells) == len(re.findall(r'<c r="', body)), n
        if n == 1:
            st = re.search(r'<c r="M1"( s="\d+")', body).group(1)
            for k, h in zip(range(8, 13), [AUGD] + [RNAME[x] for x in ('RHL', 'RG', 'RLL', 'RLH')]):
                cells.append((k, '<c r="%s1"%s t="inlineStr"><is><t>%s</t></is></c>' % (_cl(k), st, escape(h))))
        if n == 2:
            st8 = re.search(r'<c r="H2"( s="\d+")?', body); st8 = st8.group(1) or '' if st8 else ''
            st = re.search(r'<c r="M2"( s="\d+")?', body); st = st.group(1) or '' if st else ''
            cells.append((8, '<c r="H2"%s><v>999</v></c>' % st8))
            cells += [(k, '<c r="%s2"%s><v>%d</v></c>' % (_cl(k), st, RW[x])) for k, x in zip(range(9, 13), ('RHL', 'RG', 'RLL', 'RLH'))]
        cells.sort(key=lambda x: x[0])
        return head + ''.join(c for _, c in cells) + '</row>'
    s = re.sub(r'(<row [^>]*>)(.*?)</row>', row_fix, s, flags=re.S)
    cols = re.search(r'<cols>(.*?)</cols>', s, re.S); out = []
    for c in re.finditer(r'<col min="(\d+)" max="(\d+)"([^>]*)/>', cols.group(1)):
        a, b, rest = int(c.group(1)), int(c.group(2)), c.group(3)
        if b >= 16384: out.append((mp(a), '<col min="%d" max="%d"%s/>' % (mp(a), b, rest))); continue
        out += [(mp(k), '<col min="%d" max="%d"%s/>' % (mp(k), mp(k), rest)) for k in range(a, b + 1)]
    sumc = re.search(r'<col min="13" max="13"([^>]*)/>', ''.join(x for _, x in out))       # old H, summed vote: rsi-augd's width
    newc = re.search(r'<col min="18" max="18"([^>]*)/>', ''.join(x for _, x in out))       # old M, a voter: the rsi columns'
    out += [(8, '<col min="8" max="8"%s/>' % sumc.group(1))] + [(k, '<col min="%d" max="%d"%s/>' % (k, k, newc.group(1))) for k in range(9, 13)]
    out.sort(key=lambda x: x[0]); s = s.replace(cols.group(0), '<cols>' + ''.join(x for _, x in out) + '</cols>')
    s = re.sub(r'(<conditionalFormatting[^>]*sqref=")([^"]+)(")', lambda q: q.group(1) + ref(q.group(2)) + q.group(3), s)
    s = re.sub(r'(<cfRule.*?</cfRule>)', lambda q: re.sub(r'(<formula>)(.*?)(</formula>)', lambda f: f.group(1) + ref(f.group(2)) + f.group(3), q.group(1)), s, flags=re.S)
    for tag in ('dimension', 'autoFilter'):
        s = re.sub(r'(<%s ref=")([^"]+)(")' % tag, lambda q: q.group(1) + ref(q.group(2)) + q.group(3), s)
    assert '<filterColumn' not in s
    s = re.sub(r'(<selection [^>]*?activeCell=")([^"]+)("[^>]*?sqref=")([^"]+)(")', lambda q: q.group(1) + ref(q.group(2)) + q.group(3) + ref(q.group(4)) + q.group(5), s)
    F[part] = s.encode()
    wb = F['xl/workbook.xml'].decode()
    wb = re.sub(r"(<definedName [^>]*localSheetId=\"%d\"[^>]*>'%s'!)([^<]+)" % (pos, re.escape(name)), lambda q: q.group(1) + ref(q.group(2)), wb)
    F['xl/workbook.xml'] = wb.encode()
    cc = F['xl/calcChain.xml'].decode(); cur = [None]
    def ccfix(q):
        e = q.group(0); im = re.search(r' i="(\d+)"', e)
        if im: cur[0] = int(im.group(1))
        return re.sub(r' r="([A-Z]+\d+)"', lambda r: ' r="%s"' % ref(r.group(1)), e) if cur[0] == sid else e
    F['xl/calcChain.xml'] = re.sub(r'<c [^>]*/>', ccfix, cc).encode()
    _write(dst, F, names)
    return dict(part=part, sid=sid)


def move_cols(src, dst, mp, name='the walk'):
    """a column permutation on sheet `name`: mp = {old letter: new letter} for the columns that move (a permutation of
    themselves); every cell, formula, width, conditional format, filter, name and calc-chain entry moves with its column.
    HIS 1207 *"move 'summed vote' to the left of 'rsi-augd sum vote'"* is the first user."""
    zin, F, order = _read(src); names = [i.filename for i in order]
    part, sid, pos = sheet_part(F, name); s = F[part].decode()
    M_ = {_ci2(a): _ci2(b) for a, b in mp.items()}; assert sorted(M_) == sorted(M_.values()), 'not a permutation'
    f = lambda k: M_.get(k, k); col = lambda c: _cl(f(_ci2(c)))
    ref = lambda t: _REF.sub(lambda q: q.group(1) + col(q.group(2)) + q.group(3) + q.group(4), t)
    for c in list(set(re.findall(r'<c r="([A-Z]+)\d+"[^>]*><f t="shared"', s))): s = _unshare(s, c)
    assert '<f t="shared"' not in s and '<mergeCell' not in s and '<hyperlink' not in s and '<dataValidation' not in s and '<filterColumn' not in s
    def row_fix(m):
        head, body = m.group(1), m.group(2); n = int(re.search(r' r="(\d+)"', head).group(1)); cells = []
        head = re.sub(r' spans="[^"]*"', '', head)
        for c in re.finditer(r'<c r="([A-Z]+)(\d+)"((?:[^>/]|/(?!>))*)(/>|>(.*?)</c>)', body, re.S):
            nc = col(c.group(1)); inner = c.group(5)
            if inner is not None:
                inner = re.sub(r'(<f[^>]*>)(.*?)(</f>)', lambda g: g.group(1) + ref(g.group(2)) + g.group(3), inner, flags=re.S)
                cells.append((_ci2(nc), '<c r="%s%d"%s>%s</c>' % (nc, n, c.group(3), inner)))
            else: cells.append((_ci2(nc), '<c r="%s%d"%s/>' % (nc, n, c.group(3))))
        assert len(cells) == len(re.findall(r'<c r="', body)), n
        return head + ''.join(c for _, c in sorted(cells)) + '</row>'
    s = re.sub(r'(<row [^>]*>)(.*?)</row>', row_fix, s, flags=re.S)
    cols = re.search(r'<cols>(.*?)</cols>', s, re.S); out = []
    for c in re.finditer(r'<col min="(\d+)" max="(\d+)"([^>]*)/>', cols.group(1)):
        a, b, rest = int(c.group(1)), int(c.group(2)), c.group(3)
        if b >= 16384: assert all(k < a for k in M_); out.append((a, c.group(0))); continue
        out += [(f(k), '<col min="%d" max="%d"%s/>' % (f(k), f(k), rest)) for k in range(a, b + 1)]
    out.sort(key=lambda x: x[0]); s = s.replace(cols.group(0), '<cols>' + ''.join(x for _, x in out) + '</cols>')
    s = re.sub(r'(<conditionalFormatting[^>]*sqref=")([^"]+)(")', lambda q: q.group(1) + ref(q.group(2)) + q.group(3), s)
    s = re.sub(r'(<cfRule.*?</cfRule>)', lambda q: re.sub(r'(<formula>)(.*?)(</formula>)', lambda g: g.group(1) + ref(g.group(2)) + g.group(3), q.group(1)), s, flags=re.S)
    s = re.sub(r'(<selection [^>]*?activeCell=")([^"]+)("[^>]*?sqref=")([^"]+)(")', lambda q: q.group(1) + ref(q.group(2)) + q.group(3) + ref(q.group(4)) + q.group(5), s)
    F[part] = s.encode()
    cc = F['xl/calcChain.xml'].decode(); cur = [None]
    def ccfix(q):
        e = q.group(0); im = re.search(r' i="(\d+)"', e)
        if im: cur[0] = int(im.group(1))
        return re.sub(r' r="([A-Z]+\d+)"', lambda r: ' r="%s"' % ref(r.group(1)), e) if cur[0] == sid else e
    F['xl/calcChain.xml'] = re.sub(r'<c [^>]*/>', ccfix, cc).encode()
    _write(dst, F, names)


INFO = {'SH': 'htf stalls', 'SL': 'ltf(hband) stalls', 'DP': 'dp-honor-htf-1r-rev'}   # HIS 1208 *"add a column to the left of the timestamp to show if a row  was created by this mech"*           # HIS 1207 *"one will count the htf stalls, and the other will count the ltf(hband) stalls"*


def append_voter_col(src, dst, header, weight, hand=None, name='the walk'):
    """HIS 1207 'mixed-geq30 + hband-r-rev': a new voter column right of the sheet's last column - row 1 `header` (the last
    header's style), row 2 `weight` (the last row-2 style), every data row 0 or hand[row time] on his hand rows (the last
    column's style), and the summed vote formula gets +SUM(new{n}*$new$2). Widths, dimension, filter and its name grow one
    column. move_cols then puts it where it belongs."""
    zin, F, order = _read(src); names = [i.filename for i in order]
    part, sid, pos = sheet_part(F, name); strs = _strs(F); s = F[part].decode(); L = layout(s, strs)
    S = L['sum']; s = _unshare(s, S); lastc = max(L['hdr'], key=_ci); new = _cl(_ci(lastc) + 1)
    assert not re.search(r'<c r="%s\d+"(?![^>]*/>)' % new, s), 'a filled cell right of the last header'          # his formatted empty cells may sit there
    def row_fix(m):
        r = m.group(0); n = int(m.group(1)); g = _cell(r, lastc, n)
        st = re.search(r' s="(\d+)"', g.group(0)) if g else None; st = ' s="%s"' % st.group(1) if st else ''
        if n == 1: cx = '<c r="%s1"%s t="inlineStr"><is><t>%s</t></is></c>' % (new, st, escape(header))
        elif n == 2: cx = '<c r="%s2"%s><v>%g</v></c>' % (new, st, weight) if weight is not None else '<c r="%s2"%s/>' % (new, st)
        elif weight is None: cx = '<c r="%s%d"%s/>' % (new, n, st)          # 1207: an info column - not a voter, no summed vote term, build2 fills it
        else:
            cx = '<c r="%s%d"%s><v>%g</v></c>' % (new, n, st, (hand or {}).get(unser(_val(r, 'A', n, strs)), 0))
            f = re.search(r'<c r="%s%d"[^>]*><f>(.*?)</f>' % (S, n), r, re.S); assert f, n
            term = 'SUM(%s%d*$%s$2)' % (new, n, new); have = f.group(1).count(term); assert have <= 1, n
            if not have:                                           # 1207 19:08: his formula already held a term for the empty column right of the last
                r = r[:f.end(1)] + '+' + term + r[f.end(1):]
        return _put(r, new, n, cx)
    s = re.sub(r'<row r="(\d+)".*?</row>', row_fix, s, flags=re.S)
    k0 = _ci(lastc); cm = [c for c in re.finditer(r'<col min="(\d+)" max="(\d+)"([^>]*)/>', s) if int(c.group(1)) <= k0 <= int(c.group(2))]
    assert len(cm) == 1; c = cm[0]
    if int(c.group(2)) == k0:
        nx = re.match(r'<col min="(\d+)" max="(\d+)"([^>]*)/>', s[c.end():])
        rest = s[c.end():]
        if nx and int(nx.group(1)) == k0 + 1:                    # the next width range starts on the new column: it starts one later
            assert int(nx.group(2)) > k0 + 1; rest = '<col min="%d" max="%s"%s/>' % (k0 + 2, nx.group(2), nx.group(3)) + rest[nx.end():]
        s = s[:c.end()] + '<col min="%d" max="%d"%s/>' % (k0 + 1, k0 + 1, c.group(3)) + rest
    s = re.sub(r'<dimension ref="A1:%s(\d+)"' % lastc, lambda q: '<dimension ref="A1:%s%s"' % (new, q.group(1)), s)
    s, k = re.subn(r'<autoFilter ref="A1:%s(\d+)"' % lastc, lambda q: '<autoFilter ref="A1:%s%s"' % (new, q.group(1)), s); assert k == 1
    F[part] = s.encode()
    wb = F['xl/workbook.xml'].decode()
    dn = re.compile(r'(<definedName name="_xlnm._FilterDatabase" localSheetId="%d" hidden="1">\'%s\'!\$A\$1:\$)%s(\$\d+)' % (pos, re.escape(name), lastc))
    assert len(dn.findall(wb)) == 1; F['xl/workbook.xml'] = dn.sub(lambda q: q.group(1) + new + q.group(2), wb).encode()
    _write(dst, F, names)
    return new


def front_col(src, dst, front=True, header=None, name='the walk'):
    """HIS 1208 the 'dp-honor-htf-1r-rev' column LEFT of the timestamp. front True: the sheet's LAST column (headed `header`)
    moves to A, every other column one right; front False: column A (headed `header`) moves to the end, every other one left -
    so build2, which reads time / offset / trade dir in A / B / C, runs between the two. move_cols carries every cell,
    formula, width, conditional format and calc-chain entry. -> the moved column's header."""
    zin, F, order = _read(src); part, sid, pos = sheet_part(F, name); s = F[part].decode(); strs = _strs(F)
    r1 = re.search(r'<row r="1".*?</row>', s, re.S).group(0)
    hdr = {c: _norm(_val(r1, c, 1, strs)) for c in re.findall(r'<c r="([A-Z]+)1"', r1) if _norm(_val(r1, c, 1, strs))}
    N = max(_ci(c) for c in hdr)
    if front:
        assert hdr[_cl(N)] == _norm(header), (hdr[_cl(N)], header)
        mp = {_cl(N): 'A'}; mp.update({_cl(k): _cl(k + 1) for k in range(1, N)})
    else:
        assert hdr['A'] == _norm(header), (hdr['A'], header)
        mp = {'A': _cl(N)}; mp.update({_cl(k): _cl(k - 1) for k in range(2, N + 1)})
    move_cols(src, dst, mp, name)
    return header
