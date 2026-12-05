"""Selmer-type local sieve for the Kummer descent of Strong Fermat at a prime p with h(Q(zeta_p)) = 1.

x + y*zeta = mu * (1-zeta)^d * gamma^p,  mu in U/U^p = <-zeta, fu_1..fu_r>,  d in {0,1}.
For each prime q != p, the p-th power residue symbols at the primes Q | q are homomorphisms,
so the twist -> symbol-vector map is linear (matrix M_q over Z/p).  The image of the
(x,y) mod q (projective points plus rational scalars) is a finite set S_q; an entry -1 marks
Q | x + y*zeta (symbol free).  A twist survives q iff M_q(twist) matches some element of S_q.
Then the p-adic test: unit a is a p-th power in Q_p(zeta) iff a^(p-1) = 1 mod lambda^(p+1).
Usage: python3 -I sfltsel.py p QMAX
"""
import sys, itertools, numpy as np, cypari2
pari = cypari2.Pari(); pari.allocatemem(4 * 10**9)
p, QMAX = int(sys.argv[1]), int(sys.argv[2])
pari(f"K = bnfinit(polcyclo({p},z),1); T = polcyclo({p},z); tu = K.tu[2]; fu = K.fu; r = #fu")
r = int(pari("r"))
pari("""setup(q) = PP = idealprimedec(K, q); MP = vector(#PP, i, nfmodprinit(K, PP[i]));
  HH = vector(#PP, i, my(o = nfmodpr(K, 1, MP[i])); ffprimroot(o)^((q^PP[i].f - 1)/%d))""".replace("%d", str(p)))
pari("""chi(q, a) = {my(v = vector(#PP), s); for(i=1,#PP, s = nfmodpr(K, a, MP[i]);
    if(s == 0, v[i] = -1, v[i] = fflog(s^((q^PP[i].f-1)/%d), HH[i], %d))); v}""".replace("%d", str(p)))
gens = ["tu"] + [f"fu[{i+1}]" for i in range(r)] + ["(1-z)"]
def chi(q, expr): return [int(c) for c in pari(f"chi({q}, Mod(lift({expr}), T))")]
# all twists
dims = [p] * (r + 1) + [2]
TW = np.array(list(itertools.product(*[range(n) for n in dims])), dtype=np.int64)
print(f"p={p} r={r} twists={len(TW)}", flush=True)
qs = [int(q) for q in pari(f"primes([2,{QMAX}])") if int(q) != p]
for q in qs:
    pari(f"setup({q})")
    M = np.array([chi(q, g) for g in gens], dtype=np.int64)          # (r+2) x g
    g_ = M.shape[1]
    lam = chi(q, f"Mod({int(pari(f'znprimroot({q})').lift())}, T)")  # rational scalar
    pts = [(1, y) for y in range(q)] + [(0, 1)]
    S = set()
    for (x, y) in pts:
        v = chi(q, f"{x} + {y}*z")
        for c in range(p):
            S.add(tuple(-1 if v[i] < 0 else (v[i] + c * lam[i]) % p for i in range(g_)))
    V = (TW @ M) % p
    keep = np.zeros(len(TW), dtype=bool)
    exact = {s for s in S if -1 not in s}
    base = np.array([p ** i for i in range(g_)], dtype=np.int64)
    keys = V @ base
    ek = np.array([np.dot(s, base) for s in exact], dtype=np.int64)
    keep |= np.isin(keys, ek)
    for s in S - exact:
        m = np.array([c >= 0 for c in s]); sv = np.array([max(c, 0) for c in s])
        keep |= np.all((V[:, m] == sv[m]), axis=1)
    TW = TW[keep]
    print(f"q={q} survivors={len(TW)}", flush=True)
    if len(TW) <= 4: break
# p-adic test on survivors
pari(f"pr = idealprimedec(K, {p})[1]")
out = []
for t in TW:
    expr = "*".join(f"({g})^{e}" for g, e in zip(gens, t))
    pari(f"m = Mod(lift({expr}), T)")
    ok = False
    for x in range(p * p):
        for y in range(p * p):
            if x % p == 0 and y % p == 0: continue
            if ((x + y) % p == 0) != (t[-1] == 1): continue
            if int(pari(f"nfeltval(K, lift((Mod({x}+{y}*z,T)/m)^{p-1} - 1), pr) >= {p+1}")):
                ok = True; break
        if ok: break
    out.append((tuple(int(a) for a in t), ok))
    print("twist", tuple(int(a) for a in t), "p-adically possible:", ok, flush=True)
for name, e in [("1", "1"), ("zeta", "z"), ("1+zeta", "1+z")]:
    v = pari(f"bnfisunit(K, {e})"); print(name, "class (fu exps..., tors exp):", [int(a) for a in v])
