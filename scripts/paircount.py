"""T2(p) = #{(m, t) : t generic, S_m(t) = S_m(1-t) = 0}, over even m in [2, p-3].
Triple coincidences are a subset of these. If T2(p) < p/4 + 0.92 p/ln p, then case (G) of
notes/orbit-decomposition.md holds at p. Heuristic: E[T2] ~ (p/2) p (1/p)^2 = 1/2 (counting ordered t)."""
import sys, numpy as np
def run(p):
    k = np.arange(1, p, dtype=np.int64); ts = list(range(2, p-1))
    T = np.array([[pow(t, int(x), p) for x in k] for t in ts], dtype=np.int64)
    ms = list(range(2, p-2, 2))
    M = np.array([[pow(int(x), m, p) for x in k] for m in ms], dtype=np.int64)
    Z = ((T @ M.T) % p) == 0; idx = {t: i for i, t in enumerate(ts)}
    tot = 0
    for t in ts:
        if t in (2, (p+1)//2, p-1) or (t*t-t+1) % p == 0: continue
        u = (1-t) % p
        if u in idx: tot += int((Z[idx[t]] & Z[idx[u]]).sum())
    return tot
for p in [int(a) for a in sys.argv[1:]]:
    print(p, run(p), flush=True)
