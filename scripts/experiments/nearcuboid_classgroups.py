"""2-parts of class groups of F = Q(i, sqrt D) for D from near-cuboids (edge / face / body type).
Input: files with a line 'ALL [D1, D2, ...]'."""
import sys, ast, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
for fn, label in zip(sys.argv[1::2], sys.argv[2::2]):
    Ds = ast.literal_eval(open(fn).read().split('ALL', 1)[1].strip())
    seen = set()
    for D in Ds:
        D0 = int(pari.core(abs(D)))
        if D0 in seen or D0 == 1: continue
        seen.add(D0)
        f = pari.polredbest(pari.polcompositum('x^2+1', 'x^2-%d' % D0)[0])
        cyc = [int(x) for x in pari.bnfinit(f, 1).bnf_get_cyc()]
        two = 1
        for x in cyc:
            while x % 2 == 0: two *= 2; x //= 2
        nram = len(pari.factor(D0)[0])
        print(f"{label:5} D={D0:>10} primes(D)={nram} Cl={cyc} 2-part={two}{'   <-- ODD CLASS NUMBER' if two == 1 else ''}", flush=True)
