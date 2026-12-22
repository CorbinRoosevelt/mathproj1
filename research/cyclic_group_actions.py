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
    """Enumerate maps f with f(gx)=phi(g)f(x), using source orbits.

    The homomorphism phi sends the source generator to the requested power
    of the target generator. On a source orbit of length d, the image of one
    representative must be fixed by the d-th power of the target step.
    Choosing such an image determines the whole orbit map. This avoids
    enumerating all |Y|^|X| functions when the action constraints are strong.
    """
    if generator_image not in cyclic_group_homomorphism_images(
        source.group_order, target.group_order
    ):
        raise ValueError("generator_image does not define a group homomorphism")
    target_step = target.apply_generator_power(generator_image)

    # Store each source orbit as (representative index, ordered orbit indices).
    unseen = set(range(len(source.carrier)))
    orbit_data = []
    while unseen:
        representative = min(unseen)
        orbit = []
        current = representative
        while current not in orbit:
            orbit.append(current)
            unseen.discard(current)
            current = source.generator[current]
        if current != representative:
            raise ValueError("source permutation produced an invalid orbit")
        orbit_data.append((representative, tuple(orbit)))

    choices_by_orbit = []
    for _, orbit in orbit_data:
        orbit_length = len(orbit)
        allowed = tuple(
            y for y in range(len(target.carrier))
            if target.apply_generator_power(generator_image * orbit_length)[y] == y
        )
        choices_by_orbit.append(allowed)

    if any(not choices for choices in choices_by_orbit):
        return ()

    found = []
    for representatives in product(*choices_by_orbit):
        images = [None] * len(source.carrier)
        for (_, orbit), initial_image in zip(orbit_data, representatives):
            current_image = initial_image
            for source_index in orbit:
                images[source_index] = current_image
                current_image = target_step[current_image]
        mapping = tuple(
            (source.carrier[i], target.carrier[images[i]])
            for i in range(len(source.carrier))
        )
        found.append(EquivariantMapCertificate(
            source.group_order, target.group_order, generator_image,
            mapping, len(source.carrier)
        ))
    return tuple(found)

def compose_equivariant_map_certificates(
    first: EquivariantMapCertificate,
    second: EquivariantMapCertificate,
) -> EquivariantMapCertificate:
    """Compose certified equivariant maps through a shared middle action.

    If the first generator map is exponent h and the second is exponent k,
    the composite group homomorphism sends the original generator to
    exponent h*k modulo the final cyclic group order.
    """
    if first.target_order != second.source_order:
        raise ValueError("certificates do not share a middle acting group")
    if (first.source_order * first.generator_image) % first.target_order:
        raise ValueError("first certificate has an invalid group homomorphism")
    if (second.source_order * second.generator_image) % second.target_order:
        raise ValueError("second certificate has an invalid group homomorphism")
    first_map = dict(first.mapping)
    second_map = dict(second.mapping)
    if len(first_map) != len(first.mapping) or len(second_map) != len(second.mapping):
        raise ValueError("certificate mappings must have unique source labels")
    if (len(first.mapping) != first.checked_points
            or len(second.mapping) != second.checked_points):
        raise ValueError("certificate point counts do not match their mappings")
    if any(value not in second_map for value in first_map.values()):
        raise ValueError("first map image is not contained in second map domain")
    composite = tuple(
        (source, second_map[middle])
        for source, middle in first.mapping
    )
    return EquivariantMapCertificate(
        first.source_order,
        second.target_order,
        (first.generator_image * second.generator_image) % second.target_order,
        composite,
        len(composite),
    )


def count_equivariant_maps(source: CyclicAction, target: CyclicAction,
                           generator_image: int = 1) -> int:
    """Count equivariant maps without materializing them.

    For each source orbit of length d, count target points fixed by the
    corresponding target-step power. Independent orbit choices multiply.
    """
    if generator_image not in cyclic_group_homomorphism_images(
        source.group_order, target.group_order
    ):
        raise ValueError("generator_image does not define a group homomorphism")
    unseen = set(range(len(source.carrier)))
    count = 1
    while unseen:
        representative = min(unseen)
        orbit = []
        current = representative
        while current not in orbit:
            orbit.append(current)
            unseen.discard(current)
            current = source.generator[current]
        if current != representative:
            raise ValueError("source permutation produced an invalid orbit")
        target_power = target.apply_generator_power(
            generator_image * len(orbit)
        )
        admissible = sum(
            target_power[y] == y for y in range(len(target.carrier))
        )
        count *= admissible
        if count == 0:
            return 0
    return count


def cyclic_action(group_order: int, carrier_size: int,
                  generator: tuple[int, ...]) -> CyclicAction:
    """Convenience constructor with stable integer-string carrier labels."""
    if carrier_size < 1:
        raise ValueError("carrier_size must be positive")
    return CyclicAction(group_order, tuple(str(i) for i in range(carrier_size)),
                        tuple(generator))
