import unittest
from math import gcd

from research.constructional_correspondence_audit import (
    audit_cyclic_map, enumerate_cyclic_correspondences, summarize_cyclic_search,
)


class CorrespondenceAuditTests(unittest.TestCase):
    def test_singleton_target_is_flagged_not_mistaken_for_strong_evidence(self):
        audit = audit_cyclic_map(4, 1, {"0": "0", "1": "0", "2": "0", "3": "0"})
        self.assertTrue(audit.preserves_operations)
        self.assertTrue(audit.target_is_singleton)
        self.assertTrue(audit.is_constant)
        self.assertFalse(audit.is_injective)
        self.assertIn("singleton-target: every source element has the same image",
                      audit.warning_labels)

    def test_quotient_map_is_surjective_but_not_injective(self):
        audit = audit_cyclic_map(4, 2, {"0": "0", "1": "1", "2": "0", "3": "1"})
        self.assertTrue(audit.preserves_operations)
        self.assertTrue(audit.is_surjective)
        self.assertFalse(audit.is_injective)
        self.assertFalse(audit.is_bijective)

    def test_small_cyclic_search_matches_gcd_count_oracle(self):
        records = enumerate_cyclic_correspondences(6)
        for m in range(1, 7):
            for n in range(1, 7):
                count = sum(1 for r in records if r[0] == m and r[1] == n)
                self.assertEqual(count, gcd(m, n))

    def test_search_summary_counts_all_maps(self):
        summary = summarize_cyclic_search(4)
        self.assertEqual(summary["candidate_maps_verified"], 36)
        self.assertEqual(summary["candidate_maps_verified"],
                         summary["preserving_maps"])
        self.assertGreater(summary["constant_maps"], 0)
        self.assertGreater(summary["bijective_maps"], 0)

    def test_invalid_bound_rejected(self):
        with self.assertRaises(ValueError):
            enumerate_cyclic_correspondences(0)


if __name__ == "__main__":
    unittest.main()
