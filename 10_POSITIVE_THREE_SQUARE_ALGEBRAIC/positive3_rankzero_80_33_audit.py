#!/usr/bin/env python3
"""Conditional rank-zero/torsion audit for the (m,n)=(80,33) fiber.

The script intentionally does not establish the rank of E_Z. It verifies the
necessary map from a positive three-square specialization to E_Z, enumerates
the actual rational torsion subgroup for this concrete curve, and checks that
the only torsion x-coordinate compatible with R>U^2 V^2 yields the nonsquare
condition t^2=11615439.
"""
import json
from pathlib import Path

from sage.all import *

proof.all(True)
HERE = Path(__file__).resolve().parent

def check(cond, msg):
    if not cond:
        raise AssertionError(msg)

# Primitive Pythagorean master tuple from (m,n)=(80,33).
m, n = ZZ(80), ZZ(33)
U, V, W = m**2 - n**2, 2*m*n, m**2 + n**2
check((U, V, W) == (ZZ(5311), ZZ(5280), ZZ(7489)), "master tuple")
check(gcd(m, n) == 1 and (m-n) % 2 == 1, "Pythagorean admissibility")
check(gcd([U, V, W]) == 1 and W**2 == U**2 + V**2, "primitive Pythagorean identity")

K = U**2 * V**2 * W**2
base = U**2 * V**2

# Positive-three-square input: A^2=t^2+U^2, B^2=t^2+V^2,
# C^2=t^2+W^2, with t>0. The map is
# R=K/t^2+U^2V^2 and Y=K*t*A*B*C/t^4.
# Verify the cubic identity exactly after replacing each square.
T = PolynomialRing(QQ, "t")
t = T.gen()
A2, B2, C2 = t**2 + U**2, t**2 + V**2, t**2 + W**2
Rmap = K/t**2 + base
Y2map = K**2 * A2 * B2 * C2 / t**6
check(Rmap - base == K/t**2, "R minus base")
check(Rmap + U**4 == U**2 * W**2 * B2 / t**2, "R+U^4 factor")
check(Rmap + V**4 == V**2 * W**2 * A2 / t**2, "R+V^4 factor")
check(Y2map == Rmap*(Rmap+U**4)*(Rmap+V**4), "E_Z cubic identity")

# Repeat the identity symbolically for generic U,V,W subject only to
# W^2=U^2+V^2. The numerator factors by that relation exactly.
G = PolynomialRing(QQ, names=("u", "v", "w", "s"))
u, v, w, s = G.gens()
Kg = u**2 * v**2 * w**2
Ag2, Bg2, Cg2 = s**2 + u**2, s**2 + v**2, s**2 + w**2
Rg = Kg/s**2 + u**2*v**2
symbolic_difference = G((Kg**2*Ag2*Bg2*Cg2/s**6
                          - Rg*(Rg+u**4)*(Rg+v**4)).numerator())
check(G.ideal(w**2-u**2-v**2).reduce(symbolic_difference) == 0,
      "generic symbolic E_Z identity")

# Inverse formulas away from the exceptional denominator R=base.
def inverse_square_expressions(rr):
    den = rr - base
    return (K/den,
            U**2*(rr+V**4)/den,
            V**2*(rr+U**4)/den,
            W**2*rr/den)

# For a genuine positive input, R>base strictly. The inverse formulas recover
# t^2,A^2,B^2,C^2 from an E_Z point; a lift additionally requires each to be a
# rational square, with compatible signs for positive A,B,C.
check(K > 0, "K positivity")

# Concrete E_Z: Y^2=R(R+U^4)(R+V^4). Do not call rank() here: the conclusion
# below is explicitly conditional on a separately certified rank-zero input.
EZ = EllipticCurve(QQ, [0, U**4 + V**4, 0, U**4*V**4, 0])
torsion = EZ.torsion_subgroup()
check(list(torsion.invariants()) == [2, 8], "E_Z torsion invariants")
pts = torsion.points()
check(len(pts) == 16, "16 torsion points")

def point_record(P):
    if P.is_zero():
        return {"order": 1, "coords": ["O"]}
    return {"order": int(P.order()),
            "coords": [str(P[0]), str(P[1]), str(P[2])]}

records = sorted((point_record(P) for P in pts),
                 key=lambda q: (q["order"], q["coords"]))
orders = [q["order"] for q in records]
check({j:orders.count(j) for j in set(orders)} == {1:1, 2:3, 4:4, 8:8},
      "torsion order census")

def x_value(P):
    return None if P.is_zero() else QQ(P[0])

