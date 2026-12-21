"""Seeded finite task generator for the epistemic inquiry benchmark."""
from dataclasses import dataclass
from random import Random

from research.epistemic_inquiry_benchmark import Task


@dataclass(frozen=True)
class TaskLaw:
    p_stratum_a: float = 0.5
    p_temporary_a: float = 0.9
    p_temporary_b: float = 0.1

    def __post_init__(self):
        for value in (self.p_stratum_a, self.p_temporary_a, self.p_temporary_b):
            if not 0.0 <= value <= 1.0:
                raise ValueError("task probabilities must lie in [0,1]")


def sample_task(rng: Random, law: TaskLaw = TaskLaw()) -> Task:
    """Sample one task; route prevalence may differ by observed stratum."""
    stratum = "A" if rng.random() < law.p_stratum_a else "B"
    facts = (rng.randrange(2), rng.randrange(2))
    p_temporary = (
        law.p_temporary_a if stratum == "A" else law.p_temporary_b
    )
    route_type = "temporary" if rng.random() < p_temporary else "exhausted"
    return Task(stratum, facts, route_type)


def sample_tasks(seed: int, count: int, law: TaskLaw = TaskLaw()):
    if count < 0:
        raise ValueError("count must be nonnegative")
    rng = Random(seed)
    return [sample_task(rng, law) for _ in range(count)]
