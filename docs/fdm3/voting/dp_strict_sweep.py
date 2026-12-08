"""dp_strict_sweep.py: his 2026-12-08 *"the most strict/most restrictive mech that produces my example"* - every combination
of the 'dp-honor-htf-1r-rev' readings, through walk_window.select (the driver), both trades, 2026-08-29 .. 2026-09-03.
usage: W_FDM3_EXPERIMENT=1 W_FDM3_DP_HONOR_EVERY=. W_FDM3_DP_HONOR_LINES=. W_FDM3_DP_HONOR_USES=. W_FDM3_DP_HONOR_REF=.
       dp_strict_sweep.py long|short -> one line of json"""
import sys, json
SIDE = {'long': 1, 'short': -1}[sys.argv[1]]
exec(open('walk_window.py').read())
kept, conv, dp = select('2026-08-29 00:00:00', '2026-09-03 23:59:30')
print(json.dumps(dict(side=sys.argv[1], every=WK.DP_HONOR_EVERY, lines=WK.DP_HONOR_LINES, uses=WK.DP_HONOR_USES, ref=WK.DP_HONOR_REF,
                      kept=[k[0] for k in kept], dp=dp)))
