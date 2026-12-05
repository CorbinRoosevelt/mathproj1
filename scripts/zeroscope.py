"""zeroscope: catalogue every 'accident' A_m(t) = 0 mod p (equivalently phi_m(t) = 0) for EVEN m = p-1-2n in [2, p-3] (Kummer slot n; corrected parity),
t in F_p \\ {0, 1, -1}, and test it against structural features:
  - d = ord(t)                    (does small order attract zeros?)
  - irregular slots               (is A_{p-2n}(t) = 0 correlated with p | B_{2n}?)
  - m-profile                     (per m: #roots of A_m in F_p vs the Chebotarev expectation of about 1)
  - S3-orbit coupling             (do zeros at t force zeros at 1-t, t/(t-1)?)
Usage: python3 scripts/zeroscope.py PMIN PMAX"""
import sys, numpy as np, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9, silent=True) if hasattr(pari,'allocatemem') else None
PMIN, PMAX = int(sys.argv[1]), int(sys.argv[2])
BERN = {k: pari(f"bernfrac({k})") for k in range(2, PMAX, 2)}
def primes(a, b): return [int(q) for q in pari(f"primes([{a},{b}])")]
def ordmod(t, p): return int(pari(f"znorder(Mod({t},{p}))"))
stats = dict(cells=0, zeros=0, irr_cells=0, irr_zeros=0, orbit_pairs=0, orbit_pair_exp=0.0)
bydiv = {}   # bucket by log2(d) -> [cells, zeros]
mprof = []   # (p, m, #roots)
for p in primes(PMIN, PMAX):
    if p < 11: continue
    k = np.arange(1, p, dtype=np.int64)
    ts = list(range(2, p-1))
    T = np.array([[pow(t, int(x), p) for x in k] for t in ts], dtype=np.int64)
    ms = list(range(2, p-2, 2))          # m = p-1-2n even: the Kummer slots
    M = np.array([[pow(int(x), m, p) for x in k] for m in ms], dtype=np.int64)
    Z = ((T @ M.T) % p) == 0                       # Z[t-index, m-index]
    irr = np.array([int(pari(f"numerator({BERN[p-1-m]}) % {p}")) == 0 for m in ms])   # slot n=(p-1-m)/2 <-> B_{2n}
    stats['cells'] += Z.size; stats['zeros'] += int(Z.sum())
    stats['irr_cells'] += int(irr.sum())*len(ts); stats['irr_zeros'] += int(Z[:, irr].sum())
    for i, t in enumerate(ts):
        b = ordmod(t, p).bit_length()
        c = bydiv.setdefault(b, [0, 0]); c[0] += len(ms); c[1] += int(Z[i].sum())
    for j, m in enumerate(ms): mprof.append((p, m, int(Z[:, j].sum())))
    # orbit coupling: zero at (t,m) and at (1-t,m)
    idx = {t: i for i, t in enumerate(ts)}
    rate = Z.mean()
    for i, t in enumerate(ts):
        u = (1 - t) % p
        if u in idx and u != t:
            stats['orbit_pairs'] += int((Z[i] & Z[idx[u]]).sum())
            stats['orbit_pair_exp'] += rate*rate*len(ms)
print(f"primes {PMIN}..{PMAX}")
r = stats['zeros']/stats['cells']
print(f"overall zero rate {r:.5f}  (cells {stats['cells']}, zeros {stats['zeros']})")
ir = stats['irr_zeros']/max(1, stats['irr_cells'])
print(f"rate on irregular slots {ir:.5f} over {stats['irr_cells']} cells ({stats['irr_zeros']} zeros) vs overall {r:.5f}")
print(f"(t,1-t) simultaneous zeros: {stats['orbit_pairs']} observed vs {stats['orbit_pair_exp']:.1f} if independent")
print("rate by bit-length of ord(t), normalized by 1/p is not applied; compare columns:")
for b in sorted(bydiv):
    c, z = bydiv[b]; print(f"  ord ~2^{b-1}..2^{b}: cells {c:8d} zeros {z:6d} rate {z/c:.5f}")
roots = np.array([x[2] for x in mprof])
print(f"roots of A_m in F_p\\{{0,1,-1}} per (p,m): mean {roots.mean():.3f}, var {roots.var():.3f}, max {roots.max()}")
hist = np.bincount(roots); print("  histogram:", list(hist))
