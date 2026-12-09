#!/usr/bin/env python3
"""Parameterized positive-three-square / E_Z torsion audit.

The default invocation audits (m,n)=(94,93) and binds the raw Weierstrass
coefficients to the neighboring Magma source/transcript.  It intentionally
does not call an elliptic-curve rank routine and ignores any rank line in the
Magma transcript.  The conclusion is conditional on a separate rank-zero
certificate.
"""
import argparse
import json
import re
from pathlib import Path

from sage.all import *

proof.all(True)
HERE = Path(__file__).resolve().parent

def check(cond, msg):
    if not cond:
        raise AssertionError(msg)

parser = argparse.ArgumentParser()
parser.add_argument("--m", type=int, default=94)
parser.add_argument("--n", type=int, default=93)
parser.add_argument("--magma-dir", default=None)
parser.add_argument("--output", default=None)
args = parser.parse_args()

m, n = ZZ(args.m), ZZ(args.n)
check(m > n > 0 and gcd(m, n) == 1 and (m-n) % 2 == 1,
      "Pythagorean parameter admissibility")
U, V, W = m**2 - n**2, 2*m*n, m**2 + n**2
K = U**2 * V**2 * W**2
base = U**2 * V**2

magma_dir = Path(args.magma_dir) if args.magma_dir else HERE.parent / "magma_higher_descent"
magma_file = magma_dir / ("E_Z%d_%d.m" % (m, n))
transcript_file = magma_dir / ("E_Z%d_%d.txt" % (m, n))
check(magma_file.exists() and transcript_file.exists(), "Magma source/transcript")
magma_text = magma_file.read_text()
transcript = transcript_file.read_text()

def one_int(pattern, text, label):
    hit = re.search(pattern, text)
    check(hit is not None, label + " missing")
    return ZZ(hit.group(1))

# Bind the tuple and raw coefficients independently from both files.
Um = one_int(r"U\s*:=\s*(-?\d+)\s*;", magma_text, "Magma U")
Vm = one_int(r"V\s*:=\s*(-?\d+)\s*;", magma_text, "Magma V")
uv_hit = re.search(r"U,V\s+(-?\d+)\s+(-?\d+)", transcript)
check(uv_hit is not None, "transcript U,V")
Ut, Vt = ZZ(uv_hit.group(1)), ZZ(uv_hit.group(2))
check(re.search(r"a\s*:=\s*U\^4\s*\+\s*V\^4", magma_text) is not None,
      "Magma a formula")
check(re.search(r"b\s*:=\s*U\^4\s*\*\s*V\^4", magma_text) is not None,
      "Magma b formula")
# Recompute the formula values from the bound tuple, then bind the numeric
# transcript values.
a_raw = one_int(r"a\s*=\s*(-?\d+)", transcript, "transcript a")
b_raw = one_int(r"b\s*=\s*(-?\d+)", transcript, "transcript b")
check((Um, Vm) == (Ut, Vt) == (U, V), "Magma tuple binding")
check(a_raw == U**4 + V**4 and b_raw == U**4 * V**4,
      "Magma raw coefficient formulas")
check("EllipticCurve([0,a,0,b,0])" in magma_text,
      "Magma raw model declaration")

# Generic symbolic identity. The numerator vanishes modulo W^2-U^2-V^2.
G = PolynomialRing(QQ, names=("u", "v", "w", "s"))
u, v, w, s = G.gens()
Kg = u**2 * v**2 * w**2
Ag2, Bg2, Cg2 = s**2 + u**2, s**2 + v**2, s**2 + w**2
Rg = Kg/s**2 + u**2*v**2
symbolic_difference = G((Kg**2*Ag2*Bg2*Cg2/s**6
                          - Rg*(Rg+u**4)*(Rg+v**4)).numerator())
check(G.ideal(w**2-u**2-v**2).reduce(symbolic_difference) == 0,
      "generic E_Z identity")

# Concrete raw model, bound exactly to the Magma transcript.
E = EllipticCurve(QQ, [0, a_raw, 0, b_raw, 0])
check(list(E.ainvs()) == [0, a_raw, 0, b_raw, 0], "raw ainvariants")
check(W**2 == U**2 + V**2 and gcd([U, V, W]) == 1,
      "Pythagorean identity")

# Small good-prime torsion bound. Reduction is injective on prime-to-p torsion
# at a good prime p; using several distinct good primes gives the usual gcd
# bound. The resulting gcd here is 16, coprime to every selected p.
small_primes = [19, 23, 29, 37, 43, 53]
disc = ZZ(E.discriminant())
good_counts = []
for p in small_primes:
    check(disc % p != 0, "chosen prime is good: %s" % p)
    good_counts.append((p, ZZ(E.change_ring(GF(p)).cardinality())))
torsion_bound = gcd([q for p, q in good_counts])
check(torsion_bound == 16, "small-good-prime torsion bound")

# Exact finite torsion enumeration. No rank routine is called here.
torsion = E.torsion_subgroup()
check(list(torsion.invariants()) == [2, 8] and torsion.order() == 16,
      "torsion subgroup")
