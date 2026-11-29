"""HIS 1129 the ws60r-to-oob research - the six lines, read from the r tables (READ ONLY), and the ws60r-to-oob events.

HIS WORDS 1129: *"use the lines that you've dropped in the db tables.  add ws3r"* / *"3 minute and 1 minute"* /
*"Extend to 10-04 23:57"* / *"start with the data from  09-28 to 10-04 full days"*.

    load('1min') / load('3min')   -> dict: ts_ms (int64), ts_utc (str), date (mm-dd), in_window (bool), and the six
                                     lines ws3r ws5r ws10r ws15r ws30r ws60r (float). Rows from 2026-09-27 22:00:00 (2 h
                                     before the window, for the 2 hour lookback ONLY) to the table's last row (10-04
                                     23:58 on 1min, 23:57 on 3min). in_window marks 2026-09-28 00:00:00 onwards
    events(d)                      -> list of dicts, every ws60r-to-oob in the window: i (row index), ts_utc, date,
                                     kind 'over77' (ws60r[i-1] <= 77 < ws60r[i]) or 'under23' (ws60r[i-1] >= 23 > ws60r[i])
                                     HIS 1129 *"yes thanks, apply the changes"*: a cross is a ws60r-to-oob only when
                                     ws60r has crossed 50 since the last cross of the same kind (an over77 needs ws60r
                                     under 50 since the last over77, an under23 needs it over 50 since the last under23);
                                     the first cross of each kind on the loaded rows counts. 17 on each table (9 over77,
                                     8 under23). rule='every-cross' gives every cross (72 / 56), the rule before the change
    level(d, rows)                 -> 1 where ws60r is above 50 at the row, 0 where it is not (HIS 1129: the base rate
                                     is taken at the same ws60r level)
    seam_in_row(d, tf_min)         -> bool per row: a seam of that line's own TF (midnight grid, every tf_min minutes)
                                     falls between the previous row's read and this row's read. HIS 1129 the seam jump
    minutes_since_seam(d, tf_min)  -> float per row: minutes from that TF's most recent seam to this row's read (row
                                     ts + 55 s). HIS 1129 *"the 5-10 minutes after a seam show the true intent of the line"*
    base_at_level(d, base_rows, base_ok, idea_rows)
                                   -> (rate, {1: (ok, n), 0: (ok, n)}): the base rate weighted by how many of the idea's
                                     predictions sit above / below 50 on ws60r

PARKED 2026-11-29 (HANDOVER.md). HIS NOTE 1129: *"the 50-crossed rule belonged to the lines that move ws60r, not ws60r
itself.  that's on me for being unclear"*. events() still defaults to the 50-crossed rule on ws60r; every number in
this folder was built that way. The default is not moved until he picks this up.

Every value is 8793 / 8796's grey r line (r 6,6,9, closed_prev_30s), checked 0 off both pages. A row labelled T is known
at T + 55 s (its read_utc); every row has the same offset, so a lead time is a difference of ts_utc.
"""
import sys

import numpy as np

if '/home/joe/thecodes' not in sys.path:
    sys.path.insert(0, '/home/joe/thecodes')
TABLES = {'1min': 'fdm3_r_1min', '3min': 'fdm3_r_3min'}
LINES = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r')     # the six lines on his graph; nothing else is read
LOOK_FROM, START, END = '2026-09-27 22:00:00', '2026-09-28 00:00:00', '2026-10-04 23:59:59'
OOB_HI, OOB_LO = 77.0, 23.0
_CACHE = {}


_NOTICE = []


