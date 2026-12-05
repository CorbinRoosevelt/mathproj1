"""Class-number obstruction for t = -x/y of small order d in {3,4,6}.

A first-case solution with ord(t) = d needs, for every Kummer slot n = 1..(p-3)/2,
   p | B_{2n}   or   p | B_{p-2n,chi}*(Euler factor)        (chi = chi_{-3} for d=3,6; chi_{-4} for d=4)
(scripts/cyclosplit.py verifies the second condition exactly). By the Kummer congruence
B_{k,chi}/k = B_{1, chi omega^{k-1}} mod p, each such n puts a factor p into a DISTINCT factor B_{1,psi}
of h^-(Q(zeta_{fp})), f = 3 or 4. Hence
   i(p) + i_chi(p) + e(p) >= (p-3)/2,   where i + i_chi <= v_p(h^-(Q(zeta_{fp}))) <= log_p h^-(Q(zeta_{fp})),
and e(p) counts Euler-factor zeros (only for d = 6: #{n : 2^{2n-1} = -1 mod p}).
The script computes log_p h^-(Q(zeta_{fp})) exactly (as a real number, from the B_{1,chi}) and the margin
   margin = (p-3)/2 - e(p) - log_p h^-(Q(zeta_{fp})).
margin > 0 means that order d is impossible for a first-case solution at this p."""
import sys, cmath, math
def primroot(p):
    fac = [q for q in range(2, p) if (p-1) % q == 0 and all(q % r for r in range(2, int(q**.5)+1))]
    return next(g for g in range(2, p) if all(pow(g, (p-1)//q, p) != 1 for q in fac))
def logh_minus(p, f):
    """log h^- of Q(zeta_{f p}), f in {1,3,4}, using h^- = Q w prod_{chi odd} (-1/2 B_{1,chi*})."""
    N = f*p; g = primroot(p); dlog = {pow(g, k, p): k for k in range(p-1)}
    chi_f = {1: lambda a: 1, 3: lambda a: [0, 1, -1][a % 3], 4: lambda a: [0, 1, 0, -1][a % 4]}[f]
    tot = 0.0
    for j in range(p-1):                               # omega^j
        for use_f in ([False, True] if f > 1 else [False]):
            par = (j % 2) ^ (1 if use_f else 0)       # chi_{-3}, chi_{-4} are odd
            if par != 1: continue
            if j == 0 and not use_f: continue          # trivial character is even anyway
            cond = (p if j else 1) * (f if use_f else 1)
            s = 0
            for a in range(1, cond):
                if math.gcd(a, cond) != 1: continue
                v = (cmath.exp(2j*math.pi*j*dlog[a % p]/(p-1)) if j else 1) * (chi_f(a) if use_f else 1)
                s += v*a
            B1 = s/cond
            tot += math.log(abs(B1)/2)
    Q = 1 if f == 1 else 2
    w = 2*N if N % 2 else N
    return tot + math.log(Q*w)
for p in [int(a) for a in sys.argv[1:]]:
    for d, f in ((3, 3), (6, 3), (4, 4)):
        if (p-1) % d: continue
        e = 0
        if d == 6: e = sum(1 for n in range(1, (p-1)//2) if pow(2, 2*n-1, p) == p-1)
        L = logh_minus(p, f)/math.log(p)
        print(f"p={p:5d} d={d}: slots={(p-3)//2:5d} e={e:3d} log_p h^-(Q(zeta_{f}p))={L:9.2f} "
              f"margin={(p-3)/2 - e - L:8.2f}", flush=True)
