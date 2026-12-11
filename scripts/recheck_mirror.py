"""Re-run the mirror certificate on every Selmer element of every 'mirror' class in a funnel JSON
(after the sp_to_pari fix) and report any class whose verdict changes.

    PYTHONPATH=. python3 scripts/recheck_mirror.py results/funnel100.json
"""
import json, sys
import multiprocessing as mp
from cuboid.model import Y_factors
from cuboid.mirror import certify_selmer_element


def check(item):
    key, elems = item
    c = tuple(map(int, key.split(',')))
    out = []
    for e in elems:
        cert = certify_selmer_element(Y_factors(c, tuple(e['u1']), tuple(e['ui'])))
        out.append((e['certificate'] is not None, cert is not None))
    return key, out


if __name__ == '__main__':
    R = json.load(open(sys.argv[1]))['classes']
    items = [(k, v['elements']) for k, v in R.items() if v['layer'] in ('mirror', 'open')]
    changed = 0
    with mp.get_context('spawn').Pool(4) as pool:
        for key, out in pool.imap_unordered(check, items):
            if any(a != b for a, b in out):
                changed += 1
                print('CHANGED', key, out, flush=True)
    print(len(items), 'classes rechecked;', changed, 'changed')
