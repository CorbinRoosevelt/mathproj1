"""Which isogeny degrees n (mod 8) survive the level-8 'centralizer' constraints?

theta = alpha^{-1} o phi on E[8] (alpha = complex conjugation E[8] -> Ebar[8]):
  * commutes with the Galois image H = {I + 4A : A in V} (V a subspace of M_2(F_2));
  * det(theta) = -n  (alpha inverts the Weil pairing, phi multiplies it by n);
  * tr(theta) = 0    (theta is the restriction of z -> a*conj(z) on C/L);
For odd n, theta is invertible.  We list the odd n mod 8 for which such theta exist, for the
full image V = M_2(F_2) and for every subspace V whose determinant character is nontrivial
(K(zeta_8) = K(sqrt 2) is inside K(E[8]), so some A has trace 1).
"""
import itertools
M = 8
def mul(a, b):
    return ((a[0]*b[0]+a[1]*b[2]) % M, (a[0]*b[1]+a[1]*b[3]) % M, (a[2]*b[0]+a[3]*b[2]) % M, (a[2]*b[1]+a[3]*b[3]) % M)
GL = [m for m in itertools.product(range(M), repeat=4) if (m[0]*m[3]-m[1]*m[2]) % 2]
F2 = list(itertools.product(range(2), repeat=4))
def span(gens):
    S = {(0, 0, 0, 0)}
    for g in gens:
        S |= {tuple((x+y) % 2 for x, y in zip(s, g)) for s in S}
    return frozenset(S)
subspaces = set()
for k in range(0, 5):
    for gens in itertools.combinations(F2, k):
        subspaces.add(span(gens))
def allowed(V):
    H = [tuple((d + 4*a) % M for d, a in zip((1, 0, 0, 1), A)) for A in V]
    ns = set()
    for t in GL:
        if (t[0] + t[3]) % M:
            continue
        if all(mul(t, h) == mul(h, t) for h in H):
            ns.add((-(t[0]*t[3]-t[1]*t[2])) % M)
    return sorted(ns)
full = frozenset(F2)
print("full image M_2(F_2): odd n mod 8 allowed =", allowed(full))
res = {}
for V in subspaces:
    if not any((A[0] + A[3]) % 2 for A in V):
        continue
    res.setdefault(tuple(allowed(V)), []).append(len(V))
for k, v in sorted(res.items()):
    print("allowed", k, "for", len(v), "subspaces of sizes", sorted(set(v)))


# ---- even degree: phi cyclic of degree n = 2^a * m (m odd); on E[8], theta = alpha^{-1} phi has
# kernel ker(phi) & E[8], cyclic of order 2^min(a,3); theta^2 = n (rho^2 = [n]); tr = 0; det = -n.
def kernel_size(t):
    return sum(1 for v in itertools.product(range(M), repeat=2)
               if ((t[0]*v[0]+t[1]*v[1]) % M, (t[2]*v[0]+t[3]*v[1]) % M) == (0, 0))
def is_cyclic_kernel(t):
    ker = [v for v in itertools.product(range(M), repeat=2)
           if ((t[0]*v[0]+t[1]*v[1]) % M, (t[2]*v[0]+t[3]*v[1]) % M) == (0, 0)]
    # cyclic iff some element generates it
    return any(len({((k*v[0]) % M, (k*v[1]) % M) for k in range(M)}) == len(ker) for v in ker)
ALLM = list(itertools.product(range(M), repeat=4))
def allowed_even(V):
    H = [tuple((d + 4*a) % M for d, a in zip((1, 0, 0, 1), A)) for A in V]
    out = set()
    for t in ALLM:
        if (t[0] + t[3]) % M:
            continue
        if not all(mul(t, h) == mul(h, t) for h in H):
            continue
        n = (-(t[0]*t[3]-t[1]*t[2])) % M
        if n % 2:
            continue
        if mul(t, t) != (n, 0, 0, n):
            continue
        ks = kernel_size(t)
        if not is_cyclic_kernel(t):
            continue
        out.add((n, ks))
    return sorted(out)
print("even degree, full image: (n mod 8, |ker theta|) allowed =", allowed_even(full))
res_even = {}
for V in sorted(subspaces, key=len):
    if not any((A[0] + A[3]) % 2 for A in V):
        continue
    a = allowed_even(V)
    res_even.setdefault(tuple(a), []).append(len(V))
for k, v in sorted(res_even.items(), key=lambda kv: len(kv[0])):
    print("even allowed", k, "for", len(v), "subspaces of sizes", sorted(set(v)))
