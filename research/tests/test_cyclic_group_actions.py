import unittest

from research.cyclic_group_actions import (
    cyclic_action, cyclic_group_homomorphism_images,
    enumerate_equivariant_maps, count_equivariant_maps,
    compose_equivariant_map_certificates,
)


class CyclicGroupActionTests(unittest.TestCase):
    def test_same_group_different_actions_have_different_orbits(self):
        trivial = cyclic_action(2, 2, (0, 1))
        regular = cyclic_action(2, 2, (1, 0))
        self.assertEqual(trivial.orbit_partition(), (("0",), ("1",)))
        self.assertEqual(regular.orbit_partition(), (("0", "1"),))
        self.assertEqual(trivial.fixed_point_counts(), (2, 2))
        self.assertEqual(regular.fixed_point_counts(), (2, 0))

    def test_equivariant_map_counts_are_directional(self):
        trivial = cyclic_action(2, 2, (0, 1))
        regular = cyclic_action(2, 2, (1, 0))
        self.assertEqual(len(enumerate_equivariant_maps(trivial, regular)), 0)
        self.assertEqual(len(enumerate_equivariant_maps(regular, trivial)), 2)

    def test_homomorphism_mediated_equivariance(self):
        source = cyclic_action(2, 2, (1, 0))
        target = cyclic_action(4, 4, (1, 2, 3, 0))
        self.assertEqual(cyclic_group_homomorphism_images(2, 4), (0, 2))
        maps = enumerate_equivariant_maps(source, target, generator_image=2)
        self.assertEqual(len(maps), 4)
        self.assertTrue(all(len(set(dict(m.mapping).values())) == 2 for m in maps))
        trivial_image_maps = enumerate_equivariant_maps(
            source, target, generator_image=0)
        self.assertEqual(len(trivial_image_maps), 4)
        self.assertTrue(all(len(set(dict(m.mapping).values())) == 1
                            for m in trivial_image_maps))

    def test_invalid_action_and_homomorphism_are_rejected(self):
        with self.assertRaises(ValueError):
            cyclic_action(3, 2, (1, 0))
        source = cyclic_action(2, 2, (1, 0))
        target = cyclic_action(4, 4, (1, 2, 3, 0))
        with self.assertRaises(ValueError):
            enumerate_equivariant_maps(source, target, generator_image=1)


    def test_orbit_enumerator_matches_brute_force_on_small_actions(self):
        from itertools import product

        cases = [
            (cyclic_action(2, 2, (0, 1)), cyclic_action(2, 2, (1, 0))),
            (cyclic_action(2, 2, (1, 0)), cyclic_action(4, 4, (1, 2, 3, 0))),
            (cyclic_action(3, 3, (1, 2, 0)), cyclic_action(3, 3, (0, 1, 2))),
            (cyclic_action(3, 3, (0, 1, 2)), cyclic_action(3, 3, (1, 2, 0))),
        ]
        for source, target in cases:
            for image in cyclic_group_homomorphism_images(
                    source.group_order, target.group_order):
                optimized = {
                    certificate.mapping
                    for certificate in enumerate_equivariant_maps(
                        source, target, generator_image=image)
                }
                target_step = target.apply_generator_power(image)
                brute_force = set()
                for assignment in product(
                        range(len(target.carrier)), repeat=len(source.carrier)):
                    if all(
                        assignment[source.generator[i]] == target_step[assignment[i]]
                        for i in range(len(source.carrier))
                    ):
                        brute_force.add(tuple(
                            (source.carrier[i], target.carrier[assignment[i]])
                            for i in range(len(source.carrier))
                        ))
                self.assertEqual(optimized, brute_force)


    def test_count_matches_enumeration_and_scales_without_materializing(self):
        source = cyclic_action(2, 2, (1, 0))
        target = cyclic_action(4, 4, (1, 2, 3, 0))
        for image in cyclic_group_homomorphism_images(2, 4):
            self.assertEqual(
                count_equivariant_maps(source, target, image),
                len(enumerate_equivariant_maps(source, target, image)),
            )

        many_fixed = cyclic_action(1, 12, tuple(range(12)))
        ten_fixed = cyclic_action(1, 10, tuple(range(10)))
        self.assertEqual(count_equivariant_maps(many_fixed, ten_fixed, generator_image=0), 10**12)


    def test_composition_preserves_mediated_equivariance(self):
        source = cyclic_action(2, 2, (1, 0))
        middle = cyclic_action(4, 4, (1, 2, 3, 0))
        target = cyclic_action(4, 4, (1, 2, 3, 0))
        first = next(
            m for m in enumerate_equivariant_maps(source, middle, 2)
            if dict(m.mapping)["0"] == "0"
        )
        second = next(
            m for m in enumerate_equivariant_maps(middle, target, 1)
            if dict(m.mapping)["0"] == "1"
        )
        composite = compose_equivariant_map_certificates(first, second)
        self.assertEqual(composite.generator_image, 2)
        composed = dict(composite.mapping)
        target_step = target.apply_generator_power(composite.generator_image)
        for source_index, source_label in enumerate(source.carrier):
            next_index = source.generator[source_index]
            next_label = source.carrier[next_index]
            self.assertEqual(
                target_step[target.carrier.index(composed[source_label])],
                target.carrier.index(composed[next_label]),
            )

    def test_composition_rejects_incompatible_middle_group(self):
        from research.cyclic_group_actions import EquivariantMapCertificate
        first = EquivariantMapCertificate(2, 3, 0, (("x", "y"),), 1)
        second = EquivariantMapCertificate(4, 5, 0, (("y", "z"),), 1)
        with self.assertRaises(ValueError):
            compose_equivariant_map_certificates(first, second)


if __name__ == "__main__":
    unittest.main()
