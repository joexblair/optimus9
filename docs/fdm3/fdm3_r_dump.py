"""The r values of ws3, ws5, ws10, ws15, ws20, ws30, ws45, ws60, ws90, ws120 and ws240 at fixed intervals, into two DB
tables - HIS 1128.

HIS WORDS: *"dump the r values at 3 minute intervals into a db table, for ws20,30,45,60, between 09-03 and 10-04"* /
*"create a duplicate table that fires on 8 minute intervals"*.

HIS ANSWERS 1128:
    the config   *"6,6,9 (the fdm3 pages)"* - K 6, RSI 6, stoch 9, the r 8793 and 8796 show (fdm3 knob ORACLE_R_CFG)
    the read     *"8796's grey r line"* - HIS 1128 *"htf-oracle prints different values.  I need the report to match
                 htf-oracle. eg 10-01 0142 should read 73.6,73.9,66.9,40.2"*: a mark carries the value 8796 prints on the
                 row LABELLED with that minute - the emerging r at that row's own last 30 s seam bar, mark + 55 s (the
                 01:42 row reads 01:42:55, printed at 01:43:00). My first dump read mark - 5 s, one row early. The value
                 is stored unrounded; the page prints it at 1 dp
    the window   *"Up to 10-04 00:00"* - 2026-09-03 00:00:00 to 2026-10-04 00:00:00, both marks included; HIS 1129
                 *"Extend to 10-04 23:57"*: to the last mark the tape can print (its print bar, mark + 60 s, on the tape,
                 which ends 10-04 23:59:55) - 23:58 on the 1-minute table, 23:57 on the 3-minute, 23:52 on the 8-minute
    the 1 min    HIS 1129 *"3 minute and 1 minute"* (the tables his 10 agents read): fdm3_r_1min, the same columns
    the 3 min    HIS 1201 *"add 08-20 to 09-02 (fuill days) to fdm3_r_3min db table"*: fdm3_r_3min starts 2026-08-20
                 00:00:00, so it runs 08-20 00:00 .. 10-04 23:57; the 1- and 8-minute tables keep 09-03 00:00

THE TABLES (pk_optimizer, names MINE): fdm3_r_3min and fdm3_r_8min, one row per mark, the four r values its columns.
HIS 1128 *"add a date column in mm-dd format"*: `date`, the mark's UTC date, the first column (MINE, the place).
The key is the mark with the config and the read (his knobs-in-the-key rule), so a re-run at another config or read adds
rows beside these instead of overwriting them; a re-run at the same ones replaces its own rows.

THE CHECK: each value rounded to 1 dp must equal the grey r line 8796 serves on the row labelled with the mark.

usage: fdm3_r_dump.py [table ...]      write the tables (all three, or the ones named) and print the check. Before a
       write, every row the table already holds for the window must equal the value computed now, or it refuses - so a
       re-run that would CHANGE a stored row stops instead
"""
import datetime as dt
import io
import json
import os
import sys
import urllib.request

import numpy as np

V4 = '/home/joe/thecodes/docs/octo-freedom/1022_v4'
for _p in ('/home/joe/thecodes', V4, os.path.dirname(os.path.abspath(__file__)),
           '/home/joe/thecodes/docs/octo-freedom/1109_towards_away'):
    if _p not in sys.path:
        sys.path.insert(0, _p)

TFS = (3, 5, 10, 15, 20, 30, 45, 60, 90, 120, 240)   # HIS 1128 *"for ws20,30,45,60"*, *"add ws15 and ws5"*, *"add
#                                                  ws10,90,120,240"*, HIS 1129 *"add ws3r"* - the columns in TF order (MINE)
START, END = '2026-09-03 00:00:00', '2026-10-04 23:58:00'   # HIS 1128 / HIS 1129 the end of the tape, both included
START_3MIN = '2026-08-20 00:00:00'               # HIS 1201 *"add 08-20 to 09-02 (fuill days) to fdm3_r_3min"*
TABLES = {'fdm3_r_1min': (1, START), 'fdm3_r_3min': (3, START_3MIN), 'fdm3_r_8min': (8, START)}   # table -> (minutes, first mark)
READ = 'closed_prev_30s'                         # 8796's grey r line, the b9's read
READ_AFTER_S = 55                                # HIS 1128: the row labelled at the mark reads mark + 55 s
SEAM_S = 30
PAGE = 8796                                      # the page the check reads - ws20 to ws240
PAGE_LO = 8793                                   # HIS 1128 ws3 / ws5 / ws10 / ws15 are not on 8796: fdm3-oracle's 30 s rows, where the
#                                                  same mark + 55 s read prints on the row labelled mark + 30 s (MINE, the read
#                                                  kept one per row)


