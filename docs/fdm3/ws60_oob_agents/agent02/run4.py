"""run: python3 run4.py N [bank 'learned text'] -> runs ideas4.IDEAS[N] on both tables; bank appends the entry.
Prints the missed events too (h4.miss_report)."""
import sys

import h2
import h3
import h4
import ideas4

if __name__ == '__main__':
    n = int(sys.argv[1])
    entry, res, bases = h3.run(n, ideas4.IDEAS[n](), 'ideas4.py::i%02d' % n, sys.argv[2:])
    for k in ('1min', '3min'):
        print('  missed', k, h4.miss_report(h2.load(k), [(T, kk) for T, ok, kk in res[k]['rows_ok']]))
