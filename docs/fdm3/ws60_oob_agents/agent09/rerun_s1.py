"""re-run sitting-1 ideas 1..25 on the 50-crossed events with the base at ws60r level (HIS 1129 changes). Not ledger
entries: the numbers a top-5 needs. Writes agent09/rerun_s1.jsonl, prints one line per idea per table."""
import json, h9, common as C
out = open(h9.FOLDER + 'rerun_s1.jsonl', 'w')
for n in range(1, 26):
    src = open(h9.FOLDER + 'idea%02d.py' % n).read()
    src = src.replace('C.go(E, f, b', 'OUT = h9.run("r%d" % E["n"], f, b, quiet=True); YF = (None').replace('h9.run(\'n%02d\'', 'h9.run(\'n%02d\'')
    g = {}
    try:
        exec(src, g)
    except Exception as ex:
        print(n, 'ERR', ex); continue
    O = g['OUT']
    line = [str(n)]
    rec = {'n': n}
    for k in ('1min', '3min'):
        r, b = O[k]
        rec[k] = r; rec['base_' + k] = b
        line.append('%s %d/%d=%s base@lvl %s ev %d/%d lead %s held %d sw %d/%d' % (k, r['correct'], r['predictions'], r['precision'], b['precision_at_level'], r['events_predicted'], r['events'], r['median_lead_min'], r['days_held'], *r['switch']))
    out.write(json.dumps(rec) + '\n')
    print(' | '.join(line))
