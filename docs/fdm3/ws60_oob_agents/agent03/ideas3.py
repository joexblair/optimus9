"""agent03 ideas, sitting 3 (ledger entries 51+), HIS 1129 rules: events '50-crossed' (17 per table), base at ws60r's
own level per kind (h3.base_at_level_kind), plus the event-order control (idea 26's rule) at the idea's own rows.
python3 ideas3.py N [--write] [--learned "..."] [--events]  -> runs idea N on the 1-minute and 3-minute tables; --write
appends its ledger entry. Every idea's yes_if is written here BEFORE its run; the yes function is that text in code.
Scoring per idea: 'next' = the standard rule (correct when the next ws60r-to-oob is the predicted kind); 'leg' = h3.leg_ok
(also needs ws60r not to cross 50 the other way before that event), stated in the idea when used."""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import numpy as np
import h3 as H
import ideas2 as I2
from ideas2 import R1_TEXT, at, multi, cond35, oob_side, cross_rows, first_oob_since_50, oob_episode_since, \
    w_not_oob_since_50, first_oob_since_50_same, union

IDEAS = {}
L5 = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r']
LEG_TEXT = (' Scored on the leg reading: correct when the next ws60r-to-oob is the predicted kind AND ws60r does not '
            'cross 50 the other way (under 50 for an over77, over 50 for an under23) between the known row and that '
            'event; the prediction lasts until that event or that cross.')


def idea(n, yes, ok='next', **meta):
    def reg(fn):
        meta['yes_fn'] = yes; meta['ok'] = ok
        IDEAS[n] = (meta, fn)
        return fn
    return reg


def yes3(prec=None, lift=None, olift=None, held=None, evp=None, lead=None):
    """yes on BOTH tables: precision >= prec; precision - base at level >= lift; precision - event-order control at the
    idea's rows >= olift; days held >= held; events predicted >= evp; median lead >= lead."""
    base = H.yes2(prec=prec, lift=lift, held=held, evp=evp, lead=lead)
    def f(out):
        if not base(out):
            return False
        if olift is not None:
            for k in ('1min', '3min'):
                r, b = out[k]; oc, on = r['order_control']
                if not on or r['precision'] - oc / on < olift:
                    return False
        return True
    return f


def short3(out, n):
    for k in ('1min', '3min'):
        r, b = out[k]; d = H.get(k); oc, on = r['order_control']
        print('%s %d/%d=%s | base@lvl %s (all %d/%d=%s) | order ctl %d/%d=%s | ev %d/17 (o77 %d/9 u23 %d/8) | lead %s | '
              'held %d | ev w/ wrong %d' % (k, r['correct'], r['predictions'], r['precision'], b['base_at_level'],
              b['correct'], b['predictions'], b['precision'], oc, on, round(oc / on, 4) if on else None,
              r['events_predicted'], r['ev_pred_by_kind']['over77'], r['ev_pred_by_kind']['under23'],
              r['median_lead_min'], r['days_held'], r['events_with_wrong']))
        print('   day', H.pd_str(r))
        pe = H.per_event(out, k)
        miss = [x[0][5:16] + x[1][:2] for x in pe if x[2] is None]
        print('   missed (%d):' % len(miss), ' '.join(miss))
        W = [d['ts_utc'][p][5:16] + kk[:2] for p, kk, ok in r['_rows'] if not ok]
        if W:
            print('   wrong (%d):' % len(W), ' '.join(W[:10]), '...' if len(W) > 10 else '')


def finish(n, out, write, learned=''):
    meta, _ = IDEAS[n]
    yes = meta['yes_fn'](out)
    print('RESULT', 'yes' if yes else 'no')
    if write:
        e = {k: meta[k] for k in ('idea', 'lines', 'extremum_rule', 'condition', 'yes_if')}
        e['events_rule'] = '50-crossed'
        e['scoring'] = meta['ok']
        e['base'] = {}
        for k in out:
            b = out[k][1]
            e['base'][k] = dict(H.slim(b), rule=meta.get('base_text', ''))
            for f in ('base_at_level', 'base_at_level_per_day', 'at_level', 'at_level_by_kind',
                      'D_base_at_level_mixed_kinds'):
                if f in b:
                    e['base'][k][f] = b[f]
        for k in out:
            r = out[k][0]
            e[k] = dict(H.slim(r), days_held=r['days_held'], order_control=r['order_control'],
                        per_event=[[a[0], a[1], None if a[2] is None else round(a[2], 1), a[3], a[4]]
                                   for a in H.per_event(out, k)])
        e['result'] = 'yes' if yes else 'no'
        e['script'] = 'agent03/ideas3.py %d' % n
        e['learned'] = learned
        print('ledger n', H.append(e))


