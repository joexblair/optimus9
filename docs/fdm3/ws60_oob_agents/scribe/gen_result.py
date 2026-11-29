"""scribe: write RESULT.md. Every figure in it is read from results.json / extra.json (my runs: run.py, extra.py), from
my builds (mine.py) or from the agents' ledger files; the prose holds no figure that is not in a table."""
import collections
import json
import os

import numpy as np

import mine as M

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
R = json.load(open(os.path.join(HERE, 'results.json')))
X = json.load(open(os.path.join(HERE, 'extra.json')))
IDS = ('C78', 'C79', 'C47', 'C81', 'C82')
AUTHOR = {'C78': ('agent05', 3, 'all six: ws3r ws5r ws10r ws15r ws30r ws60r', (431, 431, 17, 536, 0.497), (327, 327, 17, 534, 0.496)),
          'C79': ('agent05', 3, 'ws3r ws10r ws15r ws30r ws60r', (382, 382, 17, 536, 0.499), (286, 286, 17, 534, 0.499)),
          'C47': ('agent10', 0, 'ws3r ws5r ws10r ws60r', (380, 384, 17, 477, 0.5322), (266, 268, 17, 468, 0.5465)),
          'C81': ('agent01', 4, 'ws3r ws60r', (279, 283, 17, 477, 0.597), (221, 225, 17, 468, 0.607)),
          'C82': ('agent01', 4, 'ws3r ws15r ws30r ws60r', (327, 328, 17, 486, 0.586), (251, 253, 17, 486, 0.596))}
VOTES = {'C78': (10, 1.00), 'C79': (10, 2.00), 'C47': (10, 3.00), 'C81': (10, 4.00), 'C82': (10, 5.00)}
DAYS = M.DAYS
o = []
w = o.append


def c(cid, k):
    return R['cands']['%s|%s' % (cid, k)]


w('# ws60r-to-oob research - the result (HIS 1129, scribe)')
w('')
w('Plainly: every agent voted for the same five rules, in the same order. I rebuilt every part of them twice: once '
  'from the rule text with my own code, and once by running each author\'s own code fresh. Both builds give the same '
  'calls, and my scores give the authors\' numbers on both tables. Three points stay open for Joe: slot 1 (C78 or C80), '
  'which base-rate reading to use, and one seam-hold step inside C82 on the 3-minute table.')
w('')
w('| item | value |')
w('|---|---|')
w('| window, 1-minute table | 2026-09-28 00:00:00 .. 2026-10-04 23:58:00 |')
w('| window, 3-minute table | 2026-09-28 00:00:00 .. 2026-10-04 23:57:00 |')
w('| events | `D.events(d)`, the 50-crossed rule (HIS 1129): 17 per table, 9 over77 and 8 under23 |')
w('| sample | in-sample only; no held-out week was run |')
w('| stop / cost / P&L | none: these are calls on line events, not trades |')
w('')

# ---------------------------------------------------------------- 1 the vote
w('## 1. The vote (round 6, the last round)')
w('')
w('| slot | id | by | round (0 = the agents\' own top 5, before the chat) | lines | votes | mean rank |')
w('|---|---|---|---|---|---|---|')
for s, cid in enumerate(IDS, 1):
    a = AUTHOR[cid]
    w('| %d | %s | %s | %d | %s | %d | %.2f |' % (s, cid, a[0], a[1], a[2], VOTES[cid][0], VOTES[cid][1]))
w('')
w('| agent | last vote (slot 1 .. 5) |')
w('|---|---|')
for i in range(1, 11):
    w('| agent%02d | C78 C79 C47 C81 C82 |' % i)
w('')
w('| order rule the chat used (stated in each round-6 message) |')
w('|---|')
w('| one id per line combo; then events predicted on the lower of the two tables; then gaps with a wrong call (fewer first); then lead17 on the lower table |')
w('')

