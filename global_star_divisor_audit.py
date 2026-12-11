#!/usr/bin/env python3
"""Finite regression audit for the global star-divisor theorem.

The universal result is proved in GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md.
This script checks all singleton and two-vertex p-adic support patterns up
to a bounded exponent, retaining the odd-total-valuation condition.
"""
from itertools import combinations

VERTICES = ("A", "B", "C", "D")
EDGES = (("A", "D"), ("B", "C"), ("B", "D"),
         ("A", "C"), ("C", "D"), ("A", "B"))


def normalized_leg_valuations(r):
    out = {}
    for x, y in EDGES:
        z, w = [v for v in VERTICES if v not in (x, y)]
        out[(x, y)] = max(r[x] + r[y] - r[z] - r[w], 0)
    return out


def run(bound=12):
    checked = 0
    for support_size in (1, 2):
        for support in combinations(VERTICES, support_size):
            for values in __import__("itertools").product(range(1, bound + 1),
                                                           repeat=support_size):
                r = dict.fromkeys(VERTICES, 0)
                r.update(dict(zip(support, values)))
                total = sum(r.values())
                if total % 2 == 0:
                    continue
                leader = max(VERTICES, key=lambda x: r[x])
                assert r[leader] > 0
                assert sum(r[x] == r[leader] for x in VERTICES) == 1
                legs = normalized_leg_valuations(r)
                for edge, value in legs.items():
                    expected = int(leader in edge)
                    assert (value > 0) == bool(expected), (r, edge, value)
                # Every pair of edges incident to X has the same p-support;
                # every pair of disjoint edges has no common p-support.
                incident = [e for e in EDGES if leader in e]
                for e1, e2 in combinations(incident, 2):
                    assert legs[e1] > 0 and legs[e2] > 0
                for e1, e2 in combinations(EDGES, 2):
                    if set(e1).isdisjoint(e2):
                        assert not (legs[e1] > 0 and legs[e2] > 0)
                if support_size == 1:
                    assert sorted(legs[e] for e in incident) == [r[leader]] * 3
                else:
                    other = next(x for x in support if x != leader)
                    gap = r[leader] - r[other]
                    sum_leg = tuple(sorted((leader, other)))
                    assert legs[sum_leg] == r[leader] + r[other]
                    assert sorted(legs[e] for e in incident if e != sum_leg) == [gap, gap]
                checked += 1
    print(f"PASS: {checked} singleton/two-vertex valuation states through {bound}")
    return checked


if __name__ == "__main__":
    run()
