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

# The original equation is not globally minimal (at 2).  Move to its
# minimal model before requesting the CPS height bound.
Em = E.minimal_model()
iso = E.isomorphism_to(Em)
Pm = iso(P)
assert Em.is_minimal()
print("Sage version:", version())
print("Original curve:", E)
print("Original discriminant:", E.discriminant())
print("Minimal model:", Em)
print("Minimal discriminant:", Em.discriminant())
print("Isomorphism (u,r,s,t):", iso.tuple())
print("Image of P on minimal model:", Pm)
print("Conductor:", Em.conductor())

# Proof mode and use_database=False ensure this is a computation on this
# equation, not a lookup in an installed Cremona database.
rank = Em.rank(proof=True, use_database=False, algorithm="mwrank_lib")
gens = Em.gens(proof=True, use_database=False, algorithm="mwrank_lib")
print("Certified rank:", rank)
print("Mordell-Weil generators modulo torsion:", gens)
assert rank == 1
assert len(gens) == 1
assert gens[0] == Pm or gens[0] == -Pm
assert Em.gens_certain()

# Preserve the underlying mwrank proof transcript, including its saturation
# and unconditional-rank status.
transcript = Em.mwrank("-v 2 -S -1")
print("----- mwrank full transcript -----")
print(transcript)
assert "unconditionally" in transcript.lower()

# The torsion is independently bounded by good reductions.  For any prime
# ell dividing torsion, choose a good p != ell; ell-primary torsion injects
# into E(F_p).  The counts below force odd torsion to be trivial and the
# 2-primary part to have order at most four.
counts = {p: E.change_ring(GF(p)).cardinality() for p in (3, 11, 13, 17)}
print("Good reduction counts:", counts)
assert counts == {3: 4, 11: 16, 13: 16, 17: 24}
assert gcd(gcd(gcd(counts[3], counts[11]), counts[13]), counts[17]) == 4
torsion = E.torsion_points()
print("Rational torsion points:", torsion)
assert len(torsion) == 4
assert set(torsion) == {
    E(0), E(0, 0), E(49, 0), E(-625, 0)
}

# Sage's documented CPS bound is B with h(x(Q)) <= hhat(Q)+B.
# The absolute Silverman bound is also printed for height comparison.
cps = Em.CPS_height_bound()
silverman = Em.silverman_height_bound()
print("CPS one-sided height bound on minimal model:", cps)
print("Silverman absolute height bound on minimal model:", silverman)
assert cps < 9
print("Magma-free Mordell-Weil certificate: PASS")
