#!/usr/bin/env python3
"""Finite regression audit for M-114, the four-star product valuation decoder.

This is a bounded audit of the universal proof in
FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md. It enumerates every
singleton and two-vertex p-adic support with odd total valuation.
"""
from itertools import combinations, product

VERTICES = ("A", "B", "C", "D")
EDGES = (("A", "D"), ("B", "C"), ("B", "D"),
         ("A", "C"), ("C", "D"), ("A", "B"))


def leg_valuations(r):
    out = {}
    for x, y in EDGES:
        z, w = (v for v in VERTICES if v not in (x, y))
        out[(x, y)] = max(r[x] + r[y] - r[z] - r[w], 0)
    return out


def star_products_from_legs(legs):
    return {
        x: sum(value for (a, b), value in legs.items() if x in (a, b))
        for x in VERTICES
    }


def decode(q):
    leader = max(VERTICES, key=q.__getitem__)
    assert sum(q[x] == q[leader] for x in VERTICES) == 1
    rest = [x for x in VERTICES if x != leader]
    levels = sorted((q[x], x) for x in rest)
    low = levels[0][0]
    high = levels[-1][0]
    if low == high:
        assert q[leader] == 3 * low
        return ("singleton", (leader,), {leader: low})
    assert levels[0][0] == levels[1][0] < levels[2][0]
    partner = levels[2][1]
    gap = low
    pair_sum = high
    assert (gap + pair_sum) % 2 == 0
    assert (pair_sum - gap) % 2 == 0
    r = (pair_sum + gap) // 2
    s = (pair_sum - gap) // 2
    assert r > s > 0
    assert q[leader] == 3 * r - s
    return ("edge", tuple(sorted((leader, partner))),
            {leader: r, partner: s})


def run(bound=16):
    checked = 0
    for size in (1, 2):
        for support in combinations(VERTICES, size):
            for values in product(range(1, bound + 1), repeat=size):
                if sum(values) % 2 == 0:
                    continue
                r = dict.fromkeys(VERTICES, 0)
                r.update(zip(support, values))
                leader = max(VERTICES, key=r.__getitem__)
                assert r[leader] > 0
                assert sum(r[x] == r[leader] for x in VERTICES) == 1

                legs = leg_valuations(r)
                for edge, value in legs.items():
                    assert (value > 0) == (leader in edge)

                q = star_products_from_legs(legs)
                kind, recovered_support, recovered_values = decode(q)
                assert kind == ("singleton" if size == 1 else "edge")
                assert set(recovered_support) == set(support)
                assert recovered_values == {x: r[x] for x in support}

                if size == 1:
                    x = support[0]
                    assert q[x] == 3 * r[x]
                    assert all(q[y] == r[x] for y in VERTICES if y != x)
                else:
                    x = leader
                    y = next(z for z in support if z != x)
                    z, w = (v for v in VERTICES if v not in support)
                    assert q[x] == 3 * r[x] - r[y]
                    assert q[y] == r[x] + r[y]
                    assert q[z] == q[w] == r[x] - r[y]
                checked += 1

    print(f"PASS: {checked} admissible local valuation states through {bound}")
    return checked


if __name__ == "__main__":
    run()
