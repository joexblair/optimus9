"""run: python3 run3.py N [bank 'learned text'] -> runs ideas3.IDEAS[N] on both tables; bank appends the entry."""
import sys

import h3
import ideas3

if __name__ == '__main__':
    n = int(sys.argv[1])
    h3.run(n, ideas3.IDEAS[n](), 'ideas3.py::i%02d' % n, sys.argv[2:])
