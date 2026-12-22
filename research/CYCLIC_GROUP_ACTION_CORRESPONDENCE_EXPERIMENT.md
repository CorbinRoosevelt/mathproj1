# Finite cyclic actions: action-sensitive correspondence search

**Status:** executable finite experiment and proposed search heuristic. The
mathematics of cyclic actions and equivariant maps is standard. The experiment
tests whether retaining the action, rather than only the abstract acting group,
helps expose candidate correspondences. It does not establish a universal
discovery algorithm.

## Question

When two finite objects carry actions of a common symmetry group, how much
more can we discover by comparing the actions and their equivariant maps than
by comparing the abstract group alone?

The first tractable case is a cyclic group. An action of C_m on a finite set
X is completely specified by the permutation induced by a generator, subject
to the condition that its m-th power is the identity.

## Executable model

`research/cyclic_group_actions.py` represents a C_m-action by:
- the order m of the acting cyclic group;
- a finite carrier;
- the permutation induced by the chosen generator.

It computes orbit partitions and fixed-point counts, enumerates group
homomorphisms C_m -> C_n by the possible image of a generator, and exhaustively
enumerates maps satisfying

[
f(g\cdot x)=\phi(g)\cdot f(x).
]

For cyclic groups, if the source generator maps to the h-th power of the
target generator, the homomorphism condition is (mh=0\pmod n). It is enough
to check equivariance on the generator because every group element is one of
its powers.

The resulting certificates record the group orders, chosen generator image,
map, and number of point equations checked. They establish equivariance for
the supplied finite actions; they do not by themselves establish preservation
of additional operations, relations, or useful mathematical constructions.

For finite actions of a cyclic group, the multiset of orbit sizes is in fact a
complete invariant of the action up to equivariant isomorphism: every orbit is
\(C_m/H\), and a cyclic group has exactly one subgroup of each possible
index dividing \(m\). This is a special advantage of the cyclic test case,
not a general rule for arbitrary groups, where stabilizer conjugacy classes
carry information that orbit cardinalities alone can miss.

## Hand-checkable examples

### Same abstract group, different actions

Let C_2 act on X={a,b} in two ways.

1. Trivially: the generator fixes both points. There are two singleton orbits
   and two fixed points for the nonidentity group element.
2. Regularly: the generator swaps the two points. There is one orbit of size
   two and no fixed points for the nonidentity element.

Both examples have the same acting group C_2 and the same carrier size. Their
action profiles differ.

The equivariant-map counts are also directional:
- trivial action -> regular action: 0 maps, because an image would have to be
  fixed by the target generator, which has no fixed points;
- regular action -> trivial action: 2 maps, the two constant maps.

This is a compact demonstration that the group label alone misses
correspondence-relevant information, and that existence/counts of maps can be
asymmetric.

### Homomorphism-mediated correspondence

Let C_2 act regularly on a two-point set. Let C_4 act regularly on four points.
Use the homomorphism C_2 -> C_4 sending the source generator to the square of
the target generator. The square acts on the four-point target as two
transpositions. There are four equivariant maps: choose the image of one
source point freely, and equivariance determines the other.

The homomorphism sending the source generator to the identity also exists.
It makes the source action invisible to the target action, so there are four
equivariant maps, all constant. Both homomorphisms yield four maps here, but
their structural behavior differs: the square-image homomorphism yields
nonconstant maps as well, while the identity-image homomorphism does not.

This example shows why exact group isomorphism is too restrictive as a search
condition: a quotient-compatible or homomorphism-mediated action comparison
can still expose a structured map.

## Composing connections through an intermediate action

The prototype also composes two equivariant-map certificates when the first
target carrier is the second source carrier and their middle acting-group
orders agree. If the successive generator images are exponents \(h\) and
\(k\), the composite sends the original generator to exponent \(hk\)
modulo the final group order. A regression test constructs a C2-to-C4 map
followed by a C4-to-C4 map, composes them, and checks the resulting
homomorphism-mediated equivariance equation directly.

