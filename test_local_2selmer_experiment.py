"""Regression checks for the exploratory fixed-fiber 2-Selmer prototype.

These tests check internal algebraic consistency and agreement between two
implementations. They do NOT independently certify the local Kummer bases;
that still requires a Magma/Sage or hand-verifiable covering-curve check.
"""
import unittest

import local_2selmer_experiment as s


class SelmerPrototypeChecks(unittest.TestCase):
    def test_torsion_kummer_class_from_root_differences(self):
        for m, n in ((3, 2), (4, 1), (5, 4), (80, 33)):
            U, V = m*m-n*n, 2*m*n
            d = U*U-V*V
            e1, e2, e3 = 2*V*V, -2*V*V, -(4*U*U-2*V*V)
            # At T2=(e2,0), coordinate 1=e2-e1,
            # coordinate 2=(e2-e1)(e2-e3), coordinate 3=e2-e3.
            raw = (e2-e1, (e2-e1)*(e2-e3), e2-e3)
            expected = (-1, -d, d)
            for x, y in zip(raw, expected):
                self.assertEqual(s.qclass_2(x), s.qclass_2(y))
            for p in set(s.factorint(U)) | set(s.factorint(V)) | set(s.factorint(d)):
                if p != 2:
                    for x, y in zip(raw, expected):
                        self.assertEqual(s.qclass_odd(x, p), s.qclass_odd(y, p))

    def test_two_adic_images_have_dimension_three(self):
        for q, d in ((2, 161), (3, -119), (4, 41), (5, -1519)):
            basis = s.two_adic_basis(q, d)
            image = s.span(basis)
            self.assertEqual(len(image), 8)
            # Each triple has square product, as required by the norm-one
            # description of H^1(Q_2,E[2]).
            for vector in basis:
                self.assertEqual(tuple(vector[i] ^ vector[i+3] ^ vector[i+6]
                                       for i in range(3)), (0, 0, 0))

    def test_odd_local_images_have_dimension_two(self):
        cases = [
            (3, "U", 15, 8, 161),
            (5, "U", 5, 12, -119),
            (3, "V", 5, 12, -119),
            (5, "V", 21, 20, 41),
            (7, "d", 5, 12, -119),
            (17, "d", 5, 12, -119),
        ]
        for p, kind, U, V, d in cases:
            basis = s.odd_local_basis(p, kind, U, V, d)
            self.assertEqual(len(s.span(basis)), 4)
            for vector in basis:
                self.assertEqual(tuple(vector[i] ^ vector[i+2] ^ vector[i+4]
                                       for i in range(2)), (0, 0))

    def test_bruteforce_and_linear_selmer_agree(self):
        pairs = ((3, 2), (4, 1), (5, 2), (5, 4), (7, 2), (7, 4),
                 (80, 33), (94, 93))
        for m, n in pairs:
            brute = s.global_selmer_dimension(m, n)
            linear = s.global_selmer_dimension_linear(m, n)
            self.assertEqual(brute["selmer_dimension"],
                             linear["selmer_dimension"])

    def test_three_small_fiber_candidates(self):
        expected = {(3, 2): 2, (4, 1): 2, (5, 4): 2}
        for pair, dimension in expected.items():
            self.assertEqual(s.global_selmer_dimension(*pair)["selmer_dimension"],
                             dimension)

    def test_reduction_counts(self):
        expected = {
            (3, 2): [(11, 8), (13, 8)],
            (4, 1): [(11, 8), (13, 16)],
            (5, 4): [(11, 8), (13, 16)],
        }
        for (m, n), counts in expected.items():
            got = [(p, s.point_count_mod_p(m, n, p)) for p in (11, 13)]
            self.assertEqual(got, counts)


if __name__ == "__main__":
    unittest.main()
