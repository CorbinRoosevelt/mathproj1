#!/usr/bin/env sage
"""Magma-free SageMath certificate for the elliptic input in M-214.

This uses Sage's mwrank library and exact rational arithmetic, not Magma.
The companion standard-library script independently proves the 2-Selmer
upper bound by an explicit local covering sieve.
"""
from sage.all import *

E = EllipticCurve(QQ, [0, 576, 0, -30625, 0])
P = E(QQ(-175), QQ(4200))
assert E.discriminant() == 16 * (-30625)**2 * (576**2 + 4*30625)
assert E.is_minimal_model()

print("Sage version:", version())
print("Curve:", E)
print("Discriminant:", E.discriminant())
print("Conductor:", E.conductor())

# Proof mode and use_database=False ensure this is a computation on this
# equation, not a lookup in an installed Cremona database.
rank = E.rank(proof=True, use_database=False, algorithm="mwrank_lib")
gens = E.gens(proof=True, use_database=False, algorithm="mwrank_lib")
print("Certified rank:", rank)
print("Mordell-Weil generators modulo torsion:", gens)
assert rank == 1
assert len(gens) == 1
assert gens[0] == P or gens[0] == -P

# Preserve the underlying mwrank proof transcript, including its saturation
# and unconditional-rank status.
transcript = E.mwrank("-v 2 -S -1")
print("----- mwrank full transcript -----")
print(transcript)
assert "unconditionally" in transcript.lower()

# The torsion is independently bounded by good reductions.  E[2] already
# supplies four points.  For any prime ell, use a good prime p != ell:
# ell-primary torsion injects into E(F_p).  The counts below force odd
# torsion to be trivial and the 2-primary part to have order at most four.
counts = {p: E.change_ring(GF(p)).cardinality() for p in (3, 11, 13, 17)}
print("Good reduction counts:", counts)
assert counts == {3: 4, 11: 16, 13: 16, 17: 24}
assert gcd(gcd(gcd(counts[3], counts[11]), counts[13]), counts[17]) == 4
assert len(E.torsion_points()) == 4
assert set(E.torsion_points()) == {
    E(0), E(0, 0), E(49, 0), E(-625, 0)
}

# Sage's documented CPS bound is B with h(x(Q)) <= hhat(Q)+B.
# We also print the absolute Silverman bound for independent height use.
cps = E.CPS_height_bound()
silverman = E.silverman_height_bound()
print("CPS one-sided height bound:", cps)
print("Silverman absolute height bound:", silverman)
assert cps < 9
print("Magma-free Mordell-Weil certificate: PASS")