This is a concrete small case of a broader search principle: a direct
correspondence may be absent or hard to see, while a path through an
intermediate abstraction can be valid. The composition routine verifies the
finite action-level equations; it does not imply that arbitrary semantic
properties or extra operations are preserved along the path. Those must be
checked separately at the construction level.

## Reproduction

Run from the repository root:

```sh
python -m unittest research.tests.test_cyclic_group_actions -v
```

The tests check action validity, orbit and fixed-point profiles, directional
equivariant-map counts, and homomorphism-mediated transfer. The expected
counts above are derived directly from the definitions and are independently
asserted by the tests. No execution or CI result is claimed by this note.

## What this experiment supports—and what it does not

It supports the modest methodological point that a symmetry-aware index
should store the action, not merely the isomorphism type of the acting group.
Orbit partitions, fixed-point counts, and equivariant maps are cheap
descriptors/certificates in this finite setting.

It does not show that:
- action signatures are complete invariants;
- more equivariant maps means a more meaningful connection;
- every useful structural correspondence is symmetry-compatible;
- a map preserves operations or terms not included in the action model;
- the finite cyclic case generalizes automatically to arbitrary groups,
  infinite structures, or higher symmetries.

A next experiment should attach selected algebraic operations and relations
to these finite G-sets, then compare equivariance with preservation of held-out
terms/contexts. That would test whether symmetry data can accelerate the
search for construction-preserving correspondences rather than merely
classifying actions.

## Current conclusion

The smallest executable result is already useful: **the acting group and its
action are distinct pieces of information**. Candidate discovery should
compare structured actions and then verify what the resulting maps preserve
in the constructions that matter. This remains a heuristic inside the wider
goal of discovering homologous structures, not a definition of structural
homology.

## Search cost and scope

The first implementation enumerated all \(|Y|^{|X|}\) functions and checked
at most \(|X|\) generator equations per function. The current implementation
uses the source orbit decomposition instead. For a source orbit of length
\(d\), an equivariant map is determined by the image \(y\) of one
representative, and that image must satisfy
\(\phi(g)^d\cdot y=y\). Each allowed representative image determines the
map on the entire orbit. Choices on distinct source orbits are independent. If the source has orbit
lengths \(d_1,\ldots,d_r\), and \(\tau\) is the target generator
permutation, the exact count is

\[
\left|\operatorname{Eq}_\phi(X,Y)\right|
=\prod_{i=1}^{r}\left|\operatorname{Fix}
\left(\tau^{h d_i}\right)\right|,
\]

where \(h\) is the target-generator exponent chosen as the image of the
source generator under \(\phi\). This follows because an equivariant map
must send a source orbit representative to a point fixed by
\(\tau^{h d_i}\), and every such choice extends uniquely around that orbit.
The product follows from independent choices on disjoint source orbits.

If the source has orbit lengths \(d_1,\ldots,d_r\), and \(a_i\) target
points are fixed by the corresponding target-step power, the number of maps
is exactly \(K=\prod_i a_i\). The implementation's straightforward work is
\(O(|X||Y|+K|X|)\): it finds source orbits and admissible representative
images, then materializes each returned map. This is output-sensitive and
can be dramatically smaller than brute-force function enumeration, but the
output itself can still be exponential in the number of source orbits.

The module also exposes a count-only operation. If the source orbit lengths
are \(d_1,\ldots,d_r\), and \(a_i\) target points are fixed by the
corresponding target-step power, it returns \(\prod_i a_i\) without
constructing the maps. For example, between a trivial action on 12 points and
a trivial action on 10 points there are \(10^{12}\) equivariant maps; the
count-only operation obtains this integer without allocating a trillion
mapping records.

The test suite cross-checks the orbit-based enumerator against an independent
brute-force definition on several small actions and all homomorphisms between
their acting cyclic groups, and checks count-only results against enumeration
where enumeration is tractable. It also tests a count far too large to
materialize. These are exact finite regression checks, not a broad
scalability benchmark. The prototype takes generator permutations as input;
it does not enumerate all possible actions or compute full automorphism
groups. For larger carriers, partial-map backtracking and further orbit
constraints may help, but should be benchmarked against this exact baseline
before being adopted.