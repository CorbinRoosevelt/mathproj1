"""Minimal auditable finite inquiry environment for epistemic-method learning.

This is the first executable benchmark slice. It intentionally keeps the
base environment deterministic; noise, censoring, and adaptive task sampling
remain separate extensions so regression tests can pin down semantics.
"""
from dataclasses import dataclass, field
from fractions import Fraction
from itertools import product


PROBE_COST = Fraction(2, 5)
QUERY_COST = Fraction(1)
RETRY_COST = Fraction(3, 10)
LINK_COST = Fraction(1, 10)
GENERATE_COST = Fraction(1, 10)
VERIFY_COST = Fraction(1, 5)
TARGETS = tuple(product((0, 1), repeat=2))


@dataclass(frozen=True)
class Task:
    stratum: str
    facts: tuple[int, int]
    route_type: str  # "temporary" or "exhausted"

    def __post_init__(self):
        if self.stratum not in ("A", "B"):
            raise ValueError("stratum must be A or B")
        if len(self.facts) != 2 or any(x not in (0, 1) for x in self.facts):
            raise ValueError("facts must be a pair of bits")
        if self.route_type not in ("temporary", "exhausted"):
            raise ValueError("invalid route type")


@dataclass
class InquiryEpisode:
    task: Task
    facts: dict = field(default_factory=dict)
    provenance: dict = field(default_factory=dict)
    log: list = field(default_factory=list)
    cost: Fraction = Fraction(0)
    linked_xor: int | None = None
    hypotheses: tuple | None = None
    verified: bool | None = None
    stopped: bool = False

    def _record(self, action, propensity, outcome, cost, observation_probability=None):
        propensity = Fraction(propensity)
        if not 0 < propensity <= 1:
            raise ValueError("logged action propensity must be in (0,1]")
        event = {
            "step": len(self.log),
            "stratum": self.task.stratum,
            "action": action,
            "propensity": propensity,
            "outcome": outcome,
            "cost": cost,
        }
        if observation_probability is not None:
            observation_probability = Fraction(observation_probability)
            if not 0 < observation_probability <= 1:
                raise ValueError("observation probability must be in (0,1]")
            event["observation_probability"] = observation_probability
        self.cost += cost
        self.log.append(event)

    def _ensure_active(self):
        if self.stopped:
            raise RuntimeError("episode already stopped")

    def query(self, index, propensity=1):
        self._ensure_active()
        if index not in (0, 1) or index in self.facts:
            raise ValueError("query index must be an unobserved bit index")
        value = self.task.facts[index]
        source = f"direct-query-{index}"
        self.facts[index] = value
        self.provenance[index] = (source,)
        self._record(f"QUERY({index})", propensity, ("SUCCESS", value, source), QUERY_COST)
        return value


    def query_with_observation(self, index, observed, observation_probability, propensity=1):
        """Attempt a query with an explicit censoring indicator and logged g.

        A censored result pays the query cost but does not enter the fact store.
        It is not encoded as a zero/negative answer.
        """
        self._ensure_active()
        if index not in (0, 1) or index in self.facts:
            raise ValueError("query index must be an unobserved bit index")
        source = f"query-{index}-with-observation-process"
        if observed:
            value = self.task.facts[index]
            self.facts[index] = value
            self.provenance[index] = (source,)
            outcome = ("SUCCESS", value, source)
        else:
            outcome = ("CENSORED", None, source)
        self._record(
            f"QUERY({index})", propensity, outcome, QUERY_COST,
            observation_probability=observation_probability,
        )
        return outcome

    def probe(self, propensity=1):
        self._ensure_active()
        outcome = "BLOCKED" if self.task.route_type == "temporary" else "EXHAUSTED"
        self._record("PROBE(route)", propensity, outcome, PROBE_COST)
        return outcome

    def retry(self, propensity=1):
        self._ensure_active()
        if 1 not in self.facts:
            raise RuntimeError("route retry requires prerequisite fact 1")
        if 0 in self.facts:
            raise RuntimeError("fact 0 already acquired")
        if self.task.route_type == "temporary":
            value = self.task.facts[0]
            source = "retry-route-after-prerequisite"
            self.facts[0] = value
            self.provenance[0] = (source, "prerequisite:fact-1")
            outcome = ("SUCCESS", value, source)
        else:
            outcome = "EXHAUSTED"
        self._record("RETRY(route)", propensity, outcome, RETRY_COST)
        return outcome

    def link_xor(self, propensity=1):
        self._ensure_active()
        if set(self.facts) != {0, 1}:
            raise RuntimeError("both primitive facts are required before linking")
        self.linked_xor = self.facts[0] ^ self.facts[1]
        self._record(
            "LINK(XOR)", propensity,
            ("DERIVED", self.linked_xor, self.provenance[0] + self.provenance[1]),
            LINK_COST,
        )
        return self.linked_xor

    def generate_hypotheses(self, propensity=1):
        self._ensure_active()
        self.hypotheses = tuple(
            candidate for candidate in TARGETS
            if all(candidate[i] == value for i, value in self.facts.items())
        )
        self._record("GENERATE", propensity, self.hypotheses, GENERATE_COST)
        return self.hypotheses

    def verify(self, candidate, propensity=1):
        self._ensure_active()
        if self.hypotheses is None or candidate not in self.hypotheses:
            raise RuntimeError("candidate must come from current hypothesis set")
        self.verified = candidate == self.task.facts
        self._record("VERIFY", propensity, ("VERIFIED" if self.verified else "REFUTED", candidate), VERIFY_COST)
        return self.verified

    def stop(self, reason, propensity=1):
        self._ensure_active()
        if not reason:
            raise ValueError("stopping reason must be explicit")
        self.stopped = True
        self._record("STOP", propensity, reason, Fraction(0))

    def audit(self):
        """Return checks on provenance, propensity logging, and terminal status."""
        propensities_valid = all(
            isinstance(event["propensity"], Fraction)
            and 0 < event["propensity"] <= 1
            for event in self.log
        )
        provenance_complete = all(
            index in self.provenance for index in self.facts
        )
        return {
            "propensities_valid": propensities_valid,
            "provenance_complete": provenance_complete,
            "all_actions_logged": all(
                event.get("step") == i and "action" in event and "outcome" in event
                for i, event in enumerate(self.log)
            ),
            "stopped": self.stopped,
            "verified": self.verified,
            "cost": self.cost,
        }
