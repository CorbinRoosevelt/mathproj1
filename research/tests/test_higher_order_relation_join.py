import unittest

from research.higher_order_relation_join import (
    RelationFact,
    indexed_compositions,
    naive_compositions,
)


RULES = {("PARENT", "PARENT"): "GRANDPARENT"}


class HigherOrderRelationJoinTests(unittest.TestCase):
    def test_two_hop_composition_preserves_provenance(self):
        facts = (
            RelationFact("Alice", "PARENT", "Bob", "birth-record-1"),
            RelationFact("Bob", "PARENT", "Carol", "birth-record-2"),
        )
        result = indexed_compositions(facts, RULES)
        self.assertEqual(len(result.candidates), 1)
        candidate = result.candidates[0]
        self.assertEqual(candidate.claim, ("Alice", "GRANDPARENT", "Carol"))
        self.assertEqual(
            tuple(f.provenance for f in candidate.premises),
            ("birth-record-1", "birth-record-2"),
        )

    def test_indexed_join_matches_all_pairs_baseline(self):
        facts = (
            RelationFact("A", "PARENT", "B", "p1"),
            RelationFact("B", "PARENT", "C", "p2"),
            RelationFact("X", "KNOWS", "Y", "p3"),
        )
        indexed = indexed_compositions(facts, RULES)
        naive = naive_compositions(facts, RULES)
        self.assertEqual(indexed.candidates, naive.candidates)
        self.assertEqual(indexed.pair_checks, 1)
        self.assertEqual(naive.pair_checks, 9)

    def test_sparse_thousand_fact_case_reduces_pair_checks(self):
        facts = []
        expected = set()
        for i in range(20):
            a, b, c = f"A{i}", f"B{i}", f"C{i}"
            facts.append(RelationFact(a, "PARENT", b, f"left-{i}"))
            facts.append(RelationFact(b, "PARENT", c, f"right-{i}"))
            expected.add((a, "GRANDPARENT", c))
        for i in range(960):
            facts.append(RelationFact(f"X{i}", "PARENT", f"Y{i}", f"isolated-{i}"))

        indexed = indexed_compositions(facts, RULES)
        naive = naive_compositions(facts, RULES)
        self.assertEqual({c.claim for c in indexed.candidates}, expected)
        self.assertEqual(indexed.candidates, naive.candidates)
        self.assertEqual(indexed.pair_checks, 20)
        self.assertEqual(naive.pair_checks, 1_000_000)
        self.assertEqual(indexed.index_lookups, 1_000)

    def test_high_degree_hub_can_still_expand_quadratically(self):
        facts = []
        for i in range(20):
            facts.append(RelationFact(f"Parent{i}", "PARENT", "Hub", f"in-{i}"))
        for i in range(20):
            facts.append(RelationFact("Hub", "PARENT", f"Child{i}", f"out-{i}"))
        result = indexed_compositions(facts, RULES)
        self.assertEqual(len(result.candidates), 400)
        self.assertEqual(result.pair_checks, 400)

    def test_unknown_composition_rule_produces_no_candidate(self):
        facts = (
            RelationFact("A", "KNOWS", "B", "p1"),
            RelationFact("B", "PARENT", "C", "p2"),
        )
        result = indexed_compositions(facts, RULES)
        self.assertEqual(result.candidates, ())

    def test_invalid_fact_and_rule_are_rejected(self):
        with self.assertRaises(ValueError):
            RelationFact("", "PARENT", "B", "p")
        with self.assertRaises(ValueError):
            indexed_compositions(
                (RelationFact("A", "PARENT", "B", "p"),),
                {("PARENT",): "X"},
            )


if __name__ == "__main__":
    unittest.main()
