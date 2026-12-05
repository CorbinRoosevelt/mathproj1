"""General cyclosplit: for t in F_p of order d and even m in [2, p-3],
    sum_{k=1}^{p-1} k^m t^k  ==  (t-1) d^m/(m+1) * sum_{j=0}^{d-1} t^j B_{m+1}(j/d)   (mod p).
Checks it for every t (every order d), with exact Bernoulli polynomials reduced mod p."""
import sys, cypari2
pari = cypari2.Pari()
def check(p):
    bad = 0; n = 0
    for m in range(2, p-2, 2):
        B = pari(f"bernpol({m+1})")
        for t in range(2, p):
            d = int(pari(f"znorder(Mod({t},{p}))"))
            direct = sum(pow(k, m, p)*pow(t, k, p) for k in range(1, p)) % p
            s = pari(f"Mod(({t}-1)*{d}^{m}/({m+1})*sum(j=0,{d}-1,{t}^j*subst({B},x,j/{d})),{p})")
            bad += int(pari(f"lift({s})")) != direct; n += 1
    return n, bad
for p in [int(a) for a in sys.argv[1:]]:
    print(p, *check(p))
