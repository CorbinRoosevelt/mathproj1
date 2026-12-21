import unittest
from fractions import Fraction as F

from research.epistemic_inquiry_benchmark import InquiryEpisode, Task


class InquiryBenchmarkTests(unittest.TestCase):
    def test_temporary_route_calibrated_search(self):
        episode = InquiryEpisode(Task("A", (1, 0), "temporary"))
        self.assertEqual(episode.probe(F(1, 2)), "BLOCKED")
        episode.query(1, F(1, 2))
        result = episode.retry(F(1, 2))
        self.assertEqual(result[0], "SUCCESS")
        self.assertEqual(episode.link_xor(), 1)
        candidates = episode.generate_hypotheses()
        self.assertEqual(candidates, ((1, 0),))
        self.assertTrue(episode.verify(candidates[0]))
        self.assertEqual(episode.cost, F(21, 10))
        audit = episode.audit()
        self.assertTrue(audit["propensities_valid"])
        self.assertTrue(audit["provenance_complete"])
        self.assertTrue(audit["all_actions_logged"])
        self.assertTrue(audit["verified"])

    def test_exhausted_route_is_abandoned_not_retried(self):
        episode = InquiryEpisode(Task("B", (0, 1), "exhausted"))
        self.assertEqual(episode.probe(), "EXHAUSTED")
        episode.query(1)
        episode.query(0)
        self.assertEqual(episode.link_xor(), 1)
        candidates = episode.generate_hypotheses()
        self.assertEqual(candidates, ((0, 1),))
        self.assertTrue(episode.verify(candidates[0]))
        self.assertEqual(episode.cost, F(14, 5))

    def test_fixed_direct_search(self):
        episode = InquiryEpisode(Task("A", (1, 1), "exhausted"))
        episode.query(0)
        episode.query(1)
        episode.link_xor()
        candidates = episode.generate_hypotheses()
        self.assertTrue(episode.verify(candidates[0]))
        self.assertEqual(episode.cost, F(12, 5))

    def test_retry_requires_prerequisite(self):
        episode = InquiryEpisode(Task("A", (0, 0), "temporary"))
        with self.assertRaises(RuntimeError):
            episode.retry()

    def test_stop_is_explicit_and_logged(self):
        episode = InquiryEpisode(Task("B", (1, 0), "exhausted"))
        episode.stop("budget exhausted", F(1, 3))
        self.assertTrue(episode.stopped)
        self.assertEqual(episode.log[-1]["action"], "STOP")
        self.assertEqual(episode.log[-1]["outcome"], "budget exhausted")
        with self.assertRaises(RuntimeError):
            episode.query(0)

    def test_hypothesis_set_reflects_partial_information(self):
        episode = InquiryEpisode(Task("A", (1, 0), "temporary"))
        episode.query(0)
        self.assertEqual(len(episode.generate_hypotheses()), 2)


class TaskGeneratorTests(unittest.TestCase):
    def test_seed_reproducibility(self):
        from research.epistemic_inquiry_task_generator import sample_tasks
        self.assertEqual(sample_tasks(2026, 20), sample_tasks(2026, 20))

    def test_stratum_conditioned_route_extremes(self):
        from research.epistemic_inquiry_task_generator import TaskLaw, sample_tasks
        all_a_temporary = sample_tasks(
            1, 10, TaskLaw(p_stratum_a=1, p_temporary_a=1, p_temporary_b=0)
        )
        self.assertTrue(all(t.stratum == "A" and t.route_type == "temporary" for t in all_a_temporary))
        all_b_exhausted = sample_tasks(
            1, 10, TaskLaw(p_stratum_a=0, p_temporary_a=1, p_temporary_b=0)
        )
        self.assertTrue(all(t.stratum == "B" and t.route_type == "exhausted" for t in all_b_exhausted))


if __name__ == "__main__":
    unittest.main()
