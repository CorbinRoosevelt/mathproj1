import unittest

from research.constructional_correspondence import (
    App, Var, check_context_transfer, check_homomorphism,
    cyclic_group, enumerate_homomorphisms,
)


class ConstructionalCorrespondenceTests(unittest.TestCase):
    def test_identity_and_context_transfer(self):
        algebra = cyclic_group(4)
        identity = {x: x for x in algebra.carrier}
        cert = check_homomorphism(algebra, algebra, identity)
        self.assertTrue(cert.preserved)
        self.assertEqual(cert.checked_equations, 21)
        term = App("+", App("-", Var("x")), App("+", Var("y"), Var("x")))
        preserved, rows = check_context_transfer(term, algebra, algebra, identity, ("x", "y"))
        self.assertTrue(preserved)
        self.assertEqual(len(rows), 16)

    def test_mod_four_to_mod_two_quotient(self):
        z4, z2 = cyclic_group(4), cyclic_group(2)
        mapping = {"0": "0", "1": "1", "2": "0", "3": "1"}
        cert = check_homomorphism(z4, z2, mapping)
        self.assertTrue(cert.preserved)
        term = App("+", Var("x"), App("-", Var("y")))
        self.assertTrue(check_context_transfer(term, z4, z2, mapping, ("x", "y"))[0])

    def test_bad_map_returns_counterexample(self):
        z4 = cyclic_group(4)
        mapping = {"0": "0", "1": "0", "2": "1", "3": "1"}
        cert = check_homomorphism(z4, z4, mapping)
        self.assertFalse(cert.preserved)
        self.assertTrue(cert.failures)

    def test_exact_endomorphism_count(self):
        z4 = cyclic_group(4)
        self.assertEqual(len(enumerate_homomorphisms(z4, z4)), 4)

    def test_signature_mismatch_rejected(self):
        with self.assertRaises(ValueError):
            check_homomorphism(cyclic_group(2), cyclic_group(3), {})


if __name__ == "__main__":
    unittest.main()