# ---------------------------------------------------------------- 2 the rules
w('## 2. The rules, in data terms')
w('')
w('Shared reads (every rule):')
w('')
w('| read | meaning |')
w('|---|---|')
w('| a call | a trough calls over77 and a peak calls under23, at the row where the extremum is KNOWN; it lasts until the next ws60r-to-oob; a (row, kind) pair counts once |')
w('| known row | a line that crosses under 50 finds a trough, KNOWN at its cross back over 50 (a peak mirrors it), unless the member says otherwise |')
w('| beyond the fence | a trough known while ws60r < 23 calls over77; a peak known while ws60r > 77 calls under23 |')
w('| armed | over77: ws60r was under 50 at some row since its last cross over 77; under23: ws60r was over 50 at some row since its last cross under 23 |')
w('| seam step | the line at the first row read after a seam of its own TF minus the row before, on the midnight grid (ws60r hh:00, ws30r hh:00 / hh:30, ws15r every 15 min); carried forward to later rows |')
w('| running median M(k) | the median of the absolute seam step over that line\'s seam rows at or before row k, from the table\'s first row 2026-09-27 22:00:00 |')
w('')
w('The members (ids from the candidate list):')
w('')
w('| member | lines | extremum known at | condition |')
w('|---|---|---|---|')
w('| turn-rule fence part (agent10 idea 52; the chat calls it the "turn rule", dp 10) | as listed per id | a trough at the first row after the cross under 50 that is 10 points or more above the line\'s running min since that cross, or at the cross back over 50 if that comes first; a peak mirrors it | beyond the fence |')
w('| C1 (agent01 idea 95) | ws3r calls; ws10r ws15r ws30r read | the cross back over / under 50 | ws3r trough beyond the fence; or a ws3r trough while the last extrema known for ws10r, ws15r and ws30r are all troughs AND ws60r\'s latest 60-min seam step > 0 (peaks mirror, step < 0); every call armed |')
w('| C52 (agent01 round-1 NEW2) | ws3r ws10r ws15r ws30r | the cross back over / under 50 | a trough of any of the four lines beyond the fence, plus C1\'s second part; every call armed |')
w('| C16 (agent04 idea 33) | ws3r ws5r ws10r ws15r ws30r | the cross over 50 (trough = the lowest row of the 2 h lookback ending there; a trough on the same row as the last trough is skipped); peaks mirror | beyond the fence |')
w('| C41c (agent09 entry 100, agent04\'s causal thresholds; reads no ws60r) | ws3r ws10r ws15r ws30r | the cross back over / under 50 | over77 at row k: ws30r[k] > 50; ws30r\'s time since its last cross of 50 in (30, 240] min; ws30r\'s min over the 2 h lookback ending at that cross <= 35; a ws10r trough known at k, or a ws3r trough known at k whose last ws10r extremum is a trough; ws30r seam step >= -M30(k); ws15r seam step >= -M15(k). under23 mirrors it (ws30r < 50, 2 h max >= 65, steps <= +M) and also needs the last ws15r extremum to be a peak, and a ws3r-only peak row needs ws10r\'s time since its last cross of 50 <= 120 min |')
w('| C47 part 2 (agent10 idea 57) | ws3r ws5r ws10r | the cross back over / under 50 | trough while 50 < ws60r <= 77, armed, ws60r\'s latest 60-min seam step > 0; peak while 23 <= ws60r < 50, armed, step < 0 |')
w('| C56 (agent04\'s causal C48, agent10 idea 95) | ws3r | the cross back over / under 50 | trough while ws60r < 23; or 23 <= ws60r <= 77 AND ws60r\'s latest 60-min seam step >= M60(t) AND armed. Peak mirrors (ws60r > 77; or step <= -M60(t), armed) |')
w('| C12 (agent03 idea 99) | ws3r calls; ws15r ws30r read | the cross back over / under 50 | trough when any of: ws60r < 23; 23 <= ws60r <= 77 and ws30r > 77 in its first > 77 stretch since ws60r last crossed under 50; 50 < ws60r <= 77, ws15r > 77 inside its first > 77 episode (cross over 77 until its cross back under 50) since ws60r last crossed over 50, and ws60r not > 77 since that cross; 50 < ws60r <= 77, ws60r not > 77 since its last cross over 50, and the row at least 10 min after the first 60-min seam row at or after that cross. Peaks mirror it |')
w('')
w('| id | = the union of | turn-rule part on | reads an extremum\'s value (depth) |')
w('|---|---|---|---|')
w('| C78 | C1, C16, C41c, turn-rule part | ws3r ws5r ws10r | yes: C41c\'s ws30r 2 h min <= 35 / max >= 65 |')
w('| C79 | C52, C41c, turn-rule part | ws3r ws10r ws15r ws30r | yes: C41c\'s ws30r 2 h min <= 35 / max >= 65 |')
w('| C47 | turn-rule part, C47 part 2 | ws3r ws5r ws10r | no |')
w('| C81 | C56, turn-rule part | ws3r | no |')
w('| C82 | C12, turn-rule part | ws3r ws15r ws30r | no |')
w('')
w('Every rule above reads rows at or before the call row only. The authors flagged their in-sample choices; they are '
  'listed in section 5.5.')