def side_in(w, t, kind):
    """ws60r on the target side of 50 inside the fence: trough 50 < ws60r <= 77; peak 23 <= ws60r < 50."""
    v = w[t]
    return (50 < v <= 77) if kind == 'trough' else (23 <= v < 50)


ARM3 = ('ws60r on the target side of 50 inside the fence (trough: 50 < ws60r <= 77; peak: 23 <= ws60r < 50); ws15r out of '
        'the fence on the target side (> 77 / < 23) in its first episode since ws60r last crossed 50 towards the target '
        '(episode = first cross out of 23/77 until ws15r crosses back under / over 50); ws60r has not been > 77 / < 23 '
        'since that ws60r 50 cross')


# ================================================================================================ ideas 51+
# ------------------------------------------------------------------------------------------------ 51
@idea(51, yes3(prec=0.97, lift=0.30, held=6, evp=8, lead=90),
      idea='arm 3 of idea 48 on its own: any R1 extremum of the 5 lines known while the ws15r arm holds (no ws60r '
           'out-of-fence arm, no ws30r arm)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: ' + ARM3,
      yes_if='on both tables: precision >= 0.97, precision - base at level >= 0.30, held on >= 6 of 7 days, events '
             'predicted >= 8 of 17, median lead >= 90 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i51(d):
    w = d['ws60r']; a15 = oob_episode_since(d, 'ws15r', 77, 23, True); g = w_not_oob_since_50(d)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and a15(at(e), e['kind']) and g(at(e), e['kind']))


