"""probe: the seam jump on the tables (steering print only)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import numpy as np, data as D
for w in ('1min', '3min'):
    d = D.load(w)
    for L, tf in (('ws10r', 10), ('ws15r', 15), ('ws30r', 30)):
        x = d[L]; s = D.seam_in_row(d, tf); m = D.minutes_since_seam(d, tf)
        dx = np.abs(np.diff(x, prepend=x[0]))
        # post-jump direction: r0 = seam row, r10 = last row with minutes since seam <= 10 (or tf-1 if tf<=10)
        lim = min(10, tf - 0.5)
        seams = np.flatnonzero(s)
        agree = tot = 0
        for r0 in seams:
            r = r0
            while r + 1 < len(x) and m[r + 1] <= lim and not s[r + 1]: r += 1
            nxt = seams[seams > r0]
            if not len(nxt) or r == r0: continue
            r1 = nxt[0] - 1   # last row before the next seam = the bar's last read
            pj = np.sign(x[r] - x[r0]); bar = np.sign(x[r1] - x[r0])
            if pj and bar: tot += 1; agree += int(pj == bar)
        print(w, L, 'seam-row |step| median %.2f vs off %.3f' % (np.median(dx[s]), np.median(dx[~s])),
              '| post-jump dir (to %.0f min) agrees with the bar-end dir: %d/%d' % (lim, agree, tot))
