"""Control for docs/19 Prop 3: genera of Hecke-graph curves on B and of their images on Z_{8,r}.
Genus of X(8)/H for H < PSL2(Z/8): g = 1 + n/12 - e2/4 - e3/3 - einf/2 on cosets PSL2(Z/8)/H.
Curves on B: D_alpha = X(8)/C_G(alpha), G = ker(SL2(Z/8)->SL2(Z/4)) (Kani: g<=1 iff ord(alpha)|8).
Images on Z_{8,r}: X(8)/H_beta, H_beta = {g in PSL: beta g beta^-1 = +-g}, beta = alpha^-1 * diag(1,r)."""
from itertools import product
from collections import Counter
N = 8
def mul(a, b):
    return ((a[0]*b[0]+a[1]*b[2]) % N, (a[0]*b[1]+a[1]*b[3]) % N, (a[2]*b[0]+a[3]*b[2]) % N, (a[2]*b[1]+a[3]*b[3]) % N)
def det(a): return (a[0]*a[3]-a[1]*a[2]) % N
def neg(a): return tuple((-x) % N for x in a)
def canon(a): return min(a, neg(a))          # PSL representative
def inv(a):
    d = det(a); di = pow(d, -1, N)
    return ((a[3]*di) % N, (-a[1]*di) % N, (-a[2]*di) % N, (a[0]*di) % N)
SL = [a for a in product(range(N), repeat=4) if det(a) == 1]
PSL = sorted({canon(a) for a in SL}); assert len(PSL) == 192
I = (1, 0, 0, 1); S = (0, N-1, 1, 0); T = (1, 1, 0, 1); ST = mul(S, T)
G = [a for a in PSL if all((x - y) % 4 == 0 for x, y in zip(a, I)) or all((x + y) % 4 == 0 for x, y in zip(a, I))]
assert len(G) == 8, len(G)
def genus(H):
    Hs = set(H); n = 192 // len(Hs)
    cos = {}; reps = []
    for g in PSL:
        key = frozenset(canon(mul(g, h)) for h in Hs)
        if key not in cos: cos[key] = len(reps); reps.append(g)
    assert len(reps) == n
    def act(m):
        return [cos[frozenset(canon(mul(mul(m, g), h)) for h in Hs)] for g in reps]
    def cycles(p):
        seen = set(); c = []
        for i in range(n):
            if i in seen: continue
            L = 0; j = i
            while j not in seen: seen.add(j); j = p[j]; L += 1
            c.append(L)
        return c
    e2 = sum(1 for L in cycles(act(S)) if L == 1); e3 = sum(1 for L in cycles(act(ST)) if L == 1)
    einf = len(cycles(act(T)))
    g = 1 + n/12 - e2/4 - e3/3 - einf/2
    return round(g), (n, e2, e3, einf)
def order(a):
    k, x = 1, canon(a)
    while x != canon(I): x = canon(mul(x, a)); k += 1
    return k
assert genus([canon(I)])[0] == 5        # X(8) has genus 5
# classes of alpha up to conjugation by G (curves on B) -- iterate all alpha, dedupe by (genus, image data)
res = Counter(); bad = []
for al in PSL:
    CG = [g for g in G if canon(mul(mul(g, al), inv(g))) == canon(al)]
    gD, _ = genus(CG)
    if gD > 1: continue
    row = [order(al), gD]
    for r in (1, 3, 5, 7):
        beta = mul(inv(al), (1, 0, 0, r))
        H = [g for g in PSL if canon(mul(mul(beta, g), inv(beta))) == canon(g)]
        gC, data = genus(H); row += [gC]
        if r in (3, 5) and gD == 1 and gC == 1: bad.append((al, r))
    res[tuple(row)] += 1
print("columns: ord(alpha), g(D on B), g(image on Z_{8,1}), Z_{8,3}, Z_{8,5}, Z_{8,7}  : #alpha")
for k, v in sorted(res.items()): print(k, ":", v)
# Kani control: genus<=1 iff ord|8
ok = all((genus([g for g in G if canon(mul(mul(g, a), inv(g))) == canon(a)])[0] <= 1) == (8 % order(a) == 0) for a in PSL)
print("Kani control (g(D_alpha)<=1 <=> ord(alpha)|8):", ok)
print("K3 prediction violations (elliptic D with genus-1 image on Z_{8,3} or Z_{8,5}):", len(bad))
