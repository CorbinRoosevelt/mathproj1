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


class RelationGrammarTests(unittest.TestCase):
    def test_finite_confirmation_is_scope_limited(self):
        from research.epistemic_relation_grammar import PairEvidence, verify_relation
        evidence = [
            PairEvidence(0, 1, "query-pair-01"),
            PairEvidence(1, 0, "query-pair-10"),
        ]
        result = verify_relation("XOR", evidence, declared_complete=True)
        self.assertEqual(result["status"], "CONFIRMED")
        self.assertEqual(result["scope"], "declared finite verification domain only")

    def test_counterexample_retains_provenance(self):
        from research.epistemic_relation_grammar import PairEvidence, verify_relation
        evidence = [PairEvidence(0, 0, "heldout-query-00")]
        result = verify_relation("XOR", evidence, declared_complete=True)
        self.assertEqual(result["status"], "COUNTEREXAMPLE")
        self.assertEqual(result["provenance"], "heldout-query-00")


    def test_empty_evidence_cannot_confirm_relation(self):
        from research.epistemic_relation_grammar import verify_relation
        result = verify_relation("XOR", [], declared_complete=True)
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["reason"], "no verification evidence")

    def test_censored_evidence_forces_unresolved(self):
        from research.epistemic_relation_grammar import PairEvidence, verify_relation
        evidence = [
            PairEvidence(0, 1, "observed-01"),
            PairEvidence(1, 1, "missing-11", status="CENSORED"),
        ]
        result = verify_relation("XOR", evidence, declared_complete=True)
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["censored_provenance"], ("missing-11",))


class InquiryPolicyTests(unittest.TestCase):
    def test_direct_and_calibrated_policy_costs(self):
        from research.epistemic_inquiry_policies import DirectSearchPolicy, CalibratedProbePolicy
        direct = DirectSearchPolicy().run(InquiryEpisode(Task("A", (1, 0), "temporary")))
        probed = CalibratedProbePolicy().run(InquiryEpisode(Task("A", (1, 0), "temporary")))
        exhausted = CalibratedProbePolicy().run(InquiryEpisode(Task("B", (0, 1), "exhausted")))
        self.assertEqual(direct.cost, F(12, 5))
        self.assertEqual(probed.cost, F(21, 10))
        self.assertEqual(exhausted.cost, F(14, 5))

    def test_adaptive_policy_updates_from_logged_feedback(self):
        from research.epistemic_inquiry_policies import AdaptiveSearchPolicy
        policy = AdaptiveSearchPolicy(seed=4, exploration=F(1))
        episode = policy.run(InquiryEpisode(Task("A", (1, 1), "temporary")))
        self.assertEqual(policy.temporary["A"], 1)
        self.assertEqual(policy.exhausted["A"], 0)
        self.assertEqual(policy.posterior_mean("A"), F(2, 3))
        self.assertEqual(policy.probe_probability("A"), F(1))
        probe_event = next(event for event in episode.log if event["action"] == "PROBE(route)")
        self.assertEqual(probe_event["propensity"], F(1))
        self.assertTrue(episode.verified)


class PolicyEvaluationTests(unittest.TestCase):
    def test_same_batch_costs_and_overlap_flags(self):
        from research.epistemic_inquiry_evaluation import evaluate_policy
        from research.epistemic_inquiry_task_generator import TaskLaw, sample_tasks
        tasks = sample_tasks(
            7, 12, TaskLaw(p_stratum_a=1, p_temporary_a=1, p_temporary_b=0)
        )
        direct = evaluate_policy("direct", tasks)
        calibrated = evaluate_policy("calibrated", tasks)
        adaptive = evaluate_policy("adaptive", tasks, seed=5, exploration=F(1))
        self.assertEqual(direct["mean_cost"], F(12, 5))
        self.assertFalse(direct["identified_on_observed_strata"])
        self.assertEqual(calibrated["mean_cost"], F(21, 10))
        self.assertEqual(calibrated["ht_route_prevalence_estimate"], F(1))
        self.assertTrue(calibrated["identified_on_observed_strata"])
        self.assertEqual(adaptive["ht_route_prevalence_estimate"], F(1))
        self.assertTrue(adaptive["identified_on_observed_strata"])


    def test_target_weights_expose_policy_ranking_reversal(self):
        from research.epistemic_inquiry_evaluation import evaluate_policy
        from research.epistemic_inquiry_benchmark import Task
        tasks = (
            [Task("A", (0, 0), "temporary") for _ in range(10)]
            + [Task("B", (1, 1), "exhausted") for _ in range(10)]
        )
        equal_weights = {"A": F(1, 2), "B": F(1, 2)}
        all_a_weights = {"A": F(1), "B": F(0)}
        direct_equal = evaluate_policy("direct", tasks, target_stratum_weights=equal_weights)
        probe_equal = evaluate_policy("calibrated", tasks, target_stratum_weights=equal_weights)
        direct_a = evaluate_policy("direct", tasks, target_stratum_weights=all_a_weights)
        probe_a = evaluate_policy("calibrated", tasks, target_stratum_weights=all_a_weights)
        self.assertEqual(direct_equal["target_weighted_mean_cost"], F(12, 5))
        self.assertEqual(probe_equal["target_weighted_mean_cost"], F(49, 20))
        self.assertGreater(probe_equal["target_weighted_mean_cost"], direct_equal["target_weighted_mean_cost"])
        self.assertEqual(probe_a["target_weighted_mean_cost"], F(21, 10))
        self.assertLess(probe_a["target_weighted_mean_cost"], direct_a["target_weighted_mean_cost"])
        self.assertEqual(probe_equal["target_weighted_cost_ci"], (F(49, 20), F(49, 20)))
        self.assertEqual(probe_equal["target_weighted_route_prevalence"], F(1, 2))
        self.assertEqual(probe_equal["target_weighted_route_prevalence_ci"], (F(1, 2), F(1, 2)))
        self.assertFalse(direct_equal["target_policy_value_identified"])
        self.assertTrue(probe_equal["target_policy_value_identified"])


class CensoringChannelTests(unittest.TestCase):
    def test_censored_query_is_not_a_negative_fact(self):
        episode = InquiryEpisode(Task("A", (0, 1), "temporary"))
        outcome = episode.query_with_observation(
            0, observed=False, observation_probability=F(1, 2), propensity=F(1, 2)
        )
        self.assertEqual(outcome[0], "CENSORED")
        self.assertNotIn(0, episode.facts)
        self.assertEqual(episode.log[-1]["observation_probability"], F(1, 2))
        self.assertEqual(len(episode.generate_hypotheses()), 4)

    def test_observed_query_enters_fact_store(self):
        episode = InquiryEpisode(Task("B", (1, 0), "exhausted"))
        outcome = episode.query_with_observation(
            0, observed=True, observation_probability=F(1, 2)
        )
        self.assertEqual(outcome[0], "SUCCESS")
        self.assertEqual(episode.facts[0], 1)
        self.assertIn(0, episode.provenance)


if __name__ == "__main__":
    unittest.main()
