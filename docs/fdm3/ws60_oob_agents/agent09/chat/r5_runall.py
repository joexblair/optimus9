"""round 5: run r3_build.py for many (cid, table, cut) jobs in parallel (one process each). Read only.
python3 r2_runall.py <jobs.json> <outdir> [workers]   jobs.json = [[cid, table, cut_ts|full], ...]"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
jobs = json.load(open(sys.argv[1])); out = os.path.abspath(sys.argv[2]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 8
os.makedirs(out, exist_ok=True)


def one(j):
    cid, tab, cut = j
    tag = '%s_%s_%s' % (cid, tab, cut.replace(' ', 'T').replace(':', ''))
    f = os.path.join(out, tag + '.json')
    if os.path.exists(f):
        return tag, 0
    r = subprocess.run([sys.executable, '-B', os.path.join(HERE, 'r5_build.py'), cid, tab, cut, f],
                       capture_output=True, text=True, cwd=HERE)
    if r.returncode:
        open(os.path.join(out, tag + '.err'), 'w').write(r.stdout[-3000:] + r.stderr[-3000:])
    return tag, r.returncode


with ThreadPoolExecutor(W) as ex:
    bad = [t for t, rc in ex.map(one, jobs) if rc]
print('jobs', len(jobs), 'failed', len(bad), bad[:10])