w('')

# ---------------------------------------------------------------- 3 the numbers
w('## 3. My re-runs, both tables')
w('')
w('Legend:')
w('')
w('| column | meaning |')
w('|---|---|')
w('| C/P | correct calls / calls. A call is correct when the next ws60r-to-oob (the first event at a row after the call row) is the called kind. Calls after the last event are pending and not counted |')
w('| pending | calls after the last event of the window |')
w('| events | events with at least one correct call in the gap before them / 17 |')
w('| median lead | the median, over the events predicted, of the earliest-correct lead: event row minus the earliest correct call row in that gap, in minutes |')
w('| lead17 | the mean earliest-correct lead over the 17 events, a missed event counted as 0, in minutes |')
w('| gaps with a wrong call | the events whose gap holds a wrong call |')
w('| days held | days (of 7) where that day\'s C/P >= that day\'s base at ws60r level |')
w('| base, D.base_at_level | the brief\'s helper: every extremum of the id\'s own extremum rules on its trigger lines, with no condition, scored the same way, split at ws60r > 50 / not at the known row, weighted by the id\'s own calls at each level; troughs and peaks pooled |')
w('| base, per kind and level | the same base rows, with a rate per (trough or peak, ws60r level) cell, weighted by the id\'s calls per cell (agent10\'s h10.at_level reading) |')
w('| rows = author | my calls equal the fresh run of the author\'s code, row for row |')
w('')
w('| id | table | C/P | pending | events | median lead | lead17 | gaps with a wrong call | days held | base, D.base_at_level | base rows ws60r > 50 / not | base, per kind and level | rows = author | author: C/P, events, median lead, base |')
w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for cid in IDS:
    for j, k in enumerate(('1min', '3min')):
        r = c(cid, k); a = AUTHOR[cid][3 + j]
        bp = r['base_per']
        w('| %s | %s | %d/%d | %d | %d/17 | %g | %.1f | %s | %d/7 | %.3f | %d/%d ; %d/%d | %.3f | %s | %d/%d, %d, %d, %s |' % (
            cid, k, r['C'], r['P'], r['pending'], r['ev'], r['median_lead'], r['lead17'],
            ', '.join(r['wrong_gaps']) or 'none', r['held'], r['base'], bp['1'][0], bp['1'][1], bp['0'][0], bp['0'][1],
            r['base_cell'], 'yes' if r['rows_equal_author'] else 'NO', a[0], a[1], a[2], a[3], a[4]))
w('')
w('Per day, C/P with that day\'s base at ws60r level (D.base_at_level) in brackets:')
w('')
w('| id | table | ' + ' | '.join(DAYS) + ' |')
w('|' + '---|' * (2 + len(DAYS)))
for cid in IDS:
    for k in ('1min', '3min'):
        r = c(cid, k)
        w('| %s | %s | ' % (cid, k) + ' | '.join('%d/%d (%.3f)' % (r['per_day'][x][0], r['per_day'][x][1], r['base_day'][x])
                                                 for x in DAYS) + ' |')
w('')
w('Per event, earliest-correct lead in minutes, 1-minute / 3-minute table (- = not predicted). Where the two tables '
  'place an event on a different row, both rows are listed.')
w('')
w('| # | event (1min) | event (3min) | kind | ' + ' | '.join(IDS) + ' |')
w('|' + '---|' * (4 + len(IDS)))
d1, d3 = M.get('1min'), M.get('3min')
for j in range(17):
    t1, t3 = d1['ts_utc'][d1['ev_i'][j]], d3['ts_utc'][d3['ev_i'][j]]
    cells = []
    for cid in IDS:
        f1, f3 = c(cid, '1min')['first'].get(t1), c(cid, '3min')['first'].get(t3)
        cells.append('%s / %s' % ('%g' % f1 if f1 is not None else '-', '%g' % f3 if f3 is not None else '-'))
    w('| %d | %s | %s | %s | %s |' % (j + 1, t1, t3, d1['ev_k'][j], ' | '.join(cells)))
