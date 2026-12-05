"""Unconditional (Hadamard/AM-GM) upper bound for log h^-(Q(zeta_{fp})), f in {3,4}, and the resulting
margin for the small-order theorem.
For a family F of odd characters psi (the same parity, conductor c_F), the AM-GM inequality gives
    prod_{psi in F} |B_{1,psi}| <= (mean_{psi in F} |B_{1,psi}|^2)^{|F|/2},
and the mean is computed EXACTLY by orthogonality: sum over psi = chi*omega^j (j of fixed parity) of
|sum_a psi(a) a|^2 equals (p-1)/2 * sum_{a,b: a = +-b mod p} (+-1) chi(a) conj(chi(b)) a b  (a, b coprime to c_F).
Families for N = f p:  F1 = {omega^j : j odd}  (conductor p; this gives the h^-_p part),
                       F2 = {chi_f omega^j : j even, j != 0} (conductor f p), plus chi_f itself (B_1 = -1/3 or -1/2).
h^- = Q w prod (|B_1|/2). So log h^- <= log(Q w) + sum_F (|F|/2) log(mean_F/4) + log(|B_{1,chi_f}|/2)."""
import sys, math
def chi(f, a): return {3: [0, 1, -1], 4: [0, 1, 0, -1]}[f][a % f]
def fam_sum(p, cond, chif, sign):
    # sum_{a,b in [1,cond), gcd(ab,cond)=1, a = b mod p} chif(a)chif(b) a b  - sign * same with a = -b mod p
    s = 0
    for a in range(1, cond):
        if math.gcd(a, cond) != 1: continue
        ca = chif(a)
        for b in range(a % p, cond, p):
            if b and math.gcd(b, cond) == 1: s += ca*chif(b)*a*b
        for b in range((-a) % p, cond, p):
            if b and math.gcd(b, cond) == 1: s -= sign*ca*chif(b)*a*b
    return s
def bound(p, f):
    # F1: omega^j, j odd: odd projector => (a=b) - (a=-b); weight (p-1)/2; count (p-1)/2
    S1 = (p-1)/2*fam_sum(p, p, lambda a: 1, 1); n1 = (p-1)//2
    mean1 = S1/n1/p**2
    # F2: chi_f omega^j, j even, all j (including j = 0, removed below): chi_f odd, omega^j even => psi odd.
    # even projector over j: (a=b) + (a=-b)
    S2 = (p-1)/2*fam_sum(p, f*p, lambda a: chi(f, a), -1)
    # remove j = 0 term |sum_{a mod fp, (a,fp)=1} chi_f(a) a|^2 (it is imprimitive, not in h^- as such)
    s0 = sum(chi(f, a)*a for a in range(1, f*p) if math.gcd(a, f*p) == 1)
    n2 = (p-1)//2 - 1
    mean2 = (S2 - s0*s0)/n2/(f*p)**2
    B1chif = {3: 1/3, 4: 1/2}[f]
    Q, w = 2, (2*f*p if (f*p) % 2 else f*p)
    return math.log(Q*w) + n1/2*math.log(mean1/4) + n2/2*math.log(mean2/4) + math.log(B1chif/2)
def primes(a, b): return [n for n in range(max(a, 5), b) if all(n % d for d in range(2, int(n**.5)+1))]
worst = {}
lo, hi, step = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1
for p in primes(lo, hi)[::step]:
    for d, f in ((3, 3), (6, 3), (4, 4)):
        if (p-1) % d: continue
        e = sum(1 for n in range(1, (p-1)//2) if pow(2, 2*n-1, p) == p-1) if d == 6 else 0
        L = bound(p, f)/math.log(p)
        m = (p-3)/2 - e - L
        if d not in worst or m < worst[d][0]: worst[d] = (m, p, e, L)
        if m <= 0: print("NONPOSITIVE", p, d, e, L, m)
for d in sorted(worst): print(f"d={d}: min margin {worst[d][0]:.2f} at p={worst[d][1]} (e={worst[d][2]}, bound log_p h^- <= {worst[d][3]:.2f})")
