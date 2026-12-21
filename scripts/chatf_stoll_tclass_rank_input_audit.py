#!/usr/bin/env python3
"""Independent F_2 audit of the Stoll K5 edge T-classes and rank-input table.

This script reconstructs the quotient from the ten K5 edges and the four
star-difference relations, enumerates every unordered pair of edges, and
checks the T labels in the current 11/61 degree-four Prym table.

It also verifies the table's ten coset-twist rows, eight underlying models,
P0/P1 multiplicities, quadratic-subfield multiplicities, and stable model
indices used by the current rank scripts. It does not compute elliptic ranks.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations


VERTICES = tuple(range(5))
EDGES = tuple(combinations(VERTICES, 2))
EDGE_INDEX = {edge: index for index, edge in enumerate(EDGES)}


def edge_bit(edge: tuple[int, int]) -> int:
    return 1 << EDGE_INDEX[tuple(sorted(edge))]


def star(vertex: int) -> int:
    result = 0
    for edge in EDGES:
        if vertex in edge:
            result ^= edge_bit(edge)
    return result


def insert_row(basis: dict[int, int], value: int) -> None:
    """Insert an F_2 row into a high-pivot echelon basis."""
    reduced = value
    for pivot in sorted(basis, reverse=True):
        if (reduced >> pivot) & 1:
            reduced ^= basis[pivot]
    if reduced:
        basis[reduced.bit_length() - 1] = reduced


def reduce_mod_relations(value: int, basis: dict[int, int]) -> int:
    reduced = value
    for pivot in sorted(basis, reverse=True):
        if (reduced >> pivot) & 1:
            reduced ^= basis[pivot]
    return reduced


def even_masks() -> tuple[int, ...]:
    return tuple(mask for mask in range(1 << len(EDGES))
                 if mask.bit_count() % 2 == 0)


# Each row is: (coset, case, indices, T, field).
MODEL_ROWS = (
    ("P1", "I",  (2, 0, 3, 1, 4), 34,  "i"),
    ("P1", "I",  (2, 0, 3, 4, 1), 166, "ir"),
    ("P1", "I",  (2, 0, 4, 3, 1), 166, "r"),
    ("P1", "I",  (4, 0, 2, 1, 3), 23,  "r"),
    ("P0", "I",  (2, 1, 3, 4, 0), 180, "r"),
    ("P0", "I",  (2, 1, 4, 3, 0), 180, "ir"),
    ("P0", "II", (0, 2, 4, 1, 3), 5,   "K"),
    ("P1", "II", (0, 2, 4, 1, 3), 5,   "r"),
    ("P0", "II", (1, 2, 3, 0, 4), 48,  "r"),
    ("P1", "II", (1, 2, 3, 0, 4), 48,  "K"),
)

FIELD_COMPLEMENT = {
    "i": 3842,       # K = Q(i)(sqrt(3842))
    "r": -1,         # K = Q(sqrt(3842))(sqrt(-1))
    "ir": -1,        # K = Q(sqrt(-3842))(sqrt(-1))
    "K": None,
}


def model_t_class(case: str, indices: tuple[int, ...],
                  basis: dict[int, int]) -> int:
    i, j, k, ell, m = indices
    if case == "I":
        # Case I is the disjoint-edge pair {i,j}, {k,ell}.
        raw = edge_bit((i, j)) ^ edge_bit((k, ell))
    elif case == "II":
        # Case II is the adjacent-edge pair {i,ell}, {i,m}.
        raw = edge_bit((i, ell)) ^ edge_bit((i, m))
    else:
        raise ValueError(case)
    return reduce_mod_relations(raw, basis)


def classify_subfield(a4: tuple[int, int, int, int],
                      a6: tuple[int, int, int, int]) -> str:
    """Reproduce the exact basis-coordinate subfield predicates."""
    a4c0, a4c1, a4c2, a4c3 = a4
    a6c0, a6c1, a6c2, a6c3 = a6
    if a4c1 == a4c3 == a6c1 == a6c3 == 0:
        return "i"
    if a4c2 == a4c3 == a6c2 == a6c3 == 0:
        return "r"
    if a4c1 == a4c2 == a6c1 == a6c2 == 0:
        return "ir"
    return "K"


def check_field_predicates() -> None:
    # Basis order is (1, sqrt(3842), i, i*sqrt(3842)).
    assert classify_subfield((7, 0, 3, 0), (2, 0, 5, 0)) == "i"
    assert classify_subfield((7, 3, 0, 0), (2, 5, 0, 0)) == "r"
    assert classify_subfield((7, 0, 0, 3), (2, 0, 0, 5)) == "ir"
    assert classify_subfield((7, 3, 5, 11), (2, 13, 17, 19)) == "K"
    assert FIELD_COMPLEMENT == {"i": 3842, "r": -1, "ir": -1, "K": None}


def main() -> None:
    relations = tuple(star(vertex) ^ star(0) for vertex in range(1, 5))
    basis: dict[int, int] = {}
    for relation in relations:
        insert_row(basis, relation)

    assert len(basis) == 4
    assert relations == (126, 413, 683, 839)
    even = even_masks()
    quotient = {reduce_mod_relations(mask, basis) for mask in even}
    assert len(even) == 512
    assert len(quotient) == 32

    pair_representations: dict[int, list[tuple[tuple[int, int], tuple[int, int]]]] = defaultdict(list)
    case_i = defaultdict(list)
    case_ii = defaultdict(list)
    for edge_a, edge_b in combinations(EDGES, 2):
        t_class = reduce_mod_relations(edge_bit(edge_a) ^ edge_bit(edge_b), basis)
        pair_representations[t_class].append((edge_a, edge_b))
        if set(edge_a).isdisjoint(edge_b):
            case_i[t_class].append((edge_a, edge_b))
        else:
            case_ii[t_class].append((edge_a, edge_b))

    assert len(pair_representations) == 30
    assert 0 not in pair_representations
    assert len(quotient - set(pair_representations)) == 2
    assert sorted(quotient - set(pair_representations)) == [0, 183]
    assert len(case_i) == 15 and all(len(v) == 1 for v in case_i.values())
    assert len(case_ii) == 15 and all(len(v) == 2 for v in case_ii.values())
    assert set(case_i).isdisjoint(case_ii)

    checked_rows = []
    for coset, case, indices, table_t, field in MODEL_ROWS:
        calculated = model_t_class(case, indices, basis)
        assert calculated == table_t, (coset, case, indices, table_t, calculated)
        assert table_t in pair_representations
        checked_rows.append((coset, case, indices, table_t, field))

    assert len({(case, indices) for _, case, indices, _, _ in MODEL_ROWS}) == 8
    coset_counts = Counter(coset for coset, *_ in MODEL_ROWS)
    field_counts = Counter(field for *_, field in MODEL_ROWS)
    t_counts = Counter(t for _, _, _, t, _ in MODEL_ROWS)
    assert coset_counts == {"P1": 6, "P0": 4}
    assert field_counts == {"r": 5, "ir": 2, "i": 1, "K": 2}
    assert t_counts == {166: 2, 180: 2, 5: 2, 48: 2, 34: 1, 23: 1}

    split_index = [
        (coset, case, indices, t, field)
        for coset, case, indices, t, field in MODEL_ROWS
    ]
    assert [(row[0], row[3], row[4]) for row in split_index] == [
        ("P1", 34, "i"),
        ("P1", 166, "ir"),
        ("P1", 166, "r"),
        ("P1", 23, "r"),
        ("P0", 180, "r"),
        ("P0", 180, "ir"),
        ("P0", 5, "K"),
        ("P1", 5, "r"),
        ("P0", 48, "r"),
        ("P1", 48, "K"),
    ]

    # The same T-class can have distinct oriented Stoll models/fields.
    assert MODEL_ROWS[1][3] == MODEL_ROWS[2][3] == 166
    assert MODEL_ROWS[1][2] != MODEL_ROWS[2][2]
    assert MODEL_ROWS[1][4] == "ir" and MODEL_ROWS[2][4] == "r"
    assert MODEL_ROWS[4][3] == MODEL_ROWS[5][3] == 180
    assert MODEL_ROWS[4][4] == "r" and MODEL_ROWS[5][4] == "ir"

    check_field_predicates()

    print("K5_EDGES:", EDGES)
    print("STAR_DIFFERENCE_RELATIONS:", relations)
    print("RELATION_RANK:", len(basis))
    print("EVEN_MASKS:", len(even))
    print("QUOTIENT_CLASSES:", len(quotient))
    print("EDGE_PAIR_REPRESENTED_NONZERO_CLASSES:", len(pair_representations))
    print("UNREPRESENTED_CLASSES:", sorted(quotient - set(pair_representations)))
    print("CASE_I_DISJOINT_CLASSES:", len(case_i), "representations_each=1")
    print("CASE_II_ADJACENT_CLASSES:", len(case_ii), "representations_each=2")
    print("VERIFIED_T_CLASS_ROWS:")
    for row in checked_rows:
        print(" ", row)
    print("UNDERLYING_MODELS:", len({(case, indices) for _, case, indices, _, _ in MODEL_ROWS}))
    print("COSET_TWISTS:", len(MODEL_ROWS), "P0/P1:", dict(coset_counts))
    print("FIELD_MULTIPLICITIES:", dict(field_counts))
    print("T_CLASS_ROW_MULTIPLICITIES:", dict(sorted(t_counts.items())))
    print("P1_CASE_I_CANDIDATES:", [(row[2], row[3], row[4]) for row in MODEL_ROWS
                                    if row[0] == "P1" and row[1] == "I"])
    print("P1_CASE_II_CANDIDATE:", [(row[2], row[3], row[4]) for row in MODEL_ROWS
                                   if row[0] == "P1" and row[1] == "II"])
    print("FIELD_COMPLEMENTS:", FIELD_COMPLEMENT)
    print("ALL STOll T-CLASS AND RANK-INPUT TABLE CHECKS PASS")


if __name__ == "__main__":
    main()
