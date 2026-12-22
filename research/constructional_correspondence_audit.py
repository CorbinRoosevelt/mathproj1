"""Adversarial audit and small-scale generation for finite cyclic correspondences.

This module does not score mathematical interestingness as a single number.
It exposes structural facts that prevent a bare homomorphism certificate from
being mistaken for a strong or surprising correspondence.
"""
from dataclasses import dataclass
from math import gcd

from research.constructional_correspondence import (
    check_homomorphism, cyclic_group, enumerate_homomorphisms,
)


@dataclass(frozen=True)
class CorrespondenceAudit:
    source_order: int
    target_order: int
    image_size: int
    is_injective: bool
    is_surjective: bool
    is_bijective: bool
    is_constant: bool
    target_is_singleton: bool
    preserves_operations: bool
    checked_equations: int
    warning_labels: tuple[str, ...]


def audit_cyclic_map(source_order: int, target_order: int, mapping: dict[str, str]):
    source, target = cyclic_group(source_order), cyclic_group(target_order)
    certificate = check_homomorphism(source, target, mapping)
    image_size = len(set(mapping.values()))
    injective = image_size == source_order
    surjective = image_size == target_order
    constant = image_size == 1
    warnings = []
    if target_order == 1:
        warnings.append("singleton-target: every source element has the same image")
    if constant:
        warnings.append("constant-map: no distinctions between source elements survive")
    if not injective:
        warnings.append("non-injective: distinct source elements are identified")
    if not surjective:
        warnings.append("non-surjective: some target elements are not reached")
    return CorrespondenceAudit(
        source_order, target_order, image_size, injective, surjective,
        injective and surjective, constant, target_order == 1,
        certificate.preserved, certificate.checked_equations, tuple(warnings),
    )


def enumerate_cyclic_correspondences(max_order: int = 8):
    """Generate every homomorphism C_m -> C_n for 1 <= m,n <= max_order.

    Returns deterministic records. The gcd identity is an independent exact
    count oracle for this family, not a measure of discovery quality.
    """
    if max_order < 1:
        raise ValueError("max_order must be positive")
    records = []
    for m in range(1, max_order + 1):
        for n in range(1, max_order + 1):
            maps = enumerate_homomorphisms(cyclic_group(m), cyclic_group(n))
            expected = gcd(m, n)
            if len(maps) != expected:
                raise AssertionError(
                    f"count mismatch for C_{m}->C_{n}: {len(maps)} != {expected}"
                )
            for certificate in maps:
                mapping = dict(certificate.mapping)
                audit = audit_cyclic_map(m, n, mapping)
                records.append((m, n, mapping, audit))
    return tuple(records)


def summarize_cyclic_search(max_order: int = 8):
    records = enumerate_cyclic_correspondences(max_order)
    return {
        "max_order": max_order,
        "candidate_maps_verified": len(records),
        "preserving_maps": sum(r[3].preserves_operations for r in records),
        "constant_maps": sum(r[3].is_constant for r in records),
        "bijective_maps": sum(r[3].is_bijective for r in records),
        "singleton_target_maps": sum(r[3].target_is_singleton for r in records),
        "counts_by_pair": {
            f"C_{m}->C_{n}": sum(1 for r in records if r[0] == m and r[1] == n)
            for m in range(1, max_order + 1)
            for n in range(1, max_order + 1)
        },
    }
