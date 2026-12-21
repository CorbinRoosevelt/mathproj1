"""Same-batch policy evaluation with per-stratum and propensity-aware summaries."""
from collections import defaultdict
from fractions import Fraction as F
from random import Random

from research.epistemic_inquiry_benchmark import InquiryEpisode
from research.epistemic_inquiry_policies import (
    AdaptiveSearchPolicy,
    CalibratedProbePolicy,
    DirectSearchPolicy,
)
from research.epistemic_inquiry_task_generator import TaskLaw, sample_tasks


def _policy_instance(name, seed=0, exploration=F(1, 10)):
    if name == "direct":
        return DirectSearchPolicy()
    if name == "calibrated":
        return CalibratedProbePolicy()
    if name == "adaptive":
        return AdaptiveSearchPolicy(seed=seed, exploration=exploration)
    raise ValueError("unknown policy")


def _run_one(policy, task):
    episode = InquiryEpisode(task)
    policy.run(episode)
    first = episode.log[0]
    if first["action"] == "PROBE(route)":
        p_probe = first["propensity"]
    elif first["action"] == "QUERY(0)":
        p_probe = 1 - first["propensity"]
    else:
        raise RuntimeError("policy log does not expose initial inquiry choice")
    return episode, p_probe


def _bootstrap_interval(values, seed, reps=500, alpha=F(1, 20)):
    """Percentile bootstrap interval for a mean; returns exact sampled endpoints."""
    if not values:
        return None
    if reps <= 0 or not 0 < alpha < 1:
        raise ValueError("reps must be positive and alpha in (0,1)")
    rng = Random(seed)
    n = len(values)
    samples = sorted(
        sum((values[rng.randrange(n)] for _ in range(n)), F(0)) / n
        for _ in range(reps)
    )
    lo = int((alpha / 2) * (reps - 1))
    hi = int((1 - alpha / 2) * (reps - 1))
    return samples[lo], samples[hi]


def _stratified_bootstrap(values_by_stratum, weights, seed, reps=500):
    if any(not values_by_stratum.get(x) for x, w in weights.items() if w > 0):
        return None
    rng = Random(seed)
    samples = []
    for _ in range(reps):
        estimate = F(0)
        for stratum, weight in weights.items():
            if weight == 0:
                continue
            values = values_by_stratum[stratum]
            n = len(values)
            mean = sum((values[rng.randrange(n)] for _ in range(n)), F(0)) / n
            estimate += weight * mean
        samples.append(estimate)
    samples.sort()
    lo = int(F(1, 40) * (reps - 1))
    hi = int(F(39, 40) * (reps - 1))
    return samples[lo], samples[hi]


def _validate_weights(weights):
    if weights is None:
        return None
    converted = {key: F(value) for key, value in weights.items()}
    if any(key not in ("A", "B") for key in converted):
        raise ValueError("target weights may only name strata A and B")
    if any(value < 0 for value in converted.values()):
        raise ValueError("target weights must be nonnegative")
    if sum(converted.values(), F(0)) != 1:
        raise ValueError("target stratum weights must sum to one")
    return {x: converted.get(x, F(0)) for x in ("A", "B")}