w('')
w('Every wrong call, by call row (all point at the gap before 2026-09-29 08:00:00):')
w('')
w('| call row | id | table | kind | ws60r at the row | next ws60r-to-oob | its kind |')
w('|---|---|---|---|---|---|---|')
rows = []
for cid in ('C47', 'C81', 'C82'):
    for k in ('1min', '3min'):
        d = M.get(k)
        for r_, q in sorted(p for p in M.CANDS[cid](d) if d['in_window'][p[0]]):
            jj = int(np.searchsorted(d['ev_i'], r_, 'right'))
            if jj < len(d['ev_i']) and d['ev_k'][jj] != q:
                rows.append((str(d['ts_utc'][r_]), cid, k, q, float(d['ws60r'][r_]), str(d['ts_utc'][d['ev_i'][jj]]), str(d['ev_k'][jj])))
for t in sorted(rows):
    w('| %s | %s | %s | %s | %.2f | %s | %s |' % t)
w('')

# ---------------------------------------------------------------- 4 reproduction
w('## 4. How the numbers were reproduced')
w('')
w('| step | what I did |')
w('|---|---|')
w('| data | the six lines read through `data.py` (`D.load`) from the DB; every agent cache file (agents 01 02 05 06 09 10, both tables) equals this read |')
w('| my build | every member written from the rule text, in `scribe/mine.py`; it reads only rows at or before each call row |')
w('| author build | a fresh copy of the agents\' tree in my scratchpad (paths repointed, caches rewritten from the DB read), each member run from its author\'s own code through agent05\'s `r2_build.py`; no file outside my scratch folder changed |')
w('| scoring | my own scorer (`scribe/mine.py` score / base_rate), run by `scribe/run.py` and `scribe/extra.py` |')
w('')
w('| member | table | my calls | author calls | only in mine | only in the author\'s |')
w('|---|---|---|---|---|---|')
NAMES = {'A10i52': 'turn-rule part ws3r ws5r ws10r', 'A10i52L:ws3r,ws10r,ws15r,ws30r': 'turn-rule part ws3r ws10r ws15r ws30r',
         'A10i52L:ws3r': 'turn-rule part ws3r', 'A10i52L:ws3r,ws15r,ws30r': 'turn-rule part ws3r ws15r ws30r',
         'A01NEW2': 'C52', 'C48c4': 'C56', 'C47': 'C47 (both parts)'}
for key, v in R['members'].items():
    name, k = key.split('|')
    w('| %s | %s | %d | %d | %d | %d |' % (NAMES.get(name, name), k, v[0], v[1], v[2], v[3]))
w('')
w('My first C12 build differed from agent03\'s rows: I had read "ws15r is > 77 in its first out-of-fence episode" as '
  '"inside the episode", without ws15r > 77 at the row. The rule text says ws15r > 77, and so does agent03\'s code. With '
  'that read the rows match on the 1-minute table. On the 3-minute table they match with agent03\'s seam-hold step '
  '(section 5.4); the table above uses that step.')
w('')

# ---------------------------------------------------------------- 5 open
w('## 5. Open disagreements and open points')
w('')
w('### 5.1 Slot 1: C78 or C80')
w('')
w('C80 = C1 OR C16 OR C41c OR the turn-rule part on all five lines ws3r ws5r ws10r ws15r ws30r; C78 has the turn-rule '
  'part on ws3r ws5r ws10r. agent02 set a rule for round 6: slot 1 goes to the id with more round-5 votes. Every agent '
  'then voted C78.')
w('')
w('| slot-1 id | round-5 votes | agents (round 5) | round-6 votes |')
w('|---|---|---|---|')
w('| C78 | 6 | 01 03 04 05 06 07 | 10 |')
w('| C80 | 4 | 02 08 09 10 | 0 |')
w('')
w('| id | table | C/P | events | median lead | lead17 |')
w('|---|---|---|---|---|---|')
for cid in ('C78', 'C80'):
    for k in ('1min', '3min'):
        if cid == 'C78':
            r = c(cid, k); w('| C78 | %s | %d/%d | %d/17 | %g | %.1f |' % (k, r['C'], r['P'], r['ev'], r['median_lead'], r['lead17']))
        else:
            r = X['C80|' + k]; w('| C80 | %s | %d/%d | %d/17 | %g | %.1f |' % (k, r['C'], r['P'], r['ev'], r['median'], r['lead17']))
