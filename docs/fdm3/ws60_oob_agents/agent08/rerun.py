"""re-run earlier ledger ideas on the HIS 1129 rules (50-crossed events, base at ws60r level). Writes rerun.jsonl.
Usage: python3 rerun.py 4 5 6 ...   (no ledger entry is written; the idea and its yes_if are the ledger's)"""
import json, sys
import h8
OUT = h8.FOLDER + '/rerun.jsonl'
L = {e['n']: e for e in (json.loads(s) for s in open(h8.FOLDER + '/ledger.jsonl'))}
for n in map(int, sys.argv[1:]):
    cap = {}
    def CAP(N, idea, lines_, rule, cond, yes_if, fn_pred, fn_base, judge, script):
        cap.update(fn_pred=fn_pred, fn_base=fn_base, judge=judge, script=script)
    src = open('%s/i%02d.py' % (h8.FOLDER, n)).read().replace('h8.do(', 'CAP(')
    ns = {'__name__': '__main__', 'CAP': CAP}
    sys.argv = ['x']
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(src, 'i%02d.py' % n, 'exec'), ns)
    print('RERUN idea', n, ':', L[n]['idea'][:110])
    res = h8.run(n, cap['fn_pred'], cap['fn_base'])
    ok = bool(cap['judge'](res))
    print('  yes_if (as set in the ledger) on the new rules ->', 'yes' if ok else 'no')
    e = {'n': n, 'events_rule': '50-crossed', 'yes_if': L[n]['yes_if'], 'result_new_rules': 'yes' if ok else 'no',
         'script': cap['script']}
    for tb in ('1min', '3min'):
        r, b = res[tb]
        rr = h8.clean(r); rr['days_held'] = h8.held(r, b); e[tb] = rr
        e.setdefault('base', {})[tb] = {k: b.get(k) for k in ('predictions', 'correct', 'precision', 'level_rate',
                                                             'at_level', 'level_rate_day')}
    with open(OUT, 'a') as f:
        f.write(json.dumps(e) + '\n')
