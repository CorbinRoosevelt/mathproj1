#!/usr/bin/env python3
"""Independent SageMath audit of the unresolved Peschmann s=4 elliptic factor.

Target:
    E2: y^2 = x(x-49)(x-529) = x^3 - 578*x^2 + 25921*x

Comparison twist:
    E1: y^2 = x(x+480)(x-49) = x^3 + 431*x^2 - 23520*x

This script reports computations only; it does not infer Mordell-Weil rank
from root numbers or Selmer coranks.
"""
from sage.all import EllipticCurve, QQ, __version__
import platform
import traceback

print("SageMath version:", __version__)
print("Python platform:", platform.platform())

curves = {
    "E_A_prime": EllipticCurve(QQ, [0, 431, 0, -23520, 0]),
    "E_A_doubleprime": EllipticCurve(QQ, [0, -578, 0, 25921, 0]),
}

for name, E in curves.items():
    print("\\n=== {} ===".format(name))
    print("Minimal model:", E.minimal_model())
    print("Conductor:", E.conductor())
    print("Discriminant:", E.discriminant())
    print("c_invariants:", E.c_invariants())
    print("Torsion subgroup invariants:", E.torsion_subgroup().invariants())
    print("Torsion points:", E.torsion_points())

    try:
        print("Simon two-descent (enhanced limits):")
        result = E.simon_two_descent(
            verbose=1, lim1=10, lim3=100, limtriv=5,
            maxprob=50, limbigprime=50
        )
        print("  lower, upper, points =", result)
    except Exception as exc:
        print("Simon two-descent raised:", repr(exc))
        traceback.print_exc()

    try:
        print("mwrank/eclib 2-descent (enhanced search limits):")
        ok = E.two_descent(
            verbose=True, first_limit=30, second_limit=10,
            second_descent=True
        )
        print("  descent_succeeded =", ok)
        print("  cached rank bounds =", E.rank_bounds())
        print("  generators =", E.gens(proof=False))
    except Exception as exc:
        print("mwrank/eclib descent raised:", repr(exc))
        traceback.print_exc()

    try:
        print("Rank with proof=False:", E.rank(proof=False))
    except Exception as exc:
        print("rank(proof=False) raised:", repr(exc))

print("\\n=== Twist comparison ===")
print("E_A_doubleprime is the quadratic twist by -1 of E_A_prime (up to Q-isomorphism).")
print("Isomorphic after quadratic twist check:",
      curves["E_A_prime"].quadratic_twist(-1).is_isomorphic(curves["E_A_doubleprime"]))
