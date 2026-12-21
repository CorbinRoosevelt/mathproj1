import unittest
from fractions import Fraction as F

from research.typed_relation_index_feature_noise import (
    compare_dropout_dependence,
    expected_candidate_counts,
)


class TypedRelationIndexFeatureNoiseTests(unittest.TestCase):
    def test_single_channel_exact_probabilities(self):
        result = expected_candidate_counts(
            120, 51, [F(9, 10)], [F(1, 20)], mode="union"
        )
        self.assertEqual(result["true_pair_candidate_probability"], F(81, 100))
        self.assertEqual(result["false_pair_candidate_probability"], F(1, 400))
        self.assertEqual(result["expected_true_positives"], F(4131, 100))
        self.assertEqual(result["expected_false_positives"], F(7089, 400))

    def test_union_channels_raise_recall_but_add_false_candidates(self):
        result = expected_candidate_counts(
            120, 51, [F(9, 10), F(9, 10)],
            [F(1, 20), F(1, 20)], mode="union"
        )
        self.assertEqual(result["true_pair_candidate_probability"], F(9639, 10000))
        self.assertEqual(result["false_pair_candidate_probability"], F(799, 160000))
        self.assertEqual(result["expected_true_positives"], F(491589, 10000))
        self.assertEqual(result["expected_false_positives"], F(5664111, 160000))

    def test_intersection_channels_trade_recall_for_precision(self):
        result = expected_candidate_counts(
            120, 51, [F(9, 10), F(9, 10)],
            [F(1, 20), F(1, 20)], mode="intersection"
        )
        self.assertEqual(result["true_pair_candidate_probability"], F(6561, 10000))
        self.assertEqual(result["false_pair_candidate_probability"], F(1, 160000))
        self.assertEqual(result["ratio_of_expected_counts"], F(104976, 105115))

    def test_union_has_higher_recall_than_intersection(self):
        union = expected_candidate_counts(20, 5, [F(4, 5)] * 2, [F(1, 10)] * 2, "union")
        intersection = expected_candidate_counts(20, 5, [F(4, 5)] * 2, [F(1, 10)] * 2, "intersection")
        self.assertGreater(
            union["true_pair_candidate_probability"],
            intersection["true_pair_candidate_probability"],
        )
        self.assertGreater(
            union["false_pair_candidate_probability"],
            intersection["false_pair_candidate_probability"],
        )

    def test_common_dropout_reduces_multi_channel_gain(self):
        result = compare_dropout_dependence(F(9, 10), F(1, 5), 2)
        self.assertEqual(result["one_channel"], F(324, 625))
        self.assertEqual(result["independent_dropout_union"], F(300024, 390625))
        self.assertEqual(result["common_dropout_union"], F(9639, 15625))
        self.assertLess(
            result["common_dropout_union"],
            result["independent_dropout_union"],
        )
        self.assertGreater(
            result["common_dropout_union"],
            result["one_channel"],
        )

    def test_invalid_dropout_parameters_are_rejected(self):
        with self.assertRaises(ValueError):
            compare_dropout_dependence(F(3, 2), F(1, 5), 2)
        with self.assertRaises(ValueError):
            compare_dropout_dependence(F(9, 10), F(1, 5), 0)

    def test_invalid_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            expected_candidate_counts(1, 0, [F(1)], [F(0)])
        with self.assertRaises(ValueError):
            expected_candidate_counts(5, 11, [F(1)], [F(0)])
        with self.assertRaises(ValueError):
            expected_candidate_counts(5, 1, [F(1)], [F(0), F(0)])
        with self.assertRaises(ValueError):
            expected_candidate_counts(5, 1, [F(3, 2)], [F(0)])
        with self.assertRaises(ValueError):
            expected_candidate_counts(5, 1, [F(1)], [F(0)], mode="xor")


if __name__ == "__main__":
    unittest.main()
