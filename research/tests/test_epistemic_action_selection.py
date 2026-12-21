import unittest
from fractions import Fraction as F

from research.epistemic_action_selection import evaluate


class EpistemicActionSelectionTests(unittest.TestCase):
    def test_irrelevant_query_has_more_information_but_no_decision_value(self):
        result = evaluate()
        self.assertEqual(result["query_A_information_bits"], 1)
        self.assertEqual(result["query_B_information_bits"], 2)
        self.assertEqual(result["query_B_gross_decision_gain"], F(0))

    def test_relevant_query_wins_after_costs(self):
        result = evaluate()
        self.assertEqual(result["baseline_decision_value"], F(1, 2))
        self.assertEqual(result["query_A_gross_decision_gain"], F(1, 2))
        self.assertEqual(result["query_A_net_value"], F(3, 10))
        self.assertEqual(result["query_B_net_value"], -F(1, 100))
        self.assertGreater(result["query_A_net_value"], result["query_B_net_value"])


if __name__ == "__main__":
    unittest.main()
