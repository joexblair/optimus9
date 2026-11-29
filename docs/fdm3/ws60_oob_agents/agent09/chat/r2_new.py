"""round 2 new candidates (agent09). Builds the members from their authors' own code (r2_build.py, full tables) and
scores the unions with r2_score.py's scorer, both tables. Read only.
  NEW1 = C52 OR C41c  (C52 = agent01 round-1 NEW2; C41c = C41 with agent04's causal running-median seam thresholds)
         lines ws3r ws10r ws15r ws30r ws60r (C1's set). It is C61 with C41 replaced by C41c.
  NEW2 = C32 OR C41c  (agent07 idea 95 OR C41c), lines ws3r ws10r ws15r ws30r, no ws60r read. It is C58 / C62 with
         C41 replaced by C41c.
python3 -B r2_new.py"""
import json, os, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
jobs = [[c, k, 'full'] for c in ('C52', 'C41c', 'C32') for k in ('1min', '3min')]
json.dump(jobs, open(os.path.join(HERE, 'r2_jobs_new.json'), 'w'))
subprocess.run([sys.executable, os.path.join(HERE, 'r2_runall.py'), os.path.join(HERE, 'r2_jobs_new.json'), os.path.join(HERE, 'r2_full'), '6'], check=True)
subprocess.run([sys.executable, '-B', os.path.join(HERE, 'r2_score.py'), 'C52|C41c', 'C32|C41c'], check=True, cwd=HERE)
