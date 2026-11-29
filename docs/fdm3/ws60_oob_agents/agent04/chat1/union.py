"""Chat round 1 (agent04): unions of captured candidates (every prediction of either), scored with score.py's scorer.
The base of a union = the union of the members' base rows. IN-SAMPLE: the pairs were picked after the per-event table.
Run: python3 union.py C11+C41 C46+C41 ..."""
import json, os, sys
import score as S
HERE = os.path.dirname(os.path.abspath(__file__))


def load(cid):
    return json.load(open(os.path.join(HERE, 'preds', cid + '.json')))


def run(spec, quiet=False):
    mem = spec.split('+')
    G = [load(c) for c in mem]
    res = {}
    for k in ('1min', '3min'):
        P = [p for g in G for p in g[k]]; B = [p for g in G for p in g['b' + k]]
        s = S.score(k, P, B)
        res[k] = s
        if not quiet:
            print('| %s | %s | %d/%d = %.3f | %d/17 | %d/17 | %s | %.1f | %d | %d/%d | %.3f | %d/7 |' % (
                spec, k, s['C'], s['P'], s['prec'], s['evp'], s['called'], s['clead'], s['m17'], s['gw'], s['fig'][0],
                s['fig'][1], s['lvl'], s['held']))
    return res


if __name__ == '__main__':
    print('| union | table | C/P | evp | called | called lead | m17 | gaps with a wrong | first-in-gap | level base | held |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for a in sys.argv[1:]:
        run(a)
