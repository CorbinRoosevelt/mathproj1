"""cyclosplit: exact predictor for Kummer-slot zeros at t of small multiplicative order d.

Kummer slot n (1 <= n <= (p-3)/2) at t is S_n(t) = sum_{k=1}^{p-1} k^m t^k mod p, with m = p-1-2n EVEN.
In F_p[t]: sum_k k^m t^k = t(1-t)^{p-1-m} A_m(t)  (A_m Eulerian), and it equals Li_{-m}(t) up to units.
For even m, Li_{-m}(z) = -Li_{-m}(1/z), so at a root of unity of order d only ODD Dirichlet characters
mod d contribute:
   d = 4 : Li_{-m}(i)    ~ L(-m, chi_{-4})              ->  S_n = 0  iff  p | E_m        (Euler number)
   d = 3 : Li_{-m}(w)    ~ L(-m, chi_{-3})              ->  S_n = 0  iff  p | B_{m+1,chi_{-3}}
   d = 6 : Li_{-m}(-w^2) ~ (1+2^{m+1}) L(-m, chi_{-3})  ->  S_n = 0  iff  p | (1+2^{m+1}) B_{m+1,chi_{-3}}
This script checks the predictions against direct computation, for every p in a range."""
import sys, cypari2
pari = cypari2.Pari()
def gen_bern_chi3(k):          # B_{k,chi_{-3}} = 3^{k-1} (B_k(1/3) - B_k(2/3))
    return pari(f"3^({k}-1)*(subst(bernpol({k}),x,1/3)-subst(bernpol({k}),x,2/3))")
def euler_num(m):              # E_m via 2^m E_m(1/2) with Euler polynomial; use pari eulerfrac if present
    return pari(f"eulerfrac({m})")
def divides(p, q): q = pari(q); return int(pari(f"numerator({q}) % {p}")) == 0
lo, hi = int(sys.argv[1]), int(sys.argv[2])
mism = 0; checked = 0
for p in [int(q) for q in pari(f"primes([{lo},{hi}])")]:
    if p < 11: continue
    for d in (3, 4, 6):
        if (p-1) % d: continue
        ts = [t for t in range(2, p-1) if int(pari(f"znorder(Mod({t},{p}))")) == d]
        for t in ts:
            for n in range(1, (p-1)//2):
                m = p-1-2*n
                direct = sum(pow(k, m, p)*pow(t, k, p) for k in range(1, p)) % p == 0
                if d == 4: pred = divides(p, euler_num(m))
                elif d == 3: pred = divides(p, gen_bern_chi3(m+1))
                else: pred = divides(p, pari(f"(1+2^({m}+1))*{gen_bern_chi3(m+1)}"))
                checked += 1
                if direct != pred:
                    mism += 1
                    if mism <= 10: print("MISMATCH", p, d, t, n, m, direct, pred)
print(f"checked {checked} (p,t,n) cells with ord(t) in {{3,4,6}}; mismatches: {mism}")