w('')
w('| table | event where C78 and C80 differ | C78 earliest-correct lead | C80 earliest-correct lead |')
w('|---|---|---|---|')
for k in ('1min', '3min'):
    df = X['C80|' + k]['diff']
    if not df:
        w('| %s | none | - | - |' % k)
    for t, a, b in df:
        w('| %s | %s | %g | %g |' % (k, t, a, b))
w('')
w('### 5.2 The order inside the 5')
w('')
w('Event bootstrap, my run of agent03\'s method. Only C47 > C81 has A above B in the share of draws the chat used as '
  'its bar on both tables.')
w('')
w('| bootstrap setting | value |')
w('|---|---|')
w('| draws | 20,000 draws of the 17 events, with replacement, seed 3 |')
w('| per draw | the sum of the earliest-correct leads, a missed event = 0 |')
w('| the chat\'s bar for a settled step | A > B in >= 95% of draws on both tables |')
w('')
w('| step | events A > B / = / A < B, 1min ; 3min | draws with A > B, 1min / 3min |')
w('|---|---|---|')
for st in ('C80>C78', 'C78>C79', 'C79>C47', 'C47>C81', 'C81>C82'):
    cells, dr = X['boot|' + st]
    w('| %s | %s ; %s | %.4f / %.4f |' % (st.replace('>', ' > '), cells[0], cells[1], dr[0], dr[1]))
w('')
w('### 5.3 The base rate reading')
w('')
w('The authors\' own base numbers use two readings. C78 and C79 (agent05) are `D.base_at_level` with troughs and peaks '
  'pooled; C47 (agent10), C81 and C82 (agent01) are the per (kind, ws60r level) cell reading. Both are in the section 3 '
  'table, on the same base rows. The brief names `D.base_at_level`; which reading Joe wants is not settled in the chat.')
w('')
w('### 5.4 C82: the 10-minute seam hold on the 3-minute table')
w('')
w('C12\'s last arm needs "the row at least 10 min after the first 60-min seam row". agent03\'s code counts the hold '
  'in whole rows, rounded down. On the 3-minute table that lands one row short of the rule text. The 1-minute table is '
  'the same either way. This was not raised in the chat. The section 3 numbers use the code\'s step, which equals the '
  'author\'s rows.')
w('')
w('| table | hold in agent03\'s code | minutes after the seam row | hold read as 10 min or more | minutes after the seam row |')
w('|---|---|---|---|---|')
w('| 1min | 10 rows | 10 | 10 rows | 10 |')
w('| 3min | 3 rows (int(10 // 3)) | 9 | 4 rows | 12 |')
w('')
w('| C12 call (3min) only with the 3-row hold | kind | ws60r at the row | next ws60r-to-oob | its kind |')
w('|---|---|---|---|---|')
d = M.get('3min')
a_ = {p for p in M.m_C12(d) if d['in_window'][p[0]]}; b_ = {p for p in M.m_C12(d, 'literal') if d['in_window'][p[0]]}
for r_, q in sorted(a_ - b_):
    jj = int(np.searchsorted(d['ev_i'], r_, 'right'))
    w('| %s | %s | %.2f | %s | %s |' % (d['ts_utc'][r_], q, d['ws60r'][r_], d['ts_utc'][d['ev_i'][jj]], d['ev_k'][jj]))
w('')
L = R['c12_literal']; r3 = c('C82', '3min')
w('| C82, 3min | C/P | events | median lead | lead17 | days held | base, D.base_at_level |')
w('|---|---|---|---|---|---|---|')
w('| 3-row hold (agent03\'s code) | %d/%d | %d/17 | %g | %.1f | %d/7 | %.3f |' % (r3['C'], r3['P'], r3['ev'], r3['median_lead'], r3['lead17'], r3['held'], r3['base']))
w('| 4-row hold (10 min or more) | %d/%d | %d/17 | %g | %.1f | %d/7 | %.3f |' % (L['C'], L['P'], L['ev'], L['median_lead'], L['lead17'], L['held'], L['base']))
w('')
w('### 5.5 The caveats the agents carried to the end')
w('')
w('The longest lead on the 2026-09-29 08:00:00 event in C78 and C79 comes from one C41c call. C41c reads no ws60r, and '
  'over77 was not armed at that row.')
