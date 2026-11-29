"""steering only (sitting 2): re-score entries 8, 16, 22, 25 with the switch / repeat split, no ledger write."""
import common as C, h9, importlib, sys, io
for n in (8, 16, 22, 25):
    src = open(h9.FOLDER + 'idea%02d.py' % n).read().replace('C.go(E, f, b', 'OUT = h9.run("s%d" % E["n"], f, b, quiet=True) #')
    g = {}; exec(src, g)
    for k in ('1min', '3min'):
        r, b = g['OUT'][k]
        print(n, k, 'all %d/%d' % (r['correct'], r['predictions']), 'switch %d/%d' % tuple(r['switch']), 'repeat %d/%d' % tuple(r['repeat']), '| base switch %d/%d repeat %d/%d' % (*b['switch'], *b['repeat']))
