"""Same-batch policy evaluation with per-stratum and propensity-aware summaries."""
from collections import defaultdict
from fractions import Fraction as F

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


def evaluate_policy(name, tasks, seed=0, exploration=F(1, 10)):
    """Evaluate one policy on a fixed task batch; adaptive state persists across tasks."""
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

    # Horvitz-Thompson estimate of population route prevalence under the
    # randomized policy, using each task's logged probe propensity.
    ht_terms = []
    for r in records:
        if r["probed"] and r["p_probe"] > 0:
            ht_terms.append(
                F(r["route_type"] == "temporary") / r["p_probe"]
            )
        else:
            ht_terms.append(F(0))
    raw_ht_estimate = sum(ht_terms, F(0)) / total_n

    per_stratum = {}
    for stratum in ("A", "B"):
        subset = [r for r in records if r["stratum"] == stratum]
        if not subset:
            continue
        stratum_probes = [r for r in subset if r["probed"]]
        min_propensity = min((r["p_probe"] for r in subset), default=F(0))
        per_stratum[stratum] = {
            "n": len(subset),
            "mean_cost": sum((r["cost"] for r in subset), F(0)) / len(subset),
            "accuracy": F(sum(int(r["verified"]) for r in subset), len(subset)),
            "probe_rate": F(len(stratum_probes), len(subset)),
            "min_logged_probe_propensity": min_propensity,
            "overlap": min_propensity > 0,
        }

    identified = bool(per_stratum) and all(v["overlap"] for v in per_stratum.values())
    ht_estimate = raw_ht_estimate if identified else None

    return {
        "policy": name,
        "n": total_n,
        "mean_cost": total_cost / total_n,
        "accuracy": F(correct, total_n),
        "probe_rate": F(len(probe_records), total_n),
        "selected_route_prevalence": selected_prevalence,
        "ht_route_prevalence_estimate": ht_estimate,
        "identified_on_observed_strata": identified,
        "identification_scope": "represented strata only; population extrapolation requires target weights and coverage",
        "strata_covered": tuple(per_stratum),
        "per_stratum": per_stratum,
        "records": records,
    }


def compare_policies(seed=0, count=100, law=TaskLaw(), adaptive_seed=1):
    tasks = sample_tasks(seed, count, law)
    return {
        name: evaluate_policy(name, tasks, seed=adaptive_seed)
        for name in ("direct", "calibrated", "adaptive")
    }