w('')
w('| table | C41c call row | kind | ws60r at the row | over77 armed | id | 2026-09-29 08:00:00 lead without it | lead17 without it | C/P without it |')
w('|---|---|---|---|---|---|---|---|---|')
for k in ('1min', '3min'):
    for cid in ('C78', 'C79'):
        z = X['no1848|%s|%s' % (cid, k)]
        t, q, v = z[4][0]
        w('| %s | %s | %s | %.2f | no | %s | %g | %.1f | %d/%d |' % (k, t, q, v, cid, z[0], z[1], z[2], z[3]))
w('')
w('| choice made in-sample (flagged by its author) | where |')
w('|---|---|')
w('| the sign of ws60r\'s latest 60-min seam step | C1, C52 (in C78, C79) |')
w('| the two seam-step blocks, and the ws10r time-since-cross read on under23 rows | C41c (in C78, C79) |')
w('| every union, picked after the per-event table | C78, C79, C81, C82 |')
w('| no held-out week | all five |')
w('')

# ---------------------------------------------------------------- 6 idea counts
w('## 6. Ideas and yes results per agent (from agentNN/ledger.jsonl)')
w('')
w('Each yes / no is the literal outcome of that idea\'s own yes_if, set before its run. Entries written before the HIS '
  '1129 change were scored on every cross (no events_rule field, or "every-cross"); the later ones carry "50-crossed".')
w('')
w('| agent | ideas | yes | no | ideas on every cross | yes on every cross | ideas on 50-crossed | yes on 50-crossed |')
w('|---|---|---|---|---|---|---|---|')
tot = collections.Counter()
IDEAS = []
for i in range(1, 11):
    a = 'agent%02d' % i
    Lg = [json.loads(s) for s in open('%s/%s/ledger.jsonl' % (ROOT, a)) if s.strip()]
    y = sum(str(e.get('result')).lower() == 'yes' for e in Lg)
    f = [e for e in Lg if e.get('events_rule') == '50-crossed']
    ev = [e for e in Lg if e.get('events_rule') != '50-crossed']
    yf = sum(str(e.get('result')).lower() == 'yes' for e in f)
    ye = sum(str(e.get('result')).lower() == 'yes' for e in ev)
    w('| %s | %d | %d | %d | %d | %d | %d | %d |' % (a, len(Lg), y, len(Lg) - y, len(ev), ye, len(f), yf))
    tot.update(ideas=len(Lg), yes=y, ev=len(ev), ye=ye, f=len(f), yf=yf)
    IDEAS.append({'agent': a, 'ideas': len(Lg), 'yes': y})
w('| all | %d | %d | %d | %d | %d | %d | %d |' % (tot['ideas'], tot['yes'], tot['ideas'] - tot['yes'], tot['ev'], tot['ye'], tot['f'], tot['yf']))
w('')
w('## 7. Files')
w('')
w('| file | what |')
w('|---|---|')
w('| `chat.md` | every chat message, rounds 1 .. 6, agents 01 .. 10 |')
w('| `scribe/mine.py` | my builds of every member from the rule text, and my scorer |')
w('| `scribe/run.py` -> `scribe/run_out.md`, `scribe/results.json` | members vs the authors\' fresh rows; the scores in section 3 |')
w('| `scribe/extra.py` -> `scribe/extra_out.md`, `scribe/extra.json` | C80, the bootstrap, the 2026-09-28 18:48:00 call |')
w('| `scribe/fresh2/` | the authors\' fresh rows (agent05 `r2_build.py` format) |')
w('| `scribe/cmp10.py` | my members against agent10\'s stored `xc/` rows (the first check) |')
w('| `scribe/gen_result.py` | writes this file from the files above |')
w('')
w('TL;DR: the 5 voted rules reproduce from the rule text and from their authors\' code, with the authors\' numbers on '
  'both tables; open for Joe: slot 1 (C78 or C80), the base-rate reading, and C82\'s 3-minute seam hold.')
open(os.path.join(ROOT, 'RESULT.md'), 'w').write('\n'.join(o) + '\n')
json.dump(IDEAS, open(os.path.join(HERE, 'ideas.json'), 'w'))
print('written', len(o), 'lines')
