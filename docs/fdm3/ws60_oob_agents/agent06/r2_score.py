"""Chat round 2: score C51-C64 (and the causal unions) with the round-1 scorer (r1_score.score: a call lasts until the
next 50-crossed ws60r-to-oob), next to the numbers each author printed.

Sources: r1/preds_*.json (round-1 captures from the authors' code: C1, C16, C32, C41, C11 ...) and r2/preds_*.json
(r2_capture.py: C51, C52, C53, C56, C59, C63, C64, C41c, C41w).
Unions (a (row, kind) pair counts once), built as their authors state them:
  C54 = C1 + C16 + C41c     C55 = C1 + C41c           C57 = C16 + C41 + C1
  C58 = C32 + C41           C60 = C51 + C41           C61 = C52 + C41          C62 = C41 + C32
Causal forms of the unions that hold the whole-window C41 (my round-2 candidates):
  N60c = C51 + C41c         N61c = C52 + C41c (NEW1)   N62c = C32 + C41c (NEW2)
Run: python3 -B r2_score.py            -> r2_score.txt is written by the caller (tee)
"""
import glob
import json
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06')
import r1_score as S  # noqa: E402

ME = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06'
T = ('1min', '3min')
AUTH = {  # id: (C, P 1min), (C, P 3min), events 1min / 3min, median lead 1min / 3min (as listed in the round-2 task)
    'C51': ((338, 338), (240, 240), (17, 17), (477, 465)), 'C52': ((266, 266), (191, 191), (17, 17), (477, 465)),
    'C53': ((314, 314), (230, 230), (17, 17), (477, 465)), 'C54': ((282, 282), (217, 217), (17, 17), (536, 534)),
    'C55': ((183, 183), (133, 133), (17, 17), (536, 534)), 'C56': ((212, 216), (161, 165), (17, 17), (477, 462)),
    'C57': ((282, 282), (218, 218), (17, 17), (536, 534)), 'C58': ((100, 100), (76, 76), (16, 16), (378, 379.5)),
    'C59': ((212, 216), (161, 165), (17, 17), (477, 462)), 'C60': ((354, 354), (253, 253), (17, 17), (536, 534)),
    'C61': ((282, 282), (204, 204), (17, 17), (536, 534)), 'C62': ((100, 100), (76, 76), (16, 16), (378, 379.5)),
    'C63': ((338, 338), (240, 240), (17, 17), (477, 465)), 'C64': ((266, 266), (191, 191), (17, 17), (477, 465)),
    'C41': ((64, 64), (44, 44), (16, 15), (295, 309)), 'C47': ((380, 384), (266, 268), (17, 17), (477, 468)),
    'C12': ((203, 204), (153, 155), (17, 17), (486, 486)), 'C13': ((196, 197), (150, 152), (17, 17), (477, 462)),
    'C48': ((209, 213), (159, 161), (17, 17), (477, 462)), 'C11': ((399, 400), (276, 276), (17, 17), (486, 486)),
    'C1': ((158, 158), (116, 116), (17, 17), (477, 462)), 'C32': ((37, 37), (32, 32), (15, 15), (358, 357)),
}
UNIONS = {'C54': ('C1', 'C16', 'C41c'), 'C55': ('C1', 'C41c'), 'C57': ('C16', 'C41', 'C1'), 'C58': ('C32', 'C41'),
          'C60': ('C51', 'C41'), 'C61': ('C52', 'C41'), 'C62': ('C41', 'C32'),
          'N60c': ('C51', 'C41c'), 'N61c': ('C52', 'C41c'), 'N62c': ('C32', 'C41c')}


def load():
    P = {}
    for f in sorted(glob.glob(ME + '/r1/preds_*.json')) + sorted(glob.glob(ME + '/r2/preds_*.json')):
        P.update(json.load(open(f)))
    for u, mem in UNIONS.items():
        P[u] = {k: sorted({tuple(p) for m in mem for p in P[m][k]}) for k in T}
    return P


def stable_or_called(cid, s):
    """C58 / C62's authors print the called lead (start of the last unbroken correct run): r1_score's 'stab'."""
    return s['stab'] if cid in ('C58', 'C62') else s['lead1']


if __name__ == '__main__':
    P = load()
    ids = sys.argv[1:] or ['C51', 'C52', 'C53', 'C54', 'C55', 'C56', 'C57', 'C58', 'C59', 'C60', 'C61', 'C62', 'C63',
                           'C64', 'C41', 'C41c', 'C41w', 'C47', 'C12', 'C13', 'C48', 'C11', 'C1', 'C32',
                           'N60c', 'N61c', 'N62c']
    print('| id | table | C/P mine | C/P author | events mine / author | median lead mine / author | gaps with a wrong | '
          'm17 (stable lead, mean over 17) | days with a wrong | match |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for cid in ids:
        for ti, k in enumerate(T):
            s = S.score(k, P[cid][k])
            a = AUTH.get(cid)
            lead = stable_or_called(cid, s)
            if a:
                ok = (s['C'], s['P']) == a[ti] and s['ev'] == a[2][ti] and abs((lead or 0) - a[3][ti]) < 0.01
                ca, ea, la = '%d/%d' % a[ti], a[2][ti], a[3][ti]
            else:
                ok, ca, ea, la = None, '-', '-', '-'
            dw = sum(1 for x in S.DAYS if s['per_day'][x][1] and s['per_day'][x][0] < s['per_day'][x][1])
            print('| %s | %s | %d/%d | %s | %d / %s | %s / %s | %d | %.1f | %d | %s |' % (
                cid, k, s['C'], s['P'], ca, s['ev'], ea, lead, la, s['gaps'] - s['clean'], s['m17'], dw,
                {True: 'yes', False: 'NO', None: '-'}[ok]))
