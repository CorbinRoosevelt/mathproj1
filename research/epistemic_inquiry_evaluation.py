"""Same-batch policy evaluation with target weighting and sequential bootstrap."""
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


def _percentile_interval(values, alpha=F(1, 20)):
    if not values:
        return None
    ordered = sorted(values)
    lo = int((alpha / 2) * (len(ordered) - 1))
    hi = int((1 - alpha / 2) * (len(ordered) - 1))
    return ordered[lo], ordered[hi]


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


def _sequential_bootstrap(name, tasks, seed, exploration, weights, reps):
    """Stratified task bootstrap that re-runs the policy for every resampled sequence.

    Re-running matters for adaptive policies: resampling already-realized costs
    would ignore the fact that earlier tasks update the method used on later tasks.
    """
    by_stratum = {
        x: [task for task in tasks if task.stratum == x]
        for x in ("A", "B")
    }
    if reps <= 0:
        raise ValueError("bootstrap_reps must be positive")
    rng = Random(seed)
    samples = {
        "mean_cost": [],
        "target_cost": [],
        "target_route": [],
        "stratum_cost": {"A": [], "B": []},
    }

    for rep in range(reps):
        resampled = []
        for stratum, subset in by_stratum.items():
            if subset:
                resampled.extend(subset[rng.randrange(len(subset))] for _ in subset)
        rng.shuffle(resampled)

        policy = _policy_instance(name, seed=seed + rep + 1, exploration=exploration)
        costs = []
        costs_by_stratum = defaultdict(list)
        ht_by_stratum = defaultdict(list)
        min_propensity = {"A": F(1), "B": F(1)}
        for task in resampled:
            episode, p_probe = _run_one(policy, task)
            costs.append(episode.cost)
            costs_by_stratum[task.stratum].append(episode.cost)
            first_action = episode.log[0]["action"]
            probed = first_action == "PROBE(route)"
            contribution = (
                F(task.route_type == "temporary") / p_probe
                if probed and p_probe > 0 else F(0)
            )
            ht_by_stratum[task.stratum].append(contribution)
            min_propensity[task.stratum] = min(min_propensity[task.stratum], p_probe)

        if not costs:
            continue
        samples["mean_cost"].append(sum(costs, F(0)) / len(costs))
        for stratum, values in costs_by_stratum.items():
            samples["stratum_cost"][stratum].append(
                sum(values, F(0)) / len(values)
            )

        if weights is not None:
            target_strata = [x for x in ("A", "B") if weights[x] > 0]
            if all(costs_by_stratum.get(x) for x in target_strata):
                samples["target_cost"].append(sum(
                    (weights[x] * sum(costs_by_stratum[x], F(0)) / len(costs_by_stratum[x])
                     for x in target_strata),
                    F(0),
                ))
            if all(
                ht_by_stratum.get(x) and min_propensity[x] > 0
                for x in target_strata
            ):
                samples["target_route"].append(sum(
                    (weights[x] * sum(ht_by_stratum[x], F(0)) / len(ht_by_stratum[x])
                     for x in target_strata),
                    F(0),
                ))

    return {
        "mean_cost_ci": _percentile_interval(samples["mean_cost"]),
        "target_cost_ci": _percentile_interval(samples["target_cost"]),
        "target_route_ci": _percentile_interval(samples["target_route"]),
        "stratum_cost_ci": {
            x: _percentile_interval(samples["stratum_cost"][x])
            for x in ("A", "B") if samples["stratum_cost"][x]
        },
        "bootstrap_reps": reps,
        "bootstrap_method": "stratified task resampling with full policy re-execution",
    }


