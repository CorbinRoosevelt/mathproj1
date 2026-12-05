"""Check, for small p and all t in F_p^* \\ {1}, that the complex sums
   G(j) = sum_{x in F_p^*} omega(x)^(-j) * (xi^l(x) + xi^l(-x)),   j even,
with xi = Teichmuller lift of t (a (p-1)-th root of unity) and omega the Teichmuller character,
never vanish exactly; and record the Parseval product bound vs the number of zeros mod p."""
import cmath, math, sys
def prim_root(p):
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in {q for q in range(2, p) if (p-1) % q == 0 and all(q % r for r in range(2, int(q**.5)+1))}):
            return g
def run(p):
    g = prim_root(p)
    log = {pow(g, k, p): k for k in range(p-1)}           # discrete log
    zeta = lambda k: cmath.exp(2j*math.pi*k/(p-1))        # omega(g^k) = zeta(k)
    worst = (1e9, None)
    for t in range(2, p):
        a = log[t]                                         # xi = zeta(a)
        Zmodp = 0; minabs = 1e9
        for j in range(0, p-1, 2):
            s = 0
            for x in range(1, p):
                lx, lmx = x, p - x                         # integer lifts of x and -x
                s += zeta(-j*log[x]) * (zeta(a*lx) + zeta(a*lmx))
            minabs = min(minabs, abs(s))
            # mod p value: sum x^{-j} (t^x + t^{p-x})
            v = sum(pow(x, (p-1-j) % (p-1), p) * (pow(t, x, p) + pow(t, p-x, p)) for x in range(1, p)) % p
            if v == 0 and j != 0: Zmodp += 1
        if minabs < worst[0]: worst = (minabs, t)
    return worst
for p in [int(a) for a in sys.argv[1:]]:
    w = run(p)
    print(f"p={p}: min |G(j)| over all t, even j = {w[0]:.4f} (t={w[1]})", flush=True)
