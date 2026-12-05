"""Coefficient profile of the polynomial f_t in F_p[X] with f_t(k) = t^k for k = 0..p-1.
For k in F_p^*, the coefficient of X^j (1 <= j <= p-1) is -sum_{k=1}^{p-1} k^{-j} t^k (mod p),
which is the Mirimanoff-type sum; only the zero pattern matters here.
Reports, over t = 2..p-1: min total zero count Z, min even nonzero count N, and the average,
compared with p/4 and sqrt(p)."""
import sys, numpy as np
def run(p):
    k = np.arange(1, p, dtype=np.int64)
    # M[j,k] = k^{(p-1-j) mod (p-1)} for j=1..p-1
    M = np.ones((p-1, p-1), dtype=np.int64)
    kinv = np.array([pow(int(x), p-2, p) for x in k], dtype=np.int64)
    row = np.ones(p-1, dtype=np.int64)
    for j in range(1, p):
        row = row * kinv % p          # k^{-j}
        M[j-1] = row
    T = np.array([[pow(t, int(x), p) for x in k] for t in range(2, p)], dtype=np.int64)  # (p-2) x (p-1)
    C = (T @ M.T) % p                  # C[t, j-1] = sum k^{-j} t^k
    zeros = (C == 0)
    evenj = np.arange(1, p) % 2 == 0
    evenj[-1] = False                  # drop j = p-1 (that is the constant/top degree; it is not a Kummer slot)
    Zall = zeros.sum(1)
    Neven = (~zeros[:, evenj]).sum(1)
    slots = evenj.sum()
    return slots, Zall, Neven
for p in [int(a) for a in sys.argv[1:]]:
    slots, Z, N = run(p)
    Nt = {t: int(N[t-2]) for t in range(2, p)}
    del Nt[p-1]                        # t = -1: the even part vanishes identically (degenerate, x = y)
    inv = lambda a: pow(a, p-2, p)
    def orbit(t): return {t, inv(t), (1-t) % p, inv((1-t) % p), t*inv((t-1) % p) % p, (t-1)*inv(t) % p} - {0, 1}
    orbmax = {t: max(Nt.get(u, 0) if u != p-1 else 0 for u in orbit(t)) for t in Nt}
    t_worst = min(Nt, key=Nt.get); N = np.array(list(Nt.values()))
    om = min(orbmax.values())
    print(f"p={p:4d} slots={slots:4d} maxZeros(all j)={Z.max():3d} minN_even={N.min():4d} (t={t_worst}) "
          f"deficit={slots-N.min():3d} orbitMaxMin={om:4d} avgDeficit={slots-N.mean():.2f} p/4={p/4:.1f} sqrt(p)={p**.5:.1f}", flush=True)
