#!/usr/bin/env sage
"""Independent SageMath attempt to certify the M-214 Mordell-Weil group."""
from sage.all import EllipticCurve, QQ

E = EllipticCurve(QQ, [0, 576, 0, -30625, 0])
P = E([-175, 4200])

rank = E.rank(proof=True)
print("Sage certified rank:", rank)
assert rank == 1

gens = E.gens(proof=True, use_database=False, verbose=False)
print("Sage generators modulo torsion:", gens)
assert E.gens_certain()
assert len(gens) == 1

torsion = E.torsion_subgroup()
print("Sage torsion subgroup:", torsion)
print("Sage torsion invariants:", torsion.invariants())
assert torsion.order() == 4
assert sorted(torsion.invariants()) == [2, 2]

G = gens[0]
O = E(0)
assert 2*(P-G) == O or 2*(P+G) == O
print("Sage full Mordell-Weil audit: PASS")
print("The reported P=(-175,4200) generates the free quotient up to sign and 2-torsion.")
