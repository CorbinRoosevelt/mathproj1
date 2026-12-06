"""Elliptic-curve services from PARI/GP (through cypari2) and eclib's mwrank.

Ranks are only reported as proved when the method is unconditional:
  * PARI ellrank upper bound (2-descent / Cassels pairing) equal to the lower bound, or
  * mwrank reporting that the rank was determined unconditionally, or
  * rank 0 from a numerically nonzero L(E,1) (Kolyvagin / Gross-Zagier; Coates-Wiles for CM),
    with the value checked well above the numerical error.
"""
import subprocess
import cypari2

pari = cypari2.Pari()
pari.allocatemem(2 * 10 ** 9)
pari.default("realprecision", 38)
NF = pari("nfinit(y^2+1)")

_rank_cache = {}


def rank_Q(ainvs, use_L=True):
    """Return (rank_or_None, how).  ainvs: list of 5 integers."""
    key = tuple(ainvs)
    if key in _rank_cache:
        return _rank_cache[key]
    E = pari.ellinit(list(ainvs))
    E = pari.ellminimalmodel(E)
    res = None
    try:
        r = pari.ellrank(E)
        lo, hi = int(r[0]), int(r[1])
        if lo == hi:
            res = (lo, "ellrank")
    except Exception:
        pass
    if res is None and use_L:
        try:
            L1 = pari.lfun(E, 1)
            if abs(float(L1)) > 1e-10:
                res = (0, "L(E,1)=%.6g" % float(L1))
        except Exception:
            pass  # e.g. PARI stack overflow for a very large conductor: fall through to mwrank
    if res is None:
        mw = mwrank(ainvs)
        if mw is not None:
            res = (mw, "mwrank")
    if res is None:
        res = (None, "undetermined")
    _rank_cache[key] = res
    return res


def mwrank(ainvs, timeout=300):
    try:
        out = subprocess.run(["mwrank", "-q"], input="[%s]\n" % ",".join(map(str, ainvs)),
                             capture_output=True, text=True, timeout=timeout).stdout
    except subprocess.TimeoutExpired:
        return None
    if "determined unconditionally" not in out:
        return None
    for line in out.splitlines():
        if "Rank = " in line:
            return int(line.split("Rank =")[1].split()[0])
    return None


def torsion_K(ainvs_K):
    """Torsion structure of an elliptic curve over Q(i).  ainvs_K: list of PARI-readable strings."""
    E = pari.ellinit(pari("[" + ",".join(ainvs_K) + "]"), NF)
    t = pari.elltors(E)
    return int(t[0]), [int(x) for x in t[1]]


def L_value(ainvs):
    E = pari.ellinit(list(ainvs))
    return float(pari.lfun(E, 1))
