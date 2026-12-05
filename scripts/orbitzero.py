"""orbitzero: Kummer's congruences hold at all six orbit elements of t, and A_m is palindromic, so a
non-irregular slot m needs a common zero at three points: t, 1-t, t/(t-1) (each up to inversion).
Counts, per p, the slots m that admit SOME t with:
  generic orbit (size 6): zeros at all three representatives;
  t = -1 orbit {-1, 2, 1/2} (x = y mod p): a zero at 2 (A_m(-1) = 0 automatically);
  primitive 6th roots (orbit {t, 1/t}): a zero at t. This case is excluded by the small-order theorem.
Prints the number of 'unforced' slots of each type. If unforced slots total < (p-3)/2 - log_p h^-, the first case holds at p."""
import sys, numpy as np, math
def run(p):
    k = np.arange(1, p, dtype=np.int64)
    ts = list(range(2, p-1))
    T = np.array([[pow(t, int(x), p) for x in k] for t in ts], dtype=np.int64)
    ms = list(range(2, p-2, 2))
    M = np.array([[pow(int(x), m, p) for x in k] for m in ms], dtype=np.int64)
    Z = ((T @ M.T) % p) == 0
    idx = {t: i for i, t in enumerate(ts)}
    inv = lambda a: pow(a, p-2, p)
    gen = np.zeros(len(ms), bool); six = np.zeros(len(ms), bool)
    for t in ts:
        u, v = (1-t) % p, t*inv((t-1) % p) % p
        if t == p-1 or t in (2, inv(2)): continue
        if (t*t - t + 1) % p == 0:
            six |= Z[idx[t]]; continue
        if u in idx and v in idx:
            gen |= Z[idx[t]] & Z[idx[u]] & Z[idx[v]]
    two = Z[idx[2]]
    return len(ms), int(gen.sum()), int(two.sum()), int(six.sum())
for p in [int(a) for a in sys.argv[1:]]:
    s, g, two, six = run(p)
    print(f"p={p:4d} slots={s:4d} generic-unforced={g} (x=y mod p)-unforced={two} sixth-root-unforced={six}", flush=True)
