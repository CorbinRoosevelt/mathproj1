"""Run the MW sieve and report, at each modulus, how many surviving cosets lie over each element of the
level-2 Selmer set (matched through Kummer classes on E_A and E_B).  Elements whose cosets all die are
eliminated; elements containing a known point must keep at least one coset.

    PYTHONPATH=. python3 scripts/sieve_by_element.py 14,33,65 ...
"""
import sys, importlib.util, itertools
import numpy as np
from cuboid.descent import selmer_set
spec = importlib.util.spec_from_file_location('kc', __file__.replace('sieve_by_element.py', 'mw_kummer_check.py'))
kc = importlib.util.module_from_spec(spec); spec.loader.exec_module(kc)
mws = kc.mws
pari = kc.pari


def run(c, steps):
    c1, c2, c3 = c
    dA, dB = c1 * c2, c1 * c3
    S = selmer_set(c)
    _, imA = kc.image_classes(dA * dA, (0, dA), [(0, -dA), (0, 0)])
    _, imB = kc.image_classes(-dB * dB, (dB, 0), [(-dB, 0), (0, 0)])
    mws.HISTORY.clear()
    mws.sieve(c, steps=steps)
    nA = len(imA)

    def element_of(vec):
        v = [int(x) % 2 for x in vec]
        clA = pari(1)
        for b, g in zip(v[:nA], imA):
            if b:
                clA = clA * g
        clB = pari(1)
        for b, g in zip(v[nA:], imB):
            if b:
                clB = clB * g
        hits = [k for k, (bits, u1, ui) in enumerate(S)
                if kc.is_sq(clA * pari(dA) * kc.kel(ui)) and kc.is_sq(clB * pari(dB) * kc.kel(u1))]
        return hits[0] if hits else -1

    for M, cand, tor in mws.HISTORY:
        counts = {}
        cache = {}
        for vec in cand:
            key = tuple(int(x) % 2 for x in vec)
            if key not in cache:
                cache[key] = element_of(vec)
            counts[cache[key]] = counts.get(cache[key], 0) + 1
        print('   modulus %d: cosets per Selmer element %s' % (M, dict(sorted(counts.items()))), flush=True)
    return S


if __name__ == '__main__':
    for a in sys.argv[1:]:
        c = tuple(map(int, a.split(',')))
        print(a, flush=True)
        run(c, steps=(2, 2, 2, 3, 2, 5))