def evaluate_policy(
    name, tasks, seed=0, exploration=F(1, 10),
    target_stratum_weights=None, bootstrap_reps=500,
):
    """Evaluate one policy on a fixed batch; adaptive state persists across tasks."""
    if bootstrap_reps <= 0:
        raise ValueError("bootstrap_reps must be positive")
    weights = _validate_weights(target_stratum_weights)
    policy = _policy_instance(name, seed=seed, exploration=exploration)
    records = []
    for task in tasks:
        episode, p_probe = _run_one(policy, task)
        records.append({
            "stratum": task.stratum,
            "route_type": task.route_type,
            "cost": episode.cost,
            "verified": bool(episode.verified),
            "p_probe": p_probe,
            "probed": p_probe > 0 and episode.log[0]["action"] == "PROBE(route)",
            "audit": episode.audit(),
        })

    if not records:
        return {
            "policy": name,
            "n": 0,
            "identified_on_observed_strata": False,
            "ht_route_prevalence_estimate": None,
            "target_weighted_mean_cost": None,
            "target_weighted_cost_ci": None,
            "reason": "empty task batch",
        }

    total_n = len(records)
    total_cost = sum((r["cost"] for r in records), F(0))
    correct = sum(int(r["verified"]) for r in records)
    probe_records = [r for r in records if r["probed"]]
    selected_temp = sum(int(r["route_type"] == "temporary") for r in probe_records)
    selected_prevalence = (
        F(selected_temp, len(probe_records)) if probe_records else None
    )

    # Horvitz-Thompson contributions under the logged query-selection design.
    ht_contributions = {
        id(r): (
            F(r["route_type"] == "temporary") / r["p_probe"]
            if r["probed"] and r["p_probe"] > 0 else F(0)
        )
        for r in records
    }
    ht_terms = [ht_contributions[id(r)] for r in records]
    raw_ht_estimate = sum(ht_terms, F(0)) / total_n

    per_stratum = {}
    costs_by_stratum = {}
    ht_by_stratum = {}
    for stratum in ("A", "B"):
        subset = [r for r in records if r["stratum"] == stratum]
        if not subset:
            continue
        stratum_probes = [r for r in subset if r["probed"]]
        min_propensity = min(r["p_probe"] for r in subset)
        costs = [r["cost"] for r in subset]
        ht_values = [ht_contributions[id(r)] for r in subset]
        costs_by_stratum[stratum] = costs
        ht_by_stratum[stratum] = ht_values
        per_stratum[stratum] = {
            "n": len(subset),
            "mean_cost": sum(costs, F(0)) / len(subset),
            "mean_cost_ci": _bootstrap_interval(costs, seed + (0 if stratum == "A" else 1), reps=bootstrap_reps),
            "accuracy": F(sum(int(r["verified"]) for r in subset), len(subset)),
            "probe_rate": F(len(stratum_probes), len(subset)),
            "min_logged_probe_propensity": min_propensity,
            "overlap": min_propensity > 0,
            "ht_route_prevalence_estimate": sum(ht_values, F(0)) / len(ht_values) if min_propensity > 0 else None,
        }

    identified = bool(per_stratum) and all(v["overlap"] for v in per_stratum.values())
    ht_estimate = raw_ht_estimate if identified else None

    target_cost = target_cost_ci = target_route = target_route_ci = None
    target_identified = None
    if weights is not None:
        covered = all(
            weight == 0 or stratum in costs_by_stratum
            for stratum, weight in weights.items()
        )
        if covered:
            target_cost = sum(
                (weights[x] * per_stratum[x]["mean_cost"] for x in ("A", "B") if weights[x] > 0),
                F(0),
            )
            target_cost_ci = _stratified_bootstrap(
                costs_by_stratum, weights, seed + 17, reps=bootstrap_reps
            )
            target_identified = all(
                weights[x] == 0 or per_stratum[x]["overlap"]
                for x in ("A", "B")
            )
            if target_identified:
                target_route = sum(
                    (weights[x] * per_stratum[x]["ht_route_prevalence_estimate"]
                     for x in ("A", "B") if weights[x] > 0),
                    F(0),
                )
                target_route_ci = _stratified_bootstrap(
                    ht_by_stratum, weights, seed + 29, reps=bootstrap_reps
                )
        else:
            target_identified = False

    return {
        "policy": name,
        "n": total_n,
        "mean_cost": total_cost / total_n,
        "mean_cost_ci": _bootstrap_interval(
            [r["cost"] for r in records], seed + 3, reps=bootstrap_reps
        ),
        "accuracy": F(correct, total_n),
        "probe_rate": F(len(probe_records), total_n),
        "selected_route_prevalence": selected_prevalence,
        "ht_route_prevalence_estimate": ht_estimate,
        "identified_on_observed_strata": identified,
        "identification_scope": "represented strata only; population extrapolation requires target weights and coverage",
        "strata_covered": tuple(per_stratum),
        "per_stratum": per_stratum,
        "target_stratum_weights": weights,
        "target_weighted_mean_cost": target_cost,
        "target_weighted_cost_ci": target_cost_ci,
        "target_weighted_route_prevalence": target_route,
        "target_weighted_route_prevalence_ci": target_route_ci,
        "target_policy_value_identified": target_identified,
        "records": records,
    }


def compare_policies(
    seed=0, count=100, law=TaskLaw(), adaptive_seed=1,
    target_stratum_weights=None,
):
    tasks = sample_tasks(seed, count, law)
    return {
        name: evaluate_policy(
            name, tasks, seed=adaptive_seed,
            target_stratum_weights=target_stratum_weights,
        )
        for name in ("direct", "calibrated", "adaptive")
    }
