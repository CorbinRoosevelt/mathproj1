"""Inquiry policies: fixed search, calibrated probing, and meta-adaptive search."""
from collections import defaultdict
from fractions import Fraction as F
from random import Random

from research.epistemic_inquiry_benchmark import InquiryEpisode


class DirectSearchPolicy:
    def run(self, episode: InquiryEpisode):
        episode.query(0)
        episode.query(1)
        episode.link_xor()
        hypotheses = episode.generate_hypotheses()
        episode.verify(hypotheses[0])
        return episode


class CalibratedProbePolicy:
    """Uses the typed route signal but assumes probing is worthwhile."""
    def run(self, episode: InquiryEpisode):
        signal = episode.probe()
        episode.query(1)
        if signal == "BLOCKED":
            episode.retry()
        else:
            episode.query(0)
        episode.link_xor()
        hypotheses = episode.generate_hypotheses()
        episode.verify(hypotheses[0])
        return episode


class AdaptiveSearchPolicy:
    """Beta-Bernoulli route-prevalence learning with randomized exploration.

    The current task's route type is hidden when the query decision is made.
    Conditional on observed stratum and past history, the epsilon exploration
    coin is independent of the current task's route type.
    """
    def __init__(self, seed=0, exploration=F(1, 10), threshold=F(4, 7)):
        self.rng = Random(seed)
        self.exploration = F(exploration)
        self.threshold = F(threshold)
        if not 0 < self.exploration <= 1:
            raise ValueError("exploration must lie in (0,1]")
        self.temporary = defaultdict(int)
        self.exhausted = defaultdict(int)

    def posterior_mean(self, stratum):
        return F(self.temporary[stratum] + 1,
                 self.temporary[stratum] + self.exhausted[stratum] + 2)

    def probe_probability(self, stratum):
        exploit = self.posterior_mean(stratum) > self.threshold
        return self.exploration + (1 - self.exploration) * F(int(exploit))

    def run(self, episode: InquiryEpisode):
        stratum = episode.task.stratum
        p_probe = self.probe_probability(stratum)
        choose_probe = self.rng.random() < float(p_probe)

        if choose_probe:
            episode.probe(p_probe)
            self.temporary[stratum] += int(episode.task.route_type == "temporary")
            self.exhausted[stratum] += int(episode.task.route_type == "exhausted")
            episode.query(1)
            if episode.task.route_type == "temporary":
                episode.retry()
            else:
                episode.query(0)
        else:
            p_direct = 1 - p_probe
            episode.query(0, p_direct)
            episode.query(1)
        episode.link_xor()
        hypotheses = episode.generate_hypotheses()
        episode.verify(hypotheses[0])
        return episode
