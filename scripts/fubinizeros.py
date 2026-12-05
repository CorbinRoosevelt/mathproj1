"""Zeros of the Fubini numbers mod p: Z(p) = {even m in [2, p-3] : p | a_m}, with
a_m = sum_{k=1}^{p-1} k^m 2^{-k} mod p (this is the x = y mod p case of the first case).
Also records the irregular pairs of p and the Fermat quotient q_2 = (2^{p-1}-1)/p mod p, to look for correlations."""
import sys, numpy as np, cypari2
pari = cypari2.Pari()
lo, hi = int(sys.argv[1]), int(sys.argv[2])
BN = {k: pari(f"bernfrac({k})") for k in range(2, hi, 2)}
rows = []
for p in [int(q) for q in pari(f"primes([{lo},{hi}])")]:
    k = np.arange(1, p, dtype=np.int64)
    inv2 = pow(2, p-2, p)
    c = np.array([pow(inv2, int(x), p) for x in k], dtype=np.int64)
    zs = []
    pw = np.ones(p-1, dtype=np.int64)
    k2 = k*k % p
    for m in range(2, p-2, 2):
        pw = pw * k2 % p                     # k^m
        if int((pw * c % p).sum() % p) == 0: zs.append(m)
    irr = [2*n for n in range(1, (p-1)//2) if int(pari(f"numerator({BN[2*n]}) % {p}")) == 0]
    q2 = (pow(2, p-1, p*p) - 1)//p % p
    rows.append((p, zs, irr, q2))
    if zs: print(p, "Fubini zeros m =", zs, "| p-1-m:", [p-1-m for m in zs], "| irregular 2n:", irr, "| q2 =", q2, flush=True)
tot = sum(len(r[1]) for r in rows); n = len(rows)
print(f"primes {n}, total zeros {tot}, mean {tot/n:.3f} (Poisson heuristic ~ 0.5)")
hist = {}
for r in rows: hist[len(r[1])] = hist.get(len(r[1]), 0)+1
print("histogram of #zeros per p:", dict(sorted(hist.items())))
hit = sum(1 for r in rows for m in r[1] if (p := r[0]) and (p-1-m) in r[2])
print("zeros at m with p | B_{p-1-m} (irregular slot):", hit)
