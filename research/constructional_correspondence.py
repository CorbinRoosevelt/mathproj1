"""Finite, executable tests of constructional correspondence.

A small laboratory separating well-typed evaluation, operation preservation,
context-output agreement, and exhaustive search over candidate maps. All
certificates are exhaustive for the finite structures supplied.
"""
from dataclasses import dataclass
from itertools import product
from typing import Mapping


@dataclass(frozen=True)
class FiniteAlgebra:
    carrier: tuple[str, ...]
    operations: Mapping[str, tuple[int, ...]]
    arities: Mapping[str, int]

    def __post_init__(self):
        if not self.carrier or len(set(self.carrier)) != len(self.carrier):
            raise ValueError("carrier must contain distinct elements")
        n = len(self.carrier)
        if set(self.operations) != set(self.arities):
            raise ValueError("operation tables and arities must have identical names")
        for name, arity in self.arities.items():
            if arity not in (0, 1, 2):
                raise ValueError("only nullary, unary, and binary operations supported")
            table = self.operations[name]
            if len(table) != n ** arity or any(
                not isinstance(i, int) or i < 0 or i >= n for i in table
            ):
                raise ValueError(f"invalid table for operation {name!r}")

    def apply(self, operation: str, arguments: tuple[str, ...]) -> str:
        arity = self.arities[operation]
        if len(arguments) != arity:
            raise ValueError(f"{operation} expects {arity} arguments")
        indices = tuple(self.carrier.index(x) for x in arguments)
        flat = 0
        for index in indices:
            flat = flat * len(self.carrier) + index
        return self.carrier[self.operations[operation][flat]]


@dataclass(frozen=True)
class Term:
    variable: str | None = None
    operation: str | None = None
    arguments: tuple["Term", ...] = ()

    def __post_init__(self):
        if (self.variable is None) == (self.operation is None):
            raise ValueError("term must be exactly one of variable or operation")
        if self.variable is not None and (not self.variable or self.arguments):
            raise ValueError("malformed variable")
        if self.operation is not None and not self.operation:
            raise ValueError("operation name must be nonempty")


def Var(name: str) -> Term:
    return Term(variable=name)


def App(name: str, *arguments: Term) -> Term:
    return Term(operation=name, arguments=tuple(arguments))


def evaluate(term: Term, algebra: FiniteAlgebra, environment: Mapping[str, str]) -> str:
    if term.variable is not None:
        value = environment[term.variable]
        if value not in algebra.carrier:
            raise ValueError(f"variable {term.variable!r} outside carrier")
        return value
    values = tuple(evaluate(arg, algebra, environment) for arg in term.arguments)
    return algebra.apply(term.operation, values)


@dataclass(frozen=True)
class HomomorphismCertificate:
    mapping: tuple[tuple[str, str], ...]
    checked_equations: int
    preserved: bool
    failures: tuple[tuple[str, tuple[str, ...], str, str], ...]


def check_homomorphism(source: FiniteAlgebra, target: FiniteAlgebra,
                       mapping: Mapping[str, str]) -> HomomorphismCertificate:
    if set(mapping) != set(source.carrier):
        raise ValueError("mapping domain must equal source carrier")
    if any(value not in target.carrier for value in mapping.values()):
        raise ValueError("mapping values must lie in target carrier")
    if source.arities != target.arities:
        raise ValueError("algebraic signatures differ")
    failures = []
    checked = 0
    for name, arity in source.arities.items():
        for args in product(source.carrier, repeat=arity):
            checked += 1
            lhs = mapping[source.apply(name, args)]
            rhs = target.apply(name, tuple(mapping[x] for x in args))
            if lhs != rhs:
                failures.append((name, args, lhs, rhs))
    return HomomorphismCertificate(tuple(sorted(mapping.items())), checked,
                                   not failures, tuple(failures))


def check_context_transfer(term: Term, source: FiniteAlgebra,
                           target: FiniteAlgebra, mapping: Mapping[str, str],
                           variables: tuple[str, ...]) -> tuple[bool, tuple]:
    if set(mapping) != set(source.carrier):
        raise ValueError("mapping domain must equal source carrier")
    rows = []
    for values in product(source.carrier, repeat=len(variables)):
        env = dict(zip(variables, values))
        left = mapping[evaluate(term, source, env)]
        right_env = {name: mapping[value] for name, value in env.items()}
        right = evaluate(term, target, right_env)
        rows.append((values, left, right))
    return all(left == right for _, left, right in rows), tuple(rows)


def enumerate_homomorphisms(source: FiniteAlgebra, target: FiniteAlgebra):
    if source.arities != target.arities:
        return ()
    found = []
    for images in product(target.carrier, repeat=len(source.carrier)):
        mapping = dict(zip(source.carrier, images))
        certificate = check_homomorphism(source, target, mapping)
        if certificate.preserved:
            found.append(certificate)
    return tuple(found)


def cyclic_group(order: int) -> FiniteAlgebra:
    if order < 1:
        raise ValueError("order must be positive")
    carrier = tuple(str(i) for i in range(order))
    add = tuple((i + j) % order for i in range(order) for j in range(order))
    neg = tuple((-i) % order for i in range(order))
    return FiniteAlgebra(carrier, {"+": add, "-": neg, "0": (0,)},
                         {"+": 2, "-": 1, "0": 0})
