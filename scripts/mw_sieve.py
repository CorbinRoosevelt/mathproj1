"""Mordell-Weil sieve for D_c(K), K = Q(i), using two j = 1728 quotients (docs/06_mw_sieve.md).

A K-point of D_c (s = c1 A^2, s^2+1 = c2 B^2, s^2-1 = c3 C^2) gives
    P_A = (dA s, dA^2 A B) in E_A : y^2 = x^3 + dA^2 x,   dA = c1 c2,
    P_B = (dB s, dB^2 A C) in E_B : y^2 = x^3 - dB^2 x,   dB = c1 c3.
E(K) is generated, up to 2-power index, by E(Q), its image under [i] : (x, y) -> (-x, i y), and E(K)_tors.
We check 2-saturation over K, and saturation over Q at primes <= SAT, and use only moduli N built from
primes <= SAT.  For split places v of K of good reduction, the pair (P_A mod v, P_B mod v) must lie in
    S_v = { (Q_A, Q_B) : Q_A, Q_B have x = dA s0, dB s0 for some s0 in P^1(F_v) that lifts to D_c(F_v) }.
Cosets of the lattice mod N that fail at some v are discarded; if none survive, D_c(K) is empty.

    PYTHONPATH=. python3 scripts/mw_sieve.py 31,82,59
"""
import sys, itertools
from fractions import Fraction as Fr
import numpy as np
import cypari2

pari = cypari2.Pari()
pari.allocatemem(2 * 10 ** 9)
SAT = 50
NF = pari.nfinit("y^2+1")


# ------------------------------------------------------------ generators over K
def _fr(z):
    z = pari.lift(z)
    y = pari("y")
    return Fr(str(pari.polcoef(z, 0, y))), Fr(str(pari.polcoef(z, 1, y)))


def k_generators(a4):
    """Return (free generators, torsion generators with orders) of E(K), E: y^2 = x^3 + a4 x."""
    E = pari.ellinit([0, 0, 0, a4, 0])
    r = pari.ellrank(E)
    lo, hi = int(r[0]), int(r[1])
    if lo != hi:
        raise RuntimeError("rank not determined: %s" % ((lo, hi),))
    pts = list(r[3]) if lo else []
    if pts:
        pts = list(pari.ellsaturation(E, pts, SAT))
    free = []
    for P in pts:
        x, y = Fr(str(P[0])), Fr(str(P[1]))
        free.append(((x, Fr(0)), (y, Fr(0))))
        free.append(((-x, Fr(0)), (Fr(0), y)))          # [i]P = (-x, i y)
    EK = pari.ellinit([0, 0, 0, a4, 0], NF)
    T = pari.elltors(EK)
    tors = []
    for g, o in zip(T[2], T[1]):
        tors.append(((_fr(g[0]), _fr(g[1])), int(o)))
    # 2-saturation over K: repeatedly, if a combination Q of the generators (with some free generator
    # involved) is divisible by 2 in E(K), replace that free generator by Q/2.  The index of
    # E(Q) + [i]E(Q) + torsion in E(K) is a power of 2, so this yields E(K) saturated at every prime <= SAT.
    while True:
        gens_pari = [pari("[%s, %s]" % (_kstr(x), _kstr(y))) for (x, y) in free] + \
                    [pari("[%s, %s]" % (_kstr(x), _kstr(y))) for (x, y), o in tors]
        found = None
        for bits in itertools.product((0, 1), repeat=len(gens_pari)):
            if not any(bits[:len(free)]):
                continue
            Q = pari("[0]")
            for b, g in zip(bits, gens_pari):
                if b:
                    Q = pari.elladd(EK, Q, g)
            half = pari("(E, P) -> my(H); if (ellisdivisible(E, P, 2, &H), H, 0)")(EK, Q)
            if half != 0:
                found = (bits, half)
                break
        if found is None:
            break
        bits, half = found
        j = bits.index(1)
        free[j] = (_fr(half[0]), _fr(half[1]))
    return lo, free, tors


def _kstr(z):
    re, im = z
    return "(%s)+(%s)*y" % (re, im)


# ------------------------------------------------------------ curves over F_p
def ec_add(P, Q, a4, p):
    if P is None:
        return Q
    if Q is None:
        return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0:
        return None
    if P == Q:
        l = (3 * P[0] * P[0] + a4) * pow(2 * P[1], -1, p) % p
    else:
        l = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, p) % p
    x = (l * l - P[0] - Q[0]) % p
    return (x, (l * (P[0] - x) - P[1]) % p)


def ec_mul(k, P, a4, p):
    R = None
    while k:
        if k & 1:
            R = ec_add(R, P, a4, p)
        P = ec_add(P, P, a4, p)
        k >>= 1
    return R


