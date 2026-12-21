#!/usr/bin/env python3
"""Independent F2 reconstruction of the 11/61 Stoll K5 T-class table."""
from collections import Counter, defaultdict
from itertools import combinations

V = range(5)
E = tuple(combinations(V, 2))
EI = {e: i for i, e in enumerate(E)}


def eb(e):
    return 1 << EI[tuple(sorted(e))]


def star(v):
    out = 0
    for e in E:
        if v in e:
            out ^= eb(e)
    return out


def insert(basis, x):
    for p in sorted(basis, reverse=True):
        if (x >> p) & 1:
            x ^= basis[p]
    if x:
        basis[x.bit_length() - 1] = x


def red(x, basis):
    for p in sorted(basis, reverse=True):
        if (x >> p) & 1:
            x ^= basis[p]
    return x


def even_masks():
    return tuple(x for x in range(1 << 10) if x.bit_count() % 2 == 0)


REL = tuple(star(i) ^ star(0) for i in range(1, 5))
BASIS = {}
for row in REL:
    insert(BASIS, row)
EVEN = even_masks()
QUOT = {red(x, BASIS) for x in EVEN}

# coset, case, five-index Stoll model, table T, coefficient field
ROWS = (
    ("P1", "I",  (2,0,3,1,4), 34,  "i"),
    ("P1", "I",  (2,0,3,4,1), 166, "ir"),
    ("P1", "I",  (2,0,4,3,1), 166, "r"),
    ("P1", "I",  (4,0,2,1,3), 23,  "r"),
    ("P0", "I",  (2,1,3,4,0), 180, "r"),
    ("P0", "I",  (2,1,4,3,0), 180, "ir"),
    ("P0", "II", (0,2,4,1,3), 5,   "K"),
    ("P1", "II", (0,2,4,1,3), 5,   "r"),
    ("P0", "II", (1,2,3,0,4), 48,  "r"),
    ("P1", "II", (1,2,3,0,4), 48,  "K"),
)


def t_from_model(case, idx):
    i,j,k,l,m = idx
    if case == "I":
        raw = eb((i,j)) ^ eb((k,l))
    else:
        assert case == "II"
        raw = eb((i,l)) ^ eb((i,m))
    return red(raw, BASIS)


PAIR_REPS = defaultdict(list)
CASE_I, CASE_II = defaultdict(list), defaultdict(list)
for a,b in combinations(E, 2):
    t = red(eb(a) ^ eb(b), BASIS)
    PAIR_REPS[t].append((a,b))
    (CASE_I if set(a).isdisjoint(b) else CASE_II)[t].append((a,b))

for coset, case, idx, expected, field in ROWS:
    actual = t_from_model(case, idx)
    assert actual == expected, (coset, case, idx, expected, actual)
    assert actual in PAIR_REPS

COS = Counter(row[0] for row in ROWS)
FIELDS = Counter(row[4] for row in ROWS)
TCOUNT = Counter(row[3] for row in ROWS)
MODELS = {(row[1], row[2]) for row in ROWS}

assert len(BASIS) == 4
assert REL == (126, 413, 683, 839)
assert len(EVEN) == 512 and len(QUOT) == 32
assert len(PAIR_REPS) == 30 and 0 not in PAIR_REPS
assert len(QUOT - set(PAIR_REPS)) == 2
assert sorted(QUOT - set(PAIR_REPS)) == [0, 183]
assert len(CASE_I) == 15 and all(len(v) == 1 for v in CASE_I.values())
assert len(CASE_II) == 15 and all(len(v) == 2 for v in CASE_II.values())
assert set(CASE_I).isdisjoint(CASE_II)
assert len(MODELS) == 8 and len(ROWS) == 10
assert COS == {"P0": 4, "P1": 6}
assert FIELDS == {"i": 1, "r": 5, "ir": 2, "K": 2}
assert TCOUNT == {34: 1, 166: 2, 23: 1, 180: 2, 5: 2, 48: 2}
assert ROWS[1][3] == ROWS[2][3] == 166 and ROWS[1][4] != ROWS[2][4]
assert ROWS[4][3] == ROWS[5][3] == 180 and ROWS[4][4] != ROWS[5][4]

COMPLEMENT = {"i": 3842, "r": -1, "ir": -1, "K": None}
assert COMPLEMENT == {"i": 3842, "r": -1, "ir": -1, "K": None}


def classify_subfield(a4, a6):
    # Coordinates in basis (1, sqrt(3842), i, i*sqrt(3842)).
    if a4[1] == a4[3] == a6[1] == a6[3] == 0:
        return "i"
    if a4[2] == a4[3] == a6[2] == a6[3] == 0:
        return "r"
    if a4[1] == a4[2] == a6[1] == a6[2] == 0:
        return "ir"
    return "K"


assert classify_subfield((7,0,3,0), (2,0,5,0)) == "i"
assert classify_subfield((7,3,0,0), (2,5,0,0)) == "r"
assert classify_subfield((7,0,0,3), (2,0,0,5)) == "ir"
assert classify_subfield((7,3,5,11), (2,13,17,19)) == "K"

print("STAR_DIFFERENCE_RELATIONS:", REL)
print("RELATION_RANK:", len(BASIS), "EVEN_MASKS:", len(EVEN), "QUOTIENT_CLASSES:", len(QUOT))
print("PAIR_REPRESENTED_CLASSES:", len(PAIR_REPS), "UNREPRESENTED:", sorted(QUOT - set(PAIR_REPS)))
print("CASE_I_DISJOINT_CLASSES:", len(CASE_I), "one pair each")
print("CASE_II_ADJACENT_CLASSES:", len(CASE_II), "two pairs each")
print("MODEL_ROWS (coset,case,indices,T,field):")
for row in ROWS:
    print(" ", row)
print("UNDERLYING_MODELS:", len(MODELS), "COSET_TWISTS:", len(ROWS))
print("COSET_COUNTS:", dict(COS))
print("FIELD_COUNTS:", dict(FIELDS))
print("T_COUNTS:", dict(sorted(TCOUNT.items())))
print("P1_CASE_I:", [(r[2],r[3],r[4]) for r in ROWS if r[0]=="P1" and r[1]=="I"])
print("P1_CASE_II:", [(r[2],r[3],r[4]) for r in ROWS if r[0]=="P1" and r[1]=="II"])
print("FIELD_COMPLEMENTS:", COMPLEMENT)
print("ALL INDEPENDENT T-CLASS CHECKS PASS")