def ms(s):
    return int(dt.datetime.strptime(s, '%Y-%m-%d %H:%M:%S').replace(tzinfo=dt.timezone.utc).timestamp() * 1000)


def utc(m):
    return dt.datetime.fromtimestamp(int(m) / 1000, dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')


def main():
    _e = sys.stderr; sys.stderr = io.StringIO()
    try:
        import ln
        import v4_closed_prev as CP
        import fdm3_knobs as FK
        import fdm3_r_cache as RC
        import fdm3_htf_lines as HL
        from optimus9.config import get_db_config
        from optimus9 import DatabaseManager
    finally:
        sys.stderr = _e
    cfg = str(FK.ORACLE_R_CFG)
    assert cfg == '6,6,9', ('his answer was 6,6,9', cfg)
    RC.use(cfg)                                  # ws3r, ws5r, ws10r, ws15r, ws20r, ws30r
    HL.use(cfg)                                  # ws45r, ws60r, ws90r, ws120r, ws240r
    ts = np.asarray(ln.ts, np.int64)
    val = {t: np.asarray(CP.series(np.asarray(ln.line('ws%dr' % t), float), SEAM_S), float) for t in TFS}
    db = DatabaseManager(**get_db_config()); db.connect()
    pages = {p: json.load(urllib.request.urlopen('http://127.0.0.1:%d/meta' % p)) for p in (PAGE, PAGE_LO)}
    try:
        only = set(sys.argv[1:])
        assert only <= set(TABLES), ('unknown table', only - set(TABLES))
        for table, (every, start) in TABLES.items():
            if only and table not in only:
                continue
            marks = np.arange(ms(start), ms(END) + 1, every * 60000, dtype=np.int64)
            #   the row labelled at the mark prints at mark + 60 s, where closed-prev 30 s shows the mark + 55 s value
            k = np.searchsorted(ts, marks + 60000)
            assert (ts[k] == marks + 60000).all(), 'a print bar is not a bar on the tape'
            v = {t: val[t][k] for t in TFS}
            assert all(np.isfinite(v[t]).all() for t in TFS), 'an r value is missing at a mark'
            db.execute("""CREATE TABLE IF NOT EXISTS %s (
                `date` CHAR(5) NOT NULL DEFAULT '' COMMENT 'the mark''s UTC date, mm-dd',
                ts_ms BIGINT NOT NULL COMMENT 'the mark, UTC ms',
                ts_utc DATETIME NOT NULL COMMENT 'the mark, UTC',
                read_utc DATETIME NOT NULL COMMENT 'the 5 s bar the value is read at: mark + 55 s, as htf-oracle row labelled at the mark',
                r_cfg VARCHAR(16) NOT NULL COMMENT 'k len, rsi len, stoch range',
                r_read VARCHAR(32) NOT NULL COMMENT 'closed_prev_30s = 8796 grey r line (the b9 read)',
                %s,
                PRIMARY KEY (ts_ms, r_cfg, r_read)
            ) COMMENT 'HIS 1128: r of ws%s every %d minutes, docs/fdm3/fdm3_r_dump.py'"""
                       % (table, ', '.join('ws%dr DOUBLE NOT NULL' % t for t in TFS), '/'.join(str(t) for t in TFS), every))
            #   HIS 1128 *"add ws15 and ws5"*, *"add ws10,90,120,240"*, *"add ws3r"*: a table written before gets the missing columns, in
            #   TF order after r_read; the REPLACE below fills every row
            have = [r_['Field'] for r_ in db.execute("SHOW COLUMNS FROM %s" % table, fetch=True)]
            after = 'r_read'
            for t in TFS:
                c_ = 'ws%dr' % t
                if c_ not in have:
                    db.execute("ALTER TABLE %s ADD COLUMN %s DOUBLE NOT NULL DEFAULT 0 AFTER %s" % (table, c_, after))
                after = c_
            rows = [(utc(m)[5:10], int(m), utc(m), utc(m + READ_AFTER_S * 1000), cfg, READ) + tuple(float(v[t][i]) for t in TFS)
                    for i, m in enumerate(marks)]
            #   the rows already stored must come back unchanged: REPLACE rewrites them, so they must equal this run exactly
            old = {int(r_['ts_ms']): tuple(float(r_['ws%dr' % t]) for t in TFS)
                   for r_ in db.execute("SELECT ts_ms, %s FROM %s WHERE r_cfg=%%s AND r_read=%%s"
                                        % (', '.join('ws%dr' % t for t in TFS), table), (cfg, READ), fetch=True)}
            mine = {r_[1]: r_[6:] for r_ in rows}
            outside = sorted(set(old) - set(mine))
            assert not outside, ('the table holds marks outside this window', utc(outside[0]))
            differ = [m for m in old if old[m] != mine[m]]
            assert not differ, ('a stored row would change', utc(differ[0]), old[differ[0]], mine[differ[0]])
            print('%s: %d rows already stored, every one equal to this run; %d new' % (table, len(old), len(rows) - len(old)))
            db.executemany("REPLACE INTO %s (`date`, ts_ms, ts_utc, read_utc, r_cfg, r_read, %s) VALUES (%s)"
                           % (table, ', '.join('ws%dr' % t for t in TFS), ', '.join(['%s'] * (6 + len(TFS)))), rows)
            n = db.execute("SELECT COUNT(*) n, MIN(ts_utc) a, MAX(ts_utc) z FROM %s WHERE r_cfg=%%s AND r_read=%%s" % table,
                           (cfg, READ), fetch=True)[0]
            #   THE CHECK: 8796's grey r line on the row labelled with the mark; ws3 / ws5 / ws10 / ws15 on 8793's row labelled
            #   mark + 30 s
            off = {PAGE: 0, PAGE_LO: 0}
            on = {PAGE: [], PAGE_LO: []}
            for t in TFS:
                pg = PAGE if 'ws%d' % t in pages[PAGE]['lines'] else PAGE_LO
                assert 'ws%d' % t in pages[pg]['lines'], ('no page shows ws%d' % t)
                on[pg].append('ws%d' % t)
                page = pages[pg]
                rws = (marks + (0 if pg == PAGE else 30000) - page['t0']) // page['step']
                j = page['lines'].index('ws%d' % t)
                got = []
                for a in range(0, len(rws), 2000):
                    blk = rws[a:a + 2000]
                    lo, hi = int(blk.min()), int(blk.max())
                    raw = np.frombuffer(urllib.request.urlopen('http://127.0.0.1:%d/rows?start=%d&count=%d&flip=0&off=0'
                                        % (pg, lo, hi - lo + 1)).read(), np.uint8).reshape(-1, page['stride'])
                    sub = raw[blk - lo]
                    got.append((sub[:, page['rl'] + 2 * j].astype(np.int16)
                                | (sub[:, page['rl'] + 2 * j + 1].astype(np.int8).astype(np.int16) << 8)))
                got = np.concatenate(got)
                off[pg] += int((got != np.round(v[t] * 10.0).astype(np.int16)).sum())
            print('%s: every %d min, %d rows written, table holds %d (%s .. %s); against the pages\' grey r line: '
                  '8796 (%s) %d of %d values off, 8793 (%s) %d of %d off'
                  % (table, every, len(rows), n['n'], n['a'], n['z'], ', '.join(on[PAGE]), off[PAGE], len(on[PAGE]) * len(rows),
                     ', '.join(on[PAGE_LO]), off[PAGE_LO], len(on[PAGE_LO]) * len(rows)))
            for i in [0, 1] + [int(x) for x in np.flatnonzero(marks == ms('2026-10-01 01:42:00'))] + [len(marks) - 1]:
                print('   %s  read %s  ' % (utc(marks[i]), utc(marks[i] + READ_AFTER_S * 1000))
                      + '  '.join('ws%dr %.4f' % (t, v[t][i]) for t in TFS))
    finally:
        db.disconnect()


if __name__ == '__main__':
    main()