def group_structure(a4, p):
    """Discrete-log table point -> (a, b) for E(F_p) = Z/n1 x Z/n2 (n2 | n1), from PARI's ellgroup
    (Smith normal form generators), and an index x -> list of coordinates."""
    E = pari.ellinit([0, 0, 0, a4, 0], p)
    G = pari.ellgroup(E, 0, 1)
    cyc = [int(t) for t in G[1]]
    gens = [(int(pari.lift(P[0])), int(pari.lift(P[1]))) for P in G[2]]
    while len(cyc) < 2:
        cyc.append(1); gens.append(None)
    n1, n2 = cyc
    # PARI's generators need not have orders n1, n2: fix them.
    def order(P):
        k, Q = 1, P
        while Q is not None:
            Q = ec_add(Q, P, a4, p); k += 1
        return k
    g1 = gens[0]
    if g1 is not None and order(g1) != n1:
        g1 = ec_add(g1, gens[1], a4, p)
        assert order(g1) == n1
    H, Q = {}, None
    for a in range(n1):
        H[Q] = a
        Q = ec_add(Q, g1, a4, p) if g1 is not None else None
    g2 = gens[1]
    if g2 is not None:
        # n2 * g2 = c * g1 with n2 | c; replace g2 by g2 - (c/n2) g1
        k, Q = 1, g2
        while Q not in H:
            Q = ec_add(Q, g2, a4, p); k += 1
        if k != n2:
            g2 = ec_add(g2, gens[0], a4, p)
            k, Q = 1, g2
            while Q not in H:
                Q = ec_add(Q, g2, a4, p); k += 1
        assert k == n2, (k, n2)
        c = H[ec_mul(n2, g2, a4, p)]
        assert c % n2 == 0
        g2 = ec_add(g2, ec_mul((n1 - c // n2) % n1, g1, a4, p), a4, p)
        assert ec_mul(n2, g2, a4, p) is None
    gens = [g1, g2]
    dl, byx = {}, {}
    Q2 = None
    for b in range(n2):
        Q = Q2
        for a in range(n1):
            dl[Q] = (a, b)
            if Q is not None:
                byx.setdefault(Q[0], []).append((a, b))
            Q = ec_add(Q, gens[0], a4, p) if gens[0] is not None else None
        Q2 = ec_add(Q2, gens[1], a4, p) if gens[1] is not None else None
    assert len(dl) == n1 * n2
    import random
    keys = list(dl)
    for _ in range(30):
        P, Q = random.choice(keys), random.choice(keys)
        a, b = dl[P]; a2, b2 = dl[Q]
        assert dl[ec_add(P, Q, a4, p)] == ((a + a2) % n1, (b + b2) % n2)
    return (n1, n2), dl, byx


def red(z, iota, p):
    re, im = z
    if re.denominator % p == 0 or im.denominator % p == 0:
        return None
    return (re.numerator * pow(re.denominator, -1, p) + iota * im.numerator * pow(im.denominator, -1, p)) % p


def is_sq(t, p):
    t %= p
    return t == 0 or pow(t, (p - 1) // 2, p) == 1


# ------------------------------------------------------------ the sieve
def place_data(c, gensA, gensB, a4A, a4B, dA, dB, p, iota):
    c1, c2, c3 = c
    (nA, dlA, byxA), (nB, dlB, byxB) = group_structure(a4A % p, p), group_structure(a4B % p, p)
    # images of generators, as coordinates in Z/nA1 x Z/nA2 x Z/nB1 x Z/nB2
    rows = []
    for (x, y) in gensA:
        X, Y = red(x, iota, p), red(y, iota, p)
        if X is None or Y is None:
            return None
        a, b = dlA[(X, Y)]
        rows.append((a, b, 0, 0))
    for (x, y) in gensB:
        X, Y = red(x, iota, p), red(y, iota, p)
        if X is None or Y is None:
            return None
        a, b = dlB[(X, Y)]
        rows.append((0, 0, a, b))
    mods = (nA[0], nA[1], nB[0], nB[1])
    # admissible pairs
    allowed = np.zeros(mods, dtype=bool)

    def pts_with_x(dl, X, a4):
        out = []
        for P in dl:
            if P is not None and P[0] == X:
                out.append(dl[P])
        return out
    for s0 in list(range(p)) + [None]:
        if s0 is None:
            ok = is_sq(c2, p) and is_sq(c3, p) and c2 % p and c3 % p
            if ok:
                allowed[0, 0, 0, 0] = True
            continue
        ss = s0 * s0 % p
        conds = []
        if s0 == 0:
            ok = is_sq(c2, p) and is_sq(-c3, p)
        elif (ss - 1) % p == 0:
            ok = is_sq(c1 * s0, p) and is_sq(2 * c2, p)
        elif (ss + 1) % p == 0:
            ok = is_sq(c1 * s0, p) and is_sq(-2 * c3, p)
        else:
            ok = is_sq(c1 * s0, p) and is_sq(c2 * (ss + 1), p) and is_sq(c3 * (ss - 1), p)
        if not ok:
            continue
        for a in byxA.get(dA * s0 % p, []):
            for b in byxB.get(dB * s0 % p, []):
                allowed[a + b] = True
    return np.array(rows, dtype=np.int64), mods, allowed


HISTORY = []   # (modulus, surviving lattice vectors, torsion orders) after each step


def sieve(c, pmax=600, steps=(2, 2, 2, 3, 2, 5, 3, 2, 7, 2, 3, 5)):
    c1, c2, c3 = c
    dA, dB = c1 * c2, c1 * c3
    a4A, a4B = dA * dA, -dB * dB
    rA, freeA, torsA = k_generators(a4A)
    rB, freeB, torsB = k_generators(a4B)
    print("c =", c, " Q-ranks", rA, rB, " K-torsion", [o for _, o in torsA], [o for _, o in torsB], flush=True)
    gensA = freeA + [g for g, o in torsA]
    gensB = freeB + [g for g, o in torsB]
    tor_orders = [0] * len(freeA) + [o for _, o in torsA] + [0] * len(freeB) + [o for _, o in torsB]
    R = len(gensA) + len(gensB)
    places = []
    for p in pari.primes(pmax):
        p = int(p)
        if p % 4 != 1 or (2 * c1 * c2 * c3) % p == 0:
            continue
        for iota in [t for t in range(p) if t * t % p == p - 1]:
            pd = place_data(c, gensA, gensB, a4A, a4B, dA, dB, p, iota)
            if pd is None:
                continue
            rows, mods, allowed = pd
            # modulus needed: lcm of the orders of the generator images
            orders = []
            for row in rows:
                o = 1
                for k in range(4):
                    if row[k]:
                        from math import gcd
                        o = o * (mods[k] // gcd(mods[k], int(row[k]))) // gcd(o, mods[k] // gcd(mods[k], int(row[k])))
                orders.append(o)
            places.append((p, iota, rows, mods, allowed, orders))
    print(len(places), "places", flush=True)
    # incremental lifting.  Coordinates: free coefficients mod M, torsion coefficients exact.
    # At modulus M a place is used through the projection of its group onto the M-part:
    # coordinate k is read mod g_k = gcd(mods[k], M), which depends only on the lattice vector mod M.
    from math import gcd
    nz = [np.array(pl[4].nonzero()).T for pl in places]      # allowed coordinates per place
    M = 1
    cand = None
    for q in steps:
        M2 = M * q
        if cand is None:
            lifts = [list(range(tor_orders[j])) if tor_orders[j] else list(range(q)) for j in range(R)]
            chunks = iter([np.array(list(itertools.product(*lifts)), dtype=np.int64)])
        else:
            lifts = [[0] if tor_orders[j] else [k * M for k in range(q)] for j in range(R)]
            L = np.array(list(itertools.product(*lifts)), dtype=np.int64)
            step = max(1, 500_000 // len(L))
            chunks = ((cand[i:i + step, None, :] + L[None, :, :]).reshape(-1, R) for i in range(0, len(cand), step))
        # projected allowed sets at modulus M2
        proj = []
        for pl, z in zip(places, nz):
            mods = pl[3]
            g = tuple(gcd(mods[k], M2) for k in range(4))
            if all(x == 1 for x in g):
                continue
            small = np.zeros(g, dtype=bool)
            small[tuple((z[:, k] % g[k]) for k in range(4))] = True
            if small.all():
                continue
            proj.append((pl[2], g, small, small.mean()))
        proj.sort(key=lambda t: t[3])          # most restrictive first
        survivors, total = [], 0
        for new in chunks:
            for rows, g, small, _ in proj:
                img = new @ rows
                new = new[small[tuple((img[:, k] % g[k]) for k in range(4))]]
                if len(new) == 0:
                    break
            survivors.append(new)
            total += len(new)
            if total > 300_000:
                break
        cand = np.concatenate(survivors) if survivors else np.zeros((0, R), dtype=np.int64)
        M = M2
        HISTORY.append((M, cand.copy(), list(tor_orders)))
        print("  modulus %d: %d informative places, %d cosets survive" % (M, len(proj), len(cand)), flush=True)
        if len(cand) == 0:
            print("  => D_c(K) is EMPTY (sieve complete)", flush=True)
            return True
        if len(cand) > 300_000:
            print("  too many survivors; stopping", flush=True)
            return False
    return False


if __name__ == "__main__":
    for a in sys.argv[1:]:
        sieve(tuple(map(int, a.split(','))))
