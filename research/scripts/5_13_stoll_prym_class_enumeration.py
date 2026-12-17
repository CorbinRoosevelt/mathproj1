#!/usr/bin/env python3
# MISATTRIBUTED LEGACY PATH (2026-12-17): this script operates on the 11/61 diagonal genus-five curve with coefficients 61^2 and 11^2, NOT the 5/13 system. Preserved for historical reproducibility; do not use as 5/13 evidence. Correct 5/13 route: research/5_13_FULL_COVER_E0_AND_GENUS5.md.
"""Exact F_2 enumeration of Stoll's Prym classes for a diagonal genus-5 curve.

The ten symbols D_ij are indexed by the edges of K_5. In the even
subspace of F_2^10, differences D_ij-D_kl are represented by e_ij+e_kl.
The four independent relations are star_i+star_0=0 for i=1,...,4,
coming from sum_{j != i} D_ij = 2L. Their quotient has dimension five.

This verifies, without a CAS:
  * exactly 30 of the 31 nonzero classes are differences of two D_ij;
  * 15 classes have a disjoint-edge (Stoll Case 1) representation;
  * 15 have adjacent-edge (Stoll Case 2) representations;
  * each Case 1 class has one edge-pair representation (four choices of
    endpoint representatives in Stoll's construction);
  * each Case 2 class has two edge-pair representations;
  * the unique omitted class is represented by the six edges of a K_4.

The count 60+30=90 is exactly Stoll's 90 elliptic-curve candidates before
adding the optional 2-isogenous alternatives.
"""

from itertools import combinations
from collections import defaultdict, Counter

VERTICES = range(5)
EDGES = list(combinations(VERTICES, 2))
EDGE_INDEX = {e: i for i, e in enumerate(EDGES)}


def edge_bit(e):
    return 1 << EDGE_INDEX[tuple(sorted(e))]


def star(v):
    out = 0
    for e in EDGES:
        if v in e:
            out ^= edge_bit(e)
    return out


# Binary row-echelon basis with highest set bit as pivot.
def insert(basis, value):
    x = value
    for p in sorted(basis, reverse=True):
        if (x >> p) & 1:
            x ^= basis[p]
    if x:
        basis[x.bit_length() - 1] = x


def reduce_mod_relations(value, basis):
    x = value
    for p in sorted(basis, reverse=True):
        if (x >> p) & 1:
            x ^= basis[p]
    return x


relations = [star(i) ^ star(0) for i in range(1, 5)]
basis = {}
for relation in relations:
    insert(basis, relation)

assert len(basis) == 4
assert all(sum((x >> i) & 1 for i in range(10)) % 2 == 0
           for x in relations)

# The even-weight subspace modulo four relations has dimension 9-4=5.
all_classes = {
    reduce_mod_relations(x, basis)
    for x in range(1 << 10)
    if x.bit_count() % 2 == 0
}
assert len(all_classes) == 32

representations = defaultdict(list)
for e, f in combinations(EDGES, 2):
    value = reduce_mod_relations(edge_bit(e) ^ edge_bit(f), basis)
    representations[value].append((e, f))

assert len(representations) == 30
assert 0 not in representations
assert set(representations) <= all_classes
missing = all_classes - set(representations)
assert len(missing) == 2 and 0 in missing
missing_nonzero = next(iter(missing - {0}))

def case(pair):
    e, f = pair
    return 1 if set(e).isdisjoint(f) else 2

case_counts = Counter(case(reps[0]) for reps in representations.values())
rep_counts = Counter(len(reps) for reps in representations.values())
assert case_counts == {1: 15, 2: 15}
assert rep_counts == {1: 15, 2: 15}
assert all(case(reps[0]) == 1 and len(reps) == 1
           for reps in representations.values() if case(reps[0]) == 1)
assert all(case(reps[0]) == 2 and len(reps) == 2
           and all(case(rep) == 2 for rep in reps)
           for reps in representations.values() if case(reps[0]) == 2)

# The omitted class is exactly the sum of all six edges in a K_4.
k4 = [e for e in EDGES if e[0] < 4 and e[1] < 4]
k4_value = 0
for e in k4:
    k4_value ^= edge_bit(e)
assert reduce_mod_relations(k4_value, basis) == missing_nonzero

# Stoll's number of actual genus-one models:
# Case 1: 15 T classes, 4 choices of representatives each.
# Case 2: 15 T classes, 2 representations each.
assert 15 * 4 + 15 * 2 == 90

print("relation rank =", len(basis), "quotient dimension =", 5)
print("represented nonzero T classes =", len(representations))
print("Case 1 / disjoint-edge classes =", case_counts[1])
print("Case 2 / adjacent-edge classes =", case_counts[2])
print("representation multiplicities =", dict(rep_counts))
print("elliptic genus-one models =", 15*4, "+", 15*2, "=", 90)
print("unique omitted class representative edges =", k4)
print("all exact F_2 assertions passed")
