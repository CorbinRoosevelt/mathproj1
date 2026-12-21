import unittest
from fractions import Fraction as F

from research.mixed_epistemic_regime_seed_audit import (
    audit_all,
    r1_entailed_derivation,
    r2_underdetermined_query,
    r3_simulation_vs_measurement,
    r4_source_posterior,
    r5_graph_representation,
)


class MixedEpistemicRegimeSeedAuditTests(unittest.TestCase):
    def test_r1_is_entailed_without_external_acquisition(self):
        result = r1_entailed_derivation()
        self.assertEqual(result["status"], "ENTAILED")
        self.assertEqual(result["value"], 42)

    def test_r2_is_underdetermined_until_intervention(self):
        result = r2_underdetermined_query()
        self.assertEqual(result["status_before"], "UNDERDETERMINED")
        self.assertEqual(result["status_after"], "ENTAILED")
        self.assertEqual(result["surviving_worlds"], ("w1",))

    def test_r3_simulation_does_not_identify_external_model(self):
        result = r3_simulation_vs_measurement()
        self.assertEqual(result["candidates_after_simulation"], ("M0", "M1"))
        self.assertEqual(result["candidates_after_measurement"], ("M1",))

    def test_r4_preserves_source_uncertainty(self):
        result = r4_source_posterior()
        self.assertEqual(result["posterior"], F(4, 5))
        self.assertNotEqual(result["posterior"], F(1))

    def test_r5_uses_structure_not_surface_labels(self):
        result = r5_graph_representation()
        self.assertTrue(result["positive_isomorphic"])
        self.assertTrue(result["negative_nonisomorphic"])
        self.assertEqual(result["cycle_component_count"], 1)
        self.assertEqual(result["two_triangles_component_count"], 2)

    def test_combined_audit(self):
        self.assertEqual(set(audit_all()), {"R1", "R2", "R3", "R4", "R5"})


if __name__ == "__main__":
    unittest.main()
