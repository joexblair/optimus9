"""append the idea block in argv[1] (a file) to ideas4.py, before the __main__ guard."""
import sys
p = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06/ideas4.py'
s = open(p).read(); b = open(sys.argv[1]).read()
g = "\n\nif __name__ == '__main__':"
assert g in s
s = s.replace(g, '\n\n' + b.strip('\n') + '\n' + g)
open(p, 'w').write(s)