def evaluate_policy(
    name, tasks, seed=0, exploration=F(1, 10),
    target_stratum_weights=None, bootstrap_reps=500,
):
    """Evaluate one policy on a fixed batch; adaptive state persists across tasks."""
    if bootstrap_reps <= 0:
        raise ValueError("bootstrap_reps must be positive")
    weights = _validate_weights(target_stratum_weights)
    tasks = list(tasks)
    policy = _policy_instance(name, seed=seed, exploration=exploration)
    records = []
    for task in tasks:
        episode, p_probe = _run_one(policy, task)
        first_action = episode.log[0]["action"]
        records.append({
            "stratum": task.stratum,
            "route_type": task.route_type,
            "cost": episode.cost,
            "verified": bool(episode.verified),
            "p_probe": p_probe,
            "probed": first_action == "PROBE(route)",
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

    per_stratum = {}
    ht_by_stratum = {}
    for stratum in ("A", "B"):
        subset = [r for r in records if r["stratum"] == stratum]
        if not subset:
            continue
        stratum_probes = [r for r in subset if r["probed"]]
        min_propensity = min(r["p_probe"] for r in subset)
        costs = [r["cost"] for r in subset]
        ht_values = [
            F(r["route_type"] == "temporary") / r["p_probe"]
            if r["probed"] and r["p_probe"] > 0 else F(0)
            for r in subset
        ]
        ht_by_stratum[stratum] = ht_values
        per_stratum[stratum] = {
            "n": len(subset),
            "mean_cost": sum(costs, F(0)) / len(subset),
            "accuracy": F(sum(int(r["verified"]) for r in subset), len(subset)),
            "probe_rate": F(len(stratum_probes), len(subset)),
            "min_logged_probe_propensity": min_propensity,
            "overlap": min_propensity > 0,
            "ht_route_prevalence_estimate": (
                sum(ht_values, F(0)) / len(ht_values) if min_propensity > 0 else None
            ),
        }

    identified = bool(per_stratum) and all(v["overlap"] for v in per_stratum.values())
    ht_estimate = (
        sum((F(r["route_type"] == "temporary") / r["p_probe"]
             if r["probed"] and r["p_probe"] > 0 else F(0)
             for r in records), F(0)) / total_n
        if identified else None
    )

    target_cost = target_route = None
    target_identified = None
    if weights is not None:
        covered = all(
            weight == 0 or stratum in per_stratum
            for stratum, weight in weights.items()
        )
        if covered:
            target_cost = sum(
                (weights[x] * per_stratum[x]["mean_cost"] for x in ("A", "B") if weights[x] > 0),
                F(0),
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
        else:
            target_identified = False

    bootstrap = _sequential_bootstrap(
        name, tasks, seed + 100, exploration, weights, bootstrap_reps
    )
    return {
        "policy": name,
        "n": total_n,
        "mean_cost": total_cost / total_n,
        "mean_cost_ci": bootstrap["mean_cost_ci"],
        "accuracy": F(correct, total_n),
        "probe_rate": F(len(probe_records), total_n),
        "selected_route_prevalence": selected_prevalence,
        "ht_route_prevalence_estimate": ht_estimate,
        "identified_on_observed_strata": identified,
        "identification_scope": "represented strata only; population extrapolation requires target weights and coverage",
        "strata_covered": tuple(per_stratum),
        "per_stratum": per_stratum,
        "per_stratum_cost_ci": bootstrap["stratum_cost_ci"],
        "target_stratum_weights": weights,
        "target_weighted_mean_cost": target_cost,
        "target_weighted_cost_ci": bootstrap["target_cost_ci"],
        "target_weighted_route_prevalence": target_route,
        "target_weighted_route_prevalence_ci": bootstrap["target_route_ci"],
        "target_policy_value_identified": target_identified,
        "bootstrap_reps": bootstrap["bootstrap_reps"],
        "bootstrap_method": bootstrap["bootstrap_method"],
        "records": records,
    }


def compare_policies(
    seed=0, count=100, law=TaskLaw(), adaptive_seed=1,
    target_stratum_weights=None, bootstrap_reps=500,
):
    tasks = sample_tasks(seed, count, law)
    return {
        name: evaluate_policy(
            name, tasks, seed=adaptive_seed,
            target_stratum_weights=target_stratum_weights,
            bootstrap_reps=bootstrap_reps,
        )
        for name in ("direct", "calibrated", "adaptive")
    }