def load(which):
    if not _NOTICE:
        _NOTICE.append(1)
        print('PARKED 2026-11-29 - read HANDOVER.md. HIS NOTE 1129: the 50-crossed rule belonged to the lines that move '
              'ws60r, not ws60r itself. events() below still applies it to ws60r (the default is not moved).')
        print('NOTICE - HIS 1129 CHANGE to the brief: D.events() now counts a ws60r-to-oob only when ws60r has crossed 50 '
              'since the last cross of the same kind (17 events per table, was 72 / 56), and the base rate is taken at '
              "ws60r's own level (D.base_at_level); and the seam jump, his words and D.seam_in_row / D.minutes_since_seam. "
              'Re-read the READ FIRST section of BRIEF.md (items 1 to 4) before your next idea.')
    if which in _CACHE:
        return _CACHE[which]
    import io
    _e = sys.stderr; sys.stderr = io.StringIO()
    try:
        from optimus9.config import get_db_config
        from optimus9 import DatabaseManager
    finally:
        sys.stderr = _e
    db = DatabaseManager(**get_db_config()); db.connect()
    try:
        R = db.execute("SELECT ts_ms, ts_utc, `date`, %s FROM %s WHERE r_cfg='6,6,9' AND r_read='closed_prev_30s' "
                       "AND ts_utc BETWEEN %%s AND %%s ORDER BY ts_ms" % (', '.join(LINES), TABLES[which]),
                       (LOOK_FROM, END), fetch=True)
    finally:
        db.disconnect()
    d = {'ts_ms': np.array([r['ts_ms'] for r in R], np.int64),
         'ts_utc': np.array([str(r['ts_utc']) for r in R]),
         'date': np.array([r['date'] for r in R])}
    for n in LINES:
        d[n] = np.array([float(r[n]) for r in R], float)
    d['in_window'] = d['ts_utc'] >= START
    step = {'1min': 60000, '3min': 180000}[which]
    assert (np.diff(d['ts_ms']) == step).all(), 'a row is missing'
    _CACHE[which] = d
    return d


def events(d, rule='50-crossed'):
    assert rule in ('50-crossed', 'every-cross'), rule
    w, out, last = d['ws60r'], [], {'over77': None, 'under23': None}
    for i in range(1, len(w)):
        if w[i - 1] <= OOB_HI < w[i]:
            k = 'over77'
        elif w[i - 1] >= OOB_LO > w[i]:
            k = 'under23'
        else:
            continue
        j = last[k]
        last[k] = i
        if rule == '50-crossed' and j is not None:
            if (k == 'over77' and not (w[j:i + 1] < 50.0).any()) or (k == 'under23' and not (w[j:i + 1] > 50.0).any()):
                continue
        if d['in_window'][i]:
            out.append({'i': int(i), 'ts_utc': d['ts_utc'][i], 'date': d['date'][i], 'kind': k})
    return out


_DAY_MS = 86_400_000


def _last_seam(read_ms, tf_min):
    per = int(tf_min) * 60000
    day = (read_ms // _DAY_MS) * _DAY_MS
    return day + ((read_ms - day) // per) * per


def seam_in_row(d, tf_min):
    read = d['ts_ms'] + 55000
    out = np.zeros(len(read), bool)
    out[1:] = _last_seam(read[1:], tf_min) > read[:-1]
    return out


def minutes_since_seam(d, tf_min):
    read = d['ts_ms'] + 55000
    return (read - _last_seam(read, tf_min)) / 60000.0


def level(d, rows):
    return (d['ws60r'][np.asarray(rows, int)] > 50.0).astype(int)


def base_at_level(d, base_rows, base_ok, idea_rows):
    lb, ok, li = level(d, base_rows), np.asarray(base_ok, bool), level(d, idea_rows)
    per, tot = {}, 0.0
    for L in (1, 0):
        m = lb == L
        per[L] = (int(ok[m].sum()), int(m.sum()))
        n_i = int((li == L).sum())
        if n_i:
            tot += n_i * (ok[m].mean() if m.any() else np.nan)
    return (tot / len(li) if len(li) else np.nan), per


if __name__ == '__main__':
    for k in TABLES:
        d = load(k)
        ev = events(d)
        print(k, 'rows', len(d['ts_ms']), d['ts_utc'][0], '..', d['ts_utc'][-1], 'in window', int(d['in_window'].sum()),
              'over77', sum(e['kind'] == 'over77' for e in ev), 'under23', sum(e['kind'] == 'under23' for e in ev),
              '| every cross', len(events(d, 'every-cross')))
