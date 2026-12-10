#!/usr/bin/env python3
"""Exhaustive bounded audit of the weighted valuation-leader star theorem."""
from itertools import combinations, product

VERTICES = ("A", "B", "C", "D")
# Coordinates are (AD, BC, BD, AC, CD, AB).
EDGES = (("A", "D"), ("B", "C"), ("B", "D"),
         ("A", "C"), ("C", "D"), ("A", "B"))


def leg_valuations(v):
    a, b, c, d = (v[x] for x in VERTICES)
    return (
        max(a + d - b - c, 0),
        max(b + c - a - d, 0),
        max(b + d - a - c, 0),
        max(a + c - b - d, 0),
        max(c + d - a - b, 0),
        max(a + b - c - d, 0),
    )


def check_one(support, values):
    v = dict.fromkeys(VERTICES, 0)
    v.update(zip(support, values))
    if len(support) == 2 and sum(values) % 2 == 0:
        return False

    leader_value = max(v.values())
    leaders = [x for x in VERTICES if v[x] == leader_value]
    assert len(leaders) == 1
    leader = leaders[0]
    ell = leg_valuations(v)
    star = [(edge, value) for edge, value in zip(EDGES, ell)
            if leader in edge]
    assert len(star) == 3
    assert all(value > 0 for _, value in star)
    assert all(value == 0 for edge, value in zip(EDGES, ell)
               if leader not in edge)
    observed = sorted(value for _, value in star)

    if len(support) == 1:
        r = values[0]
        assert observed == [r, r, r]
        return True

    r, s = values
    gap, total = abs(r - s), r + s
    if "D" in support:
        assert observed == [gap, gap, gap]
        assert (total + gap) % 2 == 0 and (total - gap) % 2 == 0
        assert sorted(((total + gap) // 2, (total - gap) // 2)) == sorted(values)
    else:
        assert observed == sorted((total, gap, gap))
        sum_edges = [edge for edge, value in star if value == total]
        assert len(sum_edges) == 1
        assert tuple(sorted(sum_edges[0])) == tuple(sorted(support))
        assert (total + gap) % 2 == 0 and (total - gap) % 2 == 0
        assert sorted(((total + gap) // 2, (total - gap) // 2)) == sorted(values)
    return True


def main():
    bound = 12
    checked = 0
    for size in (1, 2):
        supports = ([(x,) for x in VERTICES] if size == 1
                    else list(combinations(VERTICES, 2)))
        for support in supports:
            for values in product(range(1, bound + 1), repeat=size):
                if size == 2 and sum(values) % 2 == 0:
                    continue
                check_one(support, values)
                checked += 1
    print(f"PASS: {checked} support/valuation patterns through {bound}")
    print("Checks: unique leader, exact star support, weighted profiles,")
    print("ordinary sum-edge identification, and endpoint reconstruction.")


if __name__ == "__main__":
    main()
