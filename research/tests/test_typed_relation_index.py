import unittest
from fractions import Fraction as F

from research.typed_relation_index import (
    InformationItem,
    all_pairs,
    evaluate_candidates,
    generate_candidates,
)


def planted_dataset():
    items = []
    positives = []
    for i in range(50):
        left, right = f"a{i:02d}", f"b{i:02d}"
        feature = ("mechanism", f"latent-{i:02d}")
        items.append(InformationItem(left, (f"alpha-{i}",), (feature, ("context", "general"))))
        items.append(InformationItem(right, (f"beta-{i}",), (feature, ("context", "general"))))
        positives.append((left, right))

    # One important broad-mechanism relation among a 20-item posting list.
    broad_ids = [f"broad-{i:02d}" for i in range(20)]
    for item_id in broad_ids:
        items.append(
            InformationItem(item_id, (f"domain-{item_id}",), (("mechanism", "conservation-law"), ("context", "general")))
        )
    positives.append((broad_ids[0], broad_ids[1]))
    return tuple(items), tuple(positives)


class TypedRelationIndexTests(unittest.TestCase):
    def test_typed_structural_index_finds_cross_domain_pairs(self):
        items, positives = planted_dataset()
        lexical = generate_candidates(items, max_df=10, feature_kinds={"lexical"})
        structural = generate_candidates(items, max_df=10, feature_kinds={"mechanism"})
        self.assertEqual(len(lexical), 0)
        result = evaluate_candidates(structural, positives)
        self.assertEqual(result["candidate_count"], 50)
        self.assertEqual(result["recall"], F(50, 51))
        self.assertEqual(result["precision"], F(1))

    def test_common_feature_threshold_trades_recall_for_candidate_volume(self):
        items, positives = planted_dataset()
        strict = generate_candidates(items, max_df=10, feature_kinds={"mechanism"})
        broad = generate_candidates(items, max_df=20, feature_kinds={"mechanism"})
        strict_result = evaluate_candidates(strict, positives)
        broad_result = evaluate_candidates(broad, positives)
        self.assertEqual(strict_result["recall"], F(50, 51))
        self.assertEqual(broad_result["recall"], F(1))
        self.assertEqual(len(strict), 50)
        self.assertEqual(len(broad), 240)
        self.assertLess(strict_result["candidate_count"], broad_result["candidate_count"])

    def test_ubiquitous_feature_recovers_all_pairs_but_destroys_sparsity(self):
        items, positives = planted_dataset()
        candidates = generate_candidates(items, max_df=None)
        self.assertEqual(len(candidates), len(all_pairs(items)))
        self.assertEqual(evaluate_candidates(candidates, positives)["recall"], F(1))

    def test_inverse_document_frequency_ranks_rare_shared_structure_first(self):
        items, positives = planted_dataset()
        candidates = generate_candidates(items, max_df=None)
        top = {candidate.pair for candidate in candidates[:50]}
        rare_positive = {tuple(sorted(pair)) for pair in positives[:50]}
        self.assertEqual(top, rare_positive)
        self.assertTrue(all(candidate.score == F(1, 2) + F(1, 120) for candidate in candidates[:50]))

    def test_candidate_generation_is_deterministic(self):
        items, _ = planted_dataset()
        self.assertEqual(
            generate_candidates(items, max_df=10),
            generate_candidates(reversed(items), max_df=10),
        )

    def test_duplicate_ids_are_rejected(self):
        items = (
            InformationItem("same", ("x",)),
            InformationItem("same", ("y",)),
        )
        with self.assertRaises(ValueError):
            generate_candidates(items)

    def test_invalid_common_feature_threshold_is_rejected(self):
        items, _ = planted_dataset()
        with self.assertRaises(ValueError):
            generate_candidates(items, max_df=1)

    def test_malformed_features_and_kind_filter_are_rejected(self):
        with self.assertRaises(ValueError):
            InformationItem(17)
        with self.assertRaises(ValueError):
            InformationItem("bad-lexical", ("",))
        with self.assertRaises(ValueError):
            InformationItem("bad-structural", structural_features=(("mechanism",),))
        items, _ = planted_dataset()
        with self.assertRaises(ValueError):
            generate_candidates(items, feature_kinds="mechanism")
        with self.assertRaises(ValueError):
            generate_candidates(items, max_df=2.5)


if __name__ == "__main__":
    unittest.main()