order2_x = sorted({x_value(P) for P in pts if P.order() == 2})
order4_x = sorted({x_value(P) for P in pts if P.order() == 4})
order8_x = sorted({x_value(P) for P in pts if P.order() == 8})
check(order2_x == sorted([QQ(0), -QQ(U**4), -QQ(V**4)]), "2-torsion x")
check(order4_x == sorted([QQ(-base), QQ(base)]), "4-torsion x")

# Exact order-eight x-coordinate formula, with epsilon product +1.
epsilons = [(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)]
expected_order8_x = sorted({QQ(base + U*V*W*(e1*U + e2*V + e3*W))
                            for e1,e2,e3 in epsilons})
check(order8_x == expected_order8_x, "order-eight x formulas")

above = [rr for rr in order8_x if rr > base]
equal = [rr for rr in sorted(set(order4_x + order8_x)) if rr == base]
check(above == [QQ(base + U*V*W*(U+V+W))],
      "only positive-threshold order-eight x")
check(equal == [QQ(base)], "threshold equality census")
check(all(rr < base for rr in order2_x + [rr for rr in order4_x if rr != base]
         + [rr for rr in order8_x if rr not in above]),
      "all other finite torsion x below threshold")

# Exact inverse/lift condition at the unique candidate above the threshold.
candidate = above[0]
t2, A2inv, B2inv, C2inv = inverse_square_expressions(candidate)
check(t2 == QQ(U*V*W)/(U+V+W), "candidate t^2 formula")
check(A2inv == t2 + U**2 and B2inv == t2 + V**2 and C2inv == t2 + W**2,
      "inverse square expressions")

# Pythagorean-parameter simplification and exact nonsquare check.
t2_pyth = n*(m-n)*W
check(t2 == t2_pyth == ZZ(11615439), "integer t^2")
check(not ZZ(t2).is_square(), "nonsquare t^2")
check(factor(ZZ(t2)) == factor(3*11*47*7489), "t^2 factorization")
sum_signs = {str(e): int(e[0]*U + e[1]*V + e[2]*W) for e in epsilons}
check(sum_signs["(1, 1, 1)"] == int(U+V+W) and
      all(sum_signs[str(e)] < 0 for e in epsilons[1:]),
      "order-eight denominator signs")

# Record all 16 points and the conditional status. No rank claim is emitted.
audit = {
    "status": "CONDITIONAL_ON_E_Z_RANK_ZERO_AND_TORSION_Z2xZ8",
    "m": int(m), "n": int(n),
    "UVW": [int(U), int(V), int(W)],
    "K": int(K), "threshold_R": int(base),
    "E_Z_ainvs": [str(q) for q in EZ.ainvs()],
    "torsion_invariants": [int(q) for q in torsion.invariants()],
    "torsion_order_census": {str(j): orders.count(j) for j in sorted(set(orders))},
    "torsion_points": records,
    "order2_x": [str(q) for q in order2_x],
    "order4_x": [str(q) for q in order4_x],
    "order8_x": [str(q) for q in order8_x],
    "order8_x_above_threshold": [str(q) for q in above],
    "candidate_R": str(candidate),
    "candidate_t2": str(t2),
    "candidate_t2_factor": str(factor(ZZ(t2))),
    "candidate_t2_is_square": bool(ZZ(t2).is_square()),
    "symbolic_E_Z_identity": True,
    "order8_signed_sums": sum_signs,
    "exceptions": {
        "t_zero_or_infinity": "map has t in denominator; excluded by t>0",
        "R_equals_U2V2": "denominator of inverse is zero; corresponds to t^2=infinity",
        "E_Z_identity": "not a finite affine point",
        "2_torsion_and_other_order4_order8": "R <= U^2 V^2, so t^2 <= 0",
    },
    "rank_statement": "not evaluated here; attach separate rigorous rank-zero certificate",
}
(HERE / "positive3_rankzero_80_33_audit.json").write_text(
    json.dumps(audit, indent=2, sort_keys=True) + "\n")
print("AUDIT_OK", json.dumps({
    "UVW": audit["UVW"],
    "torsion_invariants": audit["torsion_invariants"],
    "torsion_points": len(records),
    "order8_x_above_threshold": audit["order8_x_above_threshold"],
    "candidate_t2": audit["candidate_t2"],
    "candidate_t2_factor": audit["candidate_t2_factor"],
    "candidate_t2_is_square": audit["candidate_t2_is_square"],
    "status": audit["status"],
}, sort_keys=True))