points = torsion.points()
check(len(points) == 16, "torsion point count")

def point_record(P):
    if P.is_zero():
        return {"order": 1, "coords": ["O"]}
    return {"order": int(P.order()),
            "coords": [str(P[0]), str(P[1]), str(P[2])]}

records = sorted((point_record(P) for P in points),
                 key=lambda q: (q["order"], q["coords"]))
orders = [q["order"] for q in records]
check({j:orders.count(j) for j in set(orders)} == {1:1, 2:3, 4:4, 8:8},
      "torsion order census")

def x_value(P):
    return None if P.is_zero() else QQ(P[0])
order2_x = sorted({x_value(P) for P in points if P.order() == 2})
order4_x = sorted({x_value(P) for P in points if P.order() == 4})
order8_x = sorted({x_value(P) for P in points if P.order() == 8})
check(order2_x == sorted([QQ(0), -QQ(U**4), -QQ(V**4)]), "2-torsion x")
check(order4_x == sorted([QQ(-base), QQ(base)]), "4-torsion x")

epsilons = [(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)]
expected_order8_x = sorted({QQ(base + U*V*W*(e1*U + e2*V + e3*W))
                            for e1,e2,e3 in epsilons})
check(order8_x == expected_order8_x, "order-eight x formulas")
above = [rr for rr in order8_x if rr > base]
check(above == [QQ(base + U*V*W*(U+V+W))],
      "unique order-eight x above threshold")
check(all(rr < base for rr in order2_x + [rr for rr in order4_x if rr != base]
         + [rr for rr in order8_x if rr not in above]),
      "other torsion x below threshold")

# Exact inverse lift condition at the sole positive-threshold x-coordinate.
candidate = above[0]
t2 = K/(candidate-base)
check(t2 == QQ(U*V*W)/(U+V+W), "candidate t^2")
t2_inv = K/(candidate-base)
A2_inv = U**2*(candidate+V**4)/(candidate-base)
B2_inv = V**2*(candidate+U**4)/(candidate-base)
C2_inv = W**2*candidate/(candidate-base)
check(t2_inv == t2 and A2_inv == t2 + U**2 and
      B2_inv == t2 + V**2 and C2_inv == t2 + W**2,
      "candidate inverse square expressions")
t2_pyth = n*(m-n)*W
check(t2 == t2_pyth, "Pythagorean t^2 simplification")
check(not ZZ(t2).is_square(), "nonsquare t^2")
sum_signs = {str(e): int(e[0]*U + e[1]*V + e[2]*W) for e in epsilons}
check(sum_signs["(1, 1, 1)"] > 0 and
      all(sum_signs[str(e)] < 0 for e in epsilons[1:]),
      "signed order-eight denominators")

out_path = Path(args.output) if args.output else HERE / ("positive3_rankzero_%d_%d_audit.json" % (m, n))
audit = {
    "status": "CONDITIONAL_ON_E_Z_RANK_ZERO_AND_TORSION_Z2xZ8",
    "m": int(m), "n": int(n), "UVW": [int(U), int(V), int(W)],
    "magma_source": str(magma_file), "magma_transcript": str(transcript_file),
    "raw_ainvs": ["0", str(a_raw), "0", str(b_raw), "0"],
    "symbolic_E_Z_identity": True,
    "small_good_prime_counts": [[int(p), int(q)] for p,q in good_counts],
    "torsion_bound_gcd": int(torsion_bound),
    "torsion_invariants": [int(q) for q in torsion.invariants()],
    "torsion_order_census": {str(j): orders.count(j) for j in sorted(set(orders))},
    "torsion_points": records,
    "order2_x": [str(q) for q in order2_x],
    "order4_x": [str(q) for q in order4_x],
    "order8_x": [str(q) for q in order8_x],
    "order8_x_above_threshold": [str(q) for q in above],
    "threshold_R": str(base), "candidate_R": str(candidate),
    "candidate_t2": str(t2), "candidate_t2_factor": str(factor(ZZ(t2))),
    "candidate_t2_is_square": bool(ZZ(t2).is_square()),
    "order8_signed_sums": sum_signs,
    "magma_rank_line_ignored": True,
    "rank_statement": "not evaluated here; attach fresh Magma rank-zero audit",
}
out_path.write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n")
print("AUDIT_OK", json.dumps({
    "UVW": audit["UVW"], "raw_ainvs": audit["raw_ainvs"],
    "good_prime_counts": audit["small_good_prime_counts"],
    "torsion_bound_gcd": audit["torsion_bound_gcd"],
    "torsion_invariants": audit["torsion_invariants"],
    "torsion_points": len(records),
    "order8_x_above_threshold": audit["order8_x_above_threshold"],
    "candidate_t2": audit["candidate_t2"],
    "candidate_t2_factor": audit["candidate_t2_factor"],
    "candidate_t2_is_square": audit["candidate_t2_is_square"],
    "status": audit["status"],
}, sort_keys=True))
