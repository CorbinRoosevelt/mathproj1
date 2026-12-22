"""Finite cyclic group actions and equivariant correspondence search.

This is a deliberately small laboratory: an action of C_m is represented by
the permutation induced by its chosen generator.  The module distinguishes an
abstract acting-group label from the actual action on a carrier, enumerates
equivariant maps, and supports homomorphism-mediated equivariance.

All results are exhaustive for the finite carriers supplied.  They are
structural certificates, not claims that a correspondence is mathematically
interesting in every external context.
"""
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class CyclicAction:
    group_order: int
    carrier: tuple[str, ...]
    generator: tuple[int, ...]

    def __post_init__(self):
        if self.group_order < 1:
            raise ValueError("group_order must be positive")
        if not self.carrier or len(set(self.carrier)) != len(self.carrier):
            raise ValueError("carrier must be nonempty with distinct labels")
        n = len(self.carrier)
        if len(self.generator) != n or set(self.generator) != set(range(n)):
            raise ValueError("generator must be a permutation of carrier indices")
        power = tuple(range(n))
        for _ in range(self.group_order):
            power = tuple(self.generator[power[i]] for i in range(n))
        if power != tuple(range(n)):
            raise ValueError("generator permutation does not define a C_m action")

    def apply_generator_power(self, exponent: int) -> tuple[int, ...]:
        """Return the permutation for the given power of the generator."""
        result = tuple(range(len(self.carrier)))
        step = self.generator
        for _ in range(exponent % self.group_order):
            result = tuple(step[result[i]] for i in range(len(result)))
        return result

    def act_index(self, exponent: int, point: int) -> int:
        return self.apply_generator_power(exponent)[point]

    def orbit_partition(self) -> tuple[tuple[str, ...], ...]:
        unseen = set(range(len(self.carrier)))
        orbits = []
        while unseen:
            start = min(unseen)
            orbit = {self.act_index(k, start) for k in range(self.group_order)}
            unseen.difference_update(orbit)
            orbits.append(tuple(self.carrier[i] for i in sorted(orbit)))
        return tuple(sorted(orbits, key=lambda orbit: (len(orbit), orbit)))

    def fixed_point_counts(self) -> tuple[int, ...]:
        return tuple(
            sum(self.act_index(k, i) == i for i in range(len(self.carrier)))
            for k in range(self.group_order)
        )


@dataclass(frozen=True)
class EquivariantMapCertificate:
    source_order: int
    target_order: int
    generator_image: int
    mapping: tuple[tuple[str, str], ...]
    checked_points: int


def cyclic_group_homomorphism_images(source_order: int, target_order: int):
    """Images of 1 in all homomorphisms C_source -> C_target."""
    if source_order < 1 or target_order < 1:
        raise ValueError("group orders must be positive")
    return tuple(
        image for image in range(target_order)
        if (source_order * image) % target_order == 0
    )


def enumerate_equivariant_maps(source: CyclicAction, target: CyclicAction,
                               generator_image: int = 1):
    """Enumerate maps f with f(gx)=phi(g)f(x), exhaustively.

    The homomorphism phi sends the source generator to the requested power
    of the target generator.  Invalid generator images are rejected.
    """
    if generator_image not in cyclic_group_homomorphism_images(
        source.group_order, target.group_order
    ):
        raise ValueError("generator_image does not define a group homomorphism")
    target_step = target.apply_generator_power(generator_image)
    found = []
    for images in product(range(len(target.carrier)), repeat=len(source.carrier)):
        if all(images[source.generator[i]] == target_step[images[i]]
               for i in range(len(source.carrier))):
            mapping = tuple(
                (source.carrier[i], target.carrier[images[i]])
                for i in range(len(source.carrier))
            )
            found.append(EquivariantMapCertificate(
                source.group_order, target.group_order, generator_image,
                mapping, len(source.carrier)
            ))
    return tuple(found)


def cyclic_action(group_order: int, carrier_size: int,
                  generator: tuple[int, ...]) -> CyclicAction:
    """Convenience constructor with stable integer-string carrier labels."""
    if carrier_size < 1:
        raise ValueError("carrier_size must be positive")
    return CyclicAction(group_order, tuple(str(i) for i in range(carrier_size)),
                        tuple(generator))