# ------------------------------------------------------------------------------------------------ 52
@idea(52, yes3(prec=0.60, lift=0.10, evp=15), ok='leg',
      idea='control on the leg reading: any R1 extremum of the 5 lines known while ws60r is on the target side of 50 '
           '(trough while ws60r > 50 -> over77; peak while ws60r < 50 -> under23). Measures how often ws60r reaches the '
           'fence before it crosses back over / under 50, at the extremum rows',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> ws60r > 50; peak -> ws60r < 50.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.60, precision - base at level >= 0.10, events predicted >= 15 '
             'of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i52(d):
    w = d['ws60r']
    return multi(d, lambda e: (w[at(e)] > 50) if e['kind'] == 'trough' else (w[at(e)] < 50))


# ------------------------------------------------------------------------------------------------ 53
@idea(53, yes3(prec=0.75, lift=0.30, evp=10), ok='leg',
      idea='leg reading: any R1 extremum of the 5 lines known while ws60r is on the target side of 50 inside the fence '
           'and ws30r is out of the fence on the target side (trough: 50 < ws60r <= 77 and ws30r > 77 -> over77; peak: '
           '23 <= ws60r < 50 and ws30r < 23 -> under23)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> 50 < ws60r <= 77 and ws30r > 77; peak -> 23 <= ws60r < 50 and ws30r < 23.'
                + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.75, precision - base at level >= 0.30, events predicted >= 10 '
             'of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i53(d):
    w = d['ws60r']; v = d['ws30r']
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and ((v[at(e)] > 77) if e['kind'] == 'trough'
                                                                 else (v[at(e)] < 23)))


# ------------------------------------------------------------------------------------------------ 54
@idea(54, yes3(prec=0.95, lift=0.30, olift=0.05, evp=10), ok='leg',
      idea='idea 53 + ws60r has not been out of the fence on the target side since it last crossed 50 towards the target '
           '(trough: no ws60r > 77 since its last cross over 50; peak: no ws60r < 23 since its last cross under 50)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 53 condition AND no row since ws60r last crossed over 50 (trough) / under 50 (peak) '
                'has ws60r > 77 (trough) / < 23 (peak).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.95, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 10 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i54(d):
    w = d['ws60r']; v = d['ws30r']; g = w_not_oob_since_50(d)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and
                 ((v[at(e)] > 77) if e['kind'] == 'trough' else (v[at(e)] < 23)))


# ------------------------------------------------------------------------------------------------ 55
SEAM_TEXT = ('post-seam direction (HIS 1129 the seam jump): for each 60-min seam (hh:00:00), ws60r at the row 10 min after '
             'the seam row minus ws60r at the seam row (the first row read after the seam, which holds the jump); known '
             'at that later row (1min: hh:10, 3min: hh:09) and held until the next one is known')


@idea(55, yes3(prec=0.97, lift=0.30, olift=0.10, evp=10), ok='leg',
      idea='idea 54 + ws60r\'s latest post-seam direction points to the target (up for a trough, down for a peak)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 54 condition AND the latest known ws60r ' + SEAM_TEXT + ' is > 0 (trough) / < 0 '
                '(peak).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.97, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.10, events predicted >= 10 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i55(d):
    w = d['ws60r']; v = d['ws30r']; g = w_not_oob_since_50(d); sd = H.post_seam_dir(d, 'ws60r', 60, 10)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and
                 ((v[at(e)] > 77 and sd[at(e)] > 0) if e['kind'] == 'trough' else (v[at(e)] < 23 and sd[at(e)] < 0)))


# ------------------------------------------------------------------------------------------------ 56
@idea(56, yes3(prec=0.60, lift=0.20, evp=12), ok='leg',
      idea='the seam jump on its own (no ws30r): any R1 extremum of the 5 lines known while ws60r is on the target side of '
           '50 inside the fence, ws60r not out of the fence on the target side since that 50 cross, and ws60r\'s latest '
           'post-seam direction points to the target',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> 50 < ws60r <= 77, no ws60r > 77 since its last cross over 50, latest ws60r '
                + SEAM_TEXT + ' > 0; peak mirror (23 <= ws60r < 50, no ws60r < 23 since its last cross under 50, '
                'direction < 0).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.60, precision - base at level >= 0.20, events predicted >= 12 '
             'of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i56(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); sd = H.post_seam_dir(d, 'ws60r', 60, 10)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and
                 ((sd[at(e)] > 0) if e['kind'] == 'trough' else (sd[at(e)] < 0)))


# ------------------------------------------------------------------------------------------------ 57
@idea(57, yes3(prec=0.50, lift=0.15, evp=14), ok='leg',
      idea='control for ideas 54-56 (no ws30r, no seam direction): any R1 extremum of the 5 lines known while ws60r is on '
           'the target side of 50 inside the fence and ws60r has not been out of the fence on the target side since that '
           '50 cross',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> 50 < ws60r <= 77 and no ws60r > 77 since its last cross over 50; peak mirror.'
                + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.50, precision - base at level >= 0.15, events predicted >= 14 '
             'of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i57(d):
    w = d['ws60r']; g = w_not_oob_since_50(d)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']))


def i54_fence(d, hi, lo, line='ws30r'):
    w = d['ws60r']; v = d[line]; g = w_not_oob_since_50(d)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and
                 ((v[at(e)] > hi) if e['kind'] == 'trough' else (v[at(e)] < lo)))


# ------------------------------------------------------------------------------------------------ 58
@idea(58, yes3(prec=0.90, lift=0.30, olift=0.05, evp=15), ok='leg',
      idea='idea 54 with ws30r at the 33/67 fence: any R1 extremum of the 5 lines known while ws60r is on the target side '
           'of 50 inside the fence, ws60r not out of the fence since that 50 cross, and ws30r > 67 (trough) / < 33 (peak)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 57 condition AND ws30r > 67 (trough) / ws30r < 33 (peak).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 15 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i58(d):
    return i54_fence(d, 67, 33)


def seam_held(d, kmin=10):
    """h(t, kind): ws60r's last cross of 50 towards the target (over 50 for a trough, under 50 for a peak) is at row c,
    and t is at least kmin minutes after the first 60-min seam row s >= c (the seam row may be the cross row itself)."""
    w = d['ws60r']; wd, wu = cross_rows(w, 50, False), cross_rows(w, 50, True)
    sr = np.where(H.D.seam_in_row(d, 60))[0]; k = int(kmin // d['step'])
    def h(t, kind):
        wc = wu if kind == 'trough' else wd
        j = np.searchsorted(wc, t, side='right') - 1
        if j < 0:
            return False
        c = wc[j]; i = np.searchsorted(sr, c, side='left')
        return i < len(sr) and t >= sr[i] + k
    return h


SEAMHELD = ('ws60r\'s last cross of 50 towards the target (over 50 for a trough, under 50 for a peak) has held through '
            'the first 60-min seam row at or after that cross plus 10 min (HIS 1129 the seam jump: the 5-10 minutes '
            'after a seam show the true intent of the line)')


# ------------------------------------------------------------------------------------------------ 59
@idea(59, yes3(prec=0.90, lift=0.30, olift=0.05, evp=15), ok='leg',
      idea='idea 57 + the ws60r 50 cross towards the target has held through a 60-min seam: the row is at least 10 min '
           'after the first 60-min seam row at or after the cross (no ws30r)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 57 condition AND ' + SEAMHELD + '.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 15 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i59(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); h = seam_held(d)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and h(at(e), e['kind']))


# ------------------------------------------------------------------------------------------------ 60
@idea(60, yes3(prec=0.98, lift=0.30, olift=0.10, evp=15), ok='leg',
      idea='idea 59 + ws30r on the target side of 50 (ws30r > 50 for a trough, ws30r < 50 for a peak)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 59 condition AND ws30r > 50 (trough) / ws30r < 50 (peak).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.98, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.10, events predicted >= 15 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i60(d):
    w = d['ws60r']; v = d['ws30r']; g = w_not_oob_since_50(d); h = seam_held(d)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and h(at(e), e['kind']) and
                 ((v[at(e)] > 50) if e['kind'] == 'trough' else (v[at(e)] < 50)))


# ------------------------------------------------------------------------------------------------ 61
@idea(61, yes3(prec=0.95, lift=0.30, olift=0.08, evp=17, lead=110), ok='leg',
      idea='idea 59 with 5 min after the seam instead of 10 (the low end of his 5-10 minutes)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 57 condition AND ws60r\'s last cross of 50 towards the target has held through '
                'the first 60-min seam row at or after that cross plus 5 min.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.95, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.08, events predicted 17 of 17, median lead >= 110 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i61(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); h = seam_held(d, 5)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and h(at(e), e['kind']))


def line_seam_held(d, line, tf_min, kmin=10):
    """h(t, kind): `line` is on the target side of 50 at t (> 50 trough, < 50 peak), its last cross of 50 towards the
    target is at row c, and t >= (first tf_min seam row at or after c) + kmin minutes."""
    x = d[line]; xd, xu = cross_rows(x, 50, False), cross_rows(x, 50, True)
    sr = np.where(H.D.seam_in_row(d, tf_min))[0]; k = int(kmin // d['step'])
    def h(t, kind):
        if not ((x[t] > 50) if kind == 'trough' else (x[t] < 50)):
            return False
        xc = xu if kind == 'trough' else xd
        j = np.searchsorted(xc, t, side='right') - 1
        if j < 0:
            return False
        c = xc[j]; i = np.searchsorted(sr, c, side='left')
        return i < len(sr) and t >= sr[i] + k
    return h


# ------------------------------------------------------------------------------------------------ 62
@idea(62, yes3(prec=0.90, lift=0.30, olift=0.05, evp=15), ok='leg',
      idea='idea 57 + the seam hold read on ws30r instead of ws60r: ws30r is on the target side of 50 and its last cross '
           'of 50 towards the target has held through the first 30-min seam row at or after it plus 10 min',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 57 condition AND ws30r > 50 (trough) / < 50 (peak) with its last cross over / '
                'under 50 held through the first 30-min seam row (hh:00 / hh:30) at or after it plus 10 min.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 15 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i62(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); h = line_seam_held(d, 'ws30r', 30)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and h(at(e), e['kind']))


# ------------------------------------------------------------------------------------------------ 63
@idea(63, yes3(prec=0.80, lift=0.30, evp=8, lead=150), ok='leg',
      idea='leg reading before ws60r crosses 50: any R1 extremum of the 5 lines known while ws60r is on the FAR side of 50 '
           '(trough: 23 <= ws60r < 50; peak: 50 < ws60r <= 77) and ws30r is out of the fence on the target side in its '
           'first stretch since ws60r last crossed 50 the other way (the idea 34 arm). Tests whether the next ws60r cross '
           'of 50 is the last one before the event',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> 23 <= ws60r < 50 and ws30r > 77 in its first over-77 stretch since ws60r last '
                'crossed under 50; peak mirror.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.80, precision - base at level >= 0.30, events predicted >= 8 '
             'of 17, median lead >= 150 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i63(d):
    w = d['ws60r']; f = first_oob_since_50(d)
    return multi(d, lambda e: ((23 <= w[at(e)] < 50) if e['kind'] == 'trough' else (50 < w[at(e)] <= 77))
                 and f(at(e), e['kind']))


# ------------------------------------------------------------------------------------------------ 64
@idea(64, yes3(prec=0.90, lift=0.30, evp=11, lead=150), ok='leg',
      idea='idea 63 with ws30r at the 33/67 fence: ws30r > 67 (trough) / < 33 (peak) in its first such stretch since ws60r '
           'last crossed 50 the other way, ws60r on the far side of 50 inside the fence',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> 23 <= ws60r < 50 and ws30r > 67 in its first over-67 stretch since ws60r last '
                'crossed under 50; peak mirror (50 < ws60r <= 77, ws30r < 33).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, events predicted >= 11 '
             'of 17, median lead >= 150 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i64(d):
    w = d['ws60r']; f = first_oob_since_50(d, 'ws30r', 67, 33)
    return multi(d, lambda e: ((23 <= w[at(e)] < 50) if e['kind'] == 'trough' else (50 < w[at(e)] <= 77))
                 and f(at(e), e['kind']))


# ------------------------------------------------------------------------------------------------ 65
@idea(65, yes3(prec=0.90, lift=0.30, olift=0.05, evp=14), ok='leg',
      idea='depth on the leg reading: idea 57 (ws60r on the target side of 50 inside the fence, not out of the fence since '
           'that cross) + the extremum itself is out of the fence (trough value < 23, peak value > 77)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 57 condition AND trough value < 23 / peak value > 77.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 14 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i65(d):
    w = d['ws60r']; g = w_not_oob_since_50(d)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and
                 ((e['val'] < 23) if e['kind'] == 'trough' else (e['val'] > 77)))


def last_cross_towards(d, line, t, kind):
    """row of `line`'s last cross of 50 towards the target at or before t (over 50 for a trough, under 50 for a peak),
    -1 if none."""
    x = d[line]
    xc = cross_rows(x, 50, True) if kind == 'trough' else cross_rows(x, 50, False)
    j = np.searchsorted(xc, t, side='right') - 1
    return int(xc[j]) if j >= 0 else -1


def on_side(d, line, t, kind):
    v = d[line][t]
    return v > 50 if kind == 'trough' else v < 50


# ------------------------------------------------------------------------------------------------ 66
@idea(66, yes3(prec=0.90, lift=0.30, olift=0.05, evp=15), ok='leg',
      idea='positioning on the x axis (his note): idea 57 + ws30r crossed 50 towards the target BEFORE ws60r did and has '
           'stayed on the target side since (ws30r\'s last cross over / under 50 is earlier than ws60r\'s)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 57 condition AND ws30r > 50 (trough) / < 50 (peak) AND the row of ws30r\'s last '
                'cross over (under) 50 < the row of ws60r\'s last cross over (under) 50.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 15 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i66(d):
    w = d['ws60r']; g = w_not_oob_since_50(d)
    def c(e):
        t, k = at(e), e['kind']
        if not (side_in(w, t, k) and g(t, k) and on_side(d, 'ws30r', t, k)):
            return False
        return last_cross_towards(d, 'ws30r', t, k) < last_cross_towards(d, 'ws60r', t, k)
    return multi(d, c)


# ------------------------------------------------------------------------------------------------ 67
@idea(67, yes3(prec=0.85, lift=0.30, evp=10), ok='leg',
      idea='the mirror of idea 66: idea 57 + ws30r crossed 50 towards the target AFTER ws60r\'s last cross of 50 towards '
           'the target and is on the target side',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 57 condition AND ws30r > 50 (trough) / < 50 (peak) AND the row of ws30r\'s last '
                'cross over (under) 50 > the row of ws60r\'s last cross over (under) 50.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.85, precision - base at level >= 0.30, events predicted >= 10 '
             'of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i67(d):
    w = d['ws60r']; g = w_not_oob_since_50(d)
    def c(e):
        t, k = at(e), e['kind']
        if not (side_in(w, t, k) and g(t, k) and on_side(d, 'ws30r', t, k)):
            return False
        return last_cross_towards(d, 'ws30r', t, k) > last_cross_towards(d, 'ws60r', t, k)
    return multi(d, c)


def c59(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); h = seam_held(d)
    return lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and h(at(e), e['kind'])


def c63(d):
    w = d['ws60r']; f = first_oob_since_50(d)
    return lambda e: ((23 <= w[at(e)] < 50) if e['kind'] == 'trough' else (50 < w[at(e)] <= 77)) and f(at(e), e['kind'])


# ------------------------------------------------------------------------------------------------ 68
@idea(68, yes3(prec=0.95, lift=0.30, olift=0.05, evp=17, lead=120), ok='leg',
      idea='combo of idea 59 (target side of 50, the ws60r 50 cross held through a 60-min seam) and idea 63 (far side of 50, '
           'ws30r in its first out-of-fence stretch since ws60r crossed 50 the other way), to lengthen the leg lead',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 59 condition OR idea 63 condition.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.95, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted 17 of 17, median lead >= 120 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i68(d):
    a, b = c59(d), c63(d)
    return multi(d, lambda e: a(e) or b(e))


# ------------------------------------------------------------------------------------------------ 69
@idea(69, yes3(prec=0.90, lift=0.30, olift=0.03, evp=17, lead=200), ok='leg',
      idea='idea 68 + the ws60r out-of-fence arm on the leg reading (trough while ws60r < 23, peak while ws60r > 77, as in '
           'idea 28): tests whether the leg from the far fence holds',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 68 condition OR (trough -> ws60r < 23; peak -> ws60r > 77).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.03, events predicted 17 of 17, median lead >= 200 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i69(d):
    a, b, o = c59(d), c63(d), oob_side(d)
    return multi(d, lambda e: a(e) or b(e) or o(e))


# ------------------------------------------------------------------------------------------------ 70
@idea(70, yes3(prec=0.95, lift=0.30, olift=0.05, evp=16, lead=120), ok='leg',
      idea='idea 68 on the ws3r anchor alone: a ws3r R1 trough / peak predicts under the idea 68 condition',
      lines=['ws3r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row of each ws3r R1 extremum: idea 59 condition OR idea 63 condition.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.95, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 16 of 17, median lead >= 120 min',
      base_text='every ws3r R1 extremum, leg reading, at ws60r level per kind')
def i70(d):
    a, b = c59(d), c63(d)
    return multi(d, lambda e: a(e) or b(e), lines=('ws3r',))


# ------------------------------------------------------------------------------------------------ 71
@idea(71, yes3(prec=0.70, lift=0.30, evp=15), ok='leg',
      idea='no ws60r in the condition, leg reading: any R1 extremum of the 5 lines known while ws30r is on the target side '
           'of 50 and its last cross of 50 towards the target has held through the first 30-min seam row at or after it '
           'plus 10 min (the idea 62 ws30r seam hold without the ws60r conditions)',
      lines=L5, extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: ws30r > 50 (trough) / < 50 (peak) with its last cross over / under 50 held through the '
                'first 30-min seam row at or after it plus 10 min.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.70, precision - base at level >= 0.30, events predicted >= 15 '
             'of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i71(d):
    h = line_seam_held(d, 'ws30r', 30)
    return multi(d, lambda e: h(at(e), e['kind']))


# ------------------------------------------------------------------------------------------------ 72
@idea(72, yes3(prec=0.95, lift=0.30, olift=0.05, evp=17, lead=170), ok='leg',
      idea='idea 68 + a ws15r far-side arm: ws60r on the far side of 50 inside the fence and ws15r out of the fence on the '
           'target side in its first stretch since ws60r last crossed 50 the other way',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 68 condition OR (trough -> 23 <= ws60r < 50 and ws15r > 77 in its first over-77 '
                'stretch since ws60r last crossed under 50; peak mirror).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.95, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted 17 of 17, median lead >= 170 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i72(d):
    a, b = c59(d), c63(d); w = d['ws60r']; f15 = first_oob_since_50(d, 'ws15r')
    def c(e):
        if a(e) or b(e): return True
        return ((23 <= w[at(e)] < 50) if e['kind'] == 'trough' else (50 < w[at(e)] <= 77)) and f15(at(e), e['kind'])
    return multi(d, c)


# ------------------------------------------------------------------------------------------------ 73
@idea(73, yes3(prec=0.99, lift=0.30, evp=17, lead=160), ok='next',
      idea='the idea 68 condition scored on the standard reading (correct when the next ws60r-to-oob is the predicted '
           'kind, no leg condition), so it sits on the same scale as ideas 26-50',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 59 condition OR idea 63 condition (standard reading: the prediction lasts until '
                'the next ws60r-to-oob)',
      yes_if='on both tables (standard reading): precision >= 0.99, precision - base at level >= 0.30, events predicted '
             '17 of 17, median lead >= 160 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i73(d):
    a, b = c59(d), c63(d)
    return multi(d, lambda e: a(e) or b(e))


def seam_held_n(d, nseams=2, kmin=10):
    """seam_held through nseams 60-min seam rows: t >= (the nseams-th 60-min seam row at or after the cross) + kmin."""
    w = d['ws60r']; wd, wu = cross_rows(w, 50, False), cross_rows(w, 50, True)
    sr = np.where(H.D.seam_in_row(d, 60))[0]; k = int(kmin // d['step'])
    def h(t, kind):
        wc = wu if kind == 'trough' else wd
        j = np.searchsorted(wc, t, side='right') - 1
        if j < 0:
            return False
        i = np.searchsorted(sr, wc[j], side='left') + nseams - 1
        return i < len(sr) and t >= sr[i] + k
    return h


# ------------------------------------------------------------------------------------------------ 74
@idea(74, yes3(prec=0.97, lift=0.30, olift=0.07, evp=17, lead=150), ok='leg',
      idea='idea 68 with the target-side arm held through TWO 60-min seams: the row is at least 10 min after the second '
           '60-min seam row at or after ws60r\'s last cross of 50 towards the target',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: (idea 57 condition AND the ws60r 50 cross towards the target held through the second '
                '60-min seam row at or after it plus 10 min) OR idea 63 condition.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.97, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.07, events predicted 17 of 17, median lead >= 150 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i74(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); h2 = seam_held_n(d, 2); b = c63(d)
    return multi(d, lambda e: (side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and h2(at(e), e['kind'])) or b(e))


def cross_on_seam(d, kmin=10):
    """h(t, kind): ws60r's last cross of 50 towards the target is ON a 60-min seam row (the seam jump carried it across)
    and t >= that row + kmin minutes."""
    w = d['ws60r']; wd, wu = cross_rows(w, 50, False), cross_rows(w, 50, True)
    on = H.D.seam_in_row(d, 60); k = int(kmin // d['step'])
    def h(t, kind):
        wc = wu if kind == 'trough' else wd
        j = np.searchsorted(wc, t, side='right') - 1
        return j >= 0 and bool(on[wc[j]]) and t >= wc[j] + k
    return h


# ------------------------------------------------------------------------------------------------ 75
@idea(75, yes3(prec=0.97, lift=0.30, olift=0.07, evp=15), ok='leg',
      idea='the seam jump carries the ws60r 50 cross: idea 57 + ws60r\'s last cross of 50 towards the target happened ON a '
           '60-min seam row (hh:00 row), and the row is at least 10 min after it',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 57 condition AND D.seam_in_row(d, 60) is True at the row of ws60r\'s last cross over '
                '(trough) / under (peak) 50 AND the known row is >= that row + 10 min.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.97, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.07, events predicted >= 15 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind')
def i75(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); h = cross_on_seam(d)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and h(at(e), e['kind']))


def run(n):
    meta, build = IDEAS[n]
    out = H.run3(build, ok=meta['ok'])
    short3(out, n)
    if '--events' in sys.argv:
        for k in ('1min', '3min'):
            print(k, ' '.join('%s%s:%s(%d/%d)' % (a[0][5:16], a[1][:2], None if a[2] is None else int(a[2]), a[3], a[4])
                              for a in H.per_event(out, k)))
    return out


if __name__ == '__main__':
    n = int(sys.argv[1])
    out = run(n)
    learned = sys.argv[sys.argv.index('--learned') + 1] if '--learned' in sys.argv else ''
    finish(n, out, '--write' in sys.argv, learned)
