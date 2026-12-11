# Audit intake: claimed unconditional replacement for eight fibers

Date: 2026-12-08

## Scope and status

The user supplied a detailed proof summary claiming unconditional closure for
(38,29), (41,18), (64,49), (64,55), (73,64), (74,3), (92,13), and
(100,59), with a first-stage reduction for (71,64). The proposed proof avoids
GRH, BSD, finiteness of Sha, analytic-rank conjectures, and global-height-search
bounds. This note records the mathematical architecture and the independent
audit obligations. It does **not** certify the eight conclusions: the underlying
certificate index, scripts, transcripts, exact coefficient files, and terminal
outputs have not yet been inspected.

The proof is a major change of route from the earlier conditional rank/height
search. It should be audited as a finite, certificate-backed argument rather
than by repeating its computations from scratch.

## Logical architecture claimed

1. A genus-five multiquadratic curve with equations y_d^2 = t^2 + d^2 for
   d = U,V,W receives every positive master tuple through the stated forward
   map. No inverse-map surjectivity is required.
2. Four split-cubic elliptic quotients receive maps from the curve. Explicit
   positive rational halves of the quotient images provide full-2 Kummer
   classes and cross-quotient compatibility conditions.
3. Algebraic rank upper bounds, exact rational torsion, and parity tests for
   all nonzero coefficient parities are claimed to show the listed subgroup
   has odd index. Odd index suffices to exhaust every finite 2-primary
   quotient, not to prove full odd-prime saturation.
4. Exact division-polynomial local-height calculations and a valuation tree
   are claimed to produce finite overapproximations Omega, with unresolved
   nodes zero and the negative-valuation tail proved stable.
5. A rank-one global p-adic height equality on each selected quotient pair
   reduces rational points to a local height equation. The all-order coefficient
   bound and precision analysis are used to turn the local test into a
   rigorous congruence modulo p^20.
6. A terminal disk solver intersects the Kummer and height conditions on the
   same actual disk. The supplied state-count table claims empty final states
   for all eight fibers.

## Checks that are mathematically plausible, conditional on certificates

- The forward-only master-tuple map is the right logical direction: it avoids
  needing a converse parametrization of C(Q).
- For a split cubic with full rational 2-torsion, a certified 2-Selmer/rank
  upper bound matching the number of independent points, together with
  exhaustive parity-plus-torsion Kummer tests, can establish odd index.
  Odd index is enough for surjectivity onto finite 2-primary quotients.
- If the quotient maps pull back the origin to the same divisor on the
  genus-five curve, the corresponding global height comparison is a natural
  route to a necessary height relation.
- A valuation-tree overapproximation that retains undecided square tests is
  logically safe for exclusion, provided every branch is covered and every
  infinite tail is proved.
- The final local solver must intersect the Kummer and height predicates on
  the same disk; the supplied summary explicitly says the independent audit
  does so.

## Critical audit obligations

### A. Geometry and maps
- Verify the exact U,V,W data, smoothness, branch divisor, genus computation,
  and the eight rational points at infinity and at zero for each fiber.
- Check all four maps extend as morphisms on smooth projective models and that
  each pullback of the elliptic origin is exactly the same divisor (including
  multiplicities).
- Independently verify the displayed half-point identities, including the
  E_A duplication formula and all exceptional/root cases. The assertion that
  positivity makes every denominator nonzero applies to the target positive
  region; the code must not silently use these formulas at boundary points.

### B. Rank, torsion, and 2-primary image
- Inspect exact PARI and Magma transcripts, flags, proof settings, coefficient
  hashes, and whether every claimed upper bound is genuinely unconditional.
- Verify the complete rational torsion group on each curve, not merely the
  visible 2-torsion.
- Check that parity tests cover every nonzero coefficient vector and every
  torsion translate after all basis replacements; verify each replacement
  identity and termination.
- Confirm the precise group-theoretic implication from odd index to the joint
  finite 2-primary image, including the component maps of 2Q.

### C. Local Omega computation
- Inspect the exact local-height convention and the cited division-polynomial
  identity, including the treatment of O, torsion, zero numerator/denominator,
  nonminimal raw models, and component corrections.
- Check every selected support prime, every tree split, every retained
  undecided square test, unresolved_nodes=0, and infinity_tail_stable=true.
- Independently check the support-prime argument that all omitted primes
  contribute zero differences, including nonintegral t.
- Verify that the Cartesian product across primes is an overapproximation and
  that the diagonal component/Kummer intersection uses the same global state.

### D. p-adic height equality and all-order tail
- Verify that the selected rank-one equality pairs are indeed algebraic rank
  one and that the global p-adic height identity has exactly the stated local
  correction signs and raw-to-minimal scaling terms.
- Inspect the proof that L(G) is nonzero and the exact normalization of
  lambda, h_p, and the branch log_p(p)=0.
- The all-order estimate
  v_p([u^N] rho) >= -4 - 2 floor(log_p(N+1)) is still the most delicate
  analytic claim. Finite agreement through degree 22 or 38, even at high
  precision, does not prove it. The stated differential equation, integrality
  of c2,K, unit leading coefficient, valuation-one center, and sigma
  identities must be turned into a coefficient induction/majorant valid in
  every chart, including branch, origin, two-torsion, and infinity charts.
- Check that the asserted v_p(alpha) >= -3 is certified for the actual
  chosen generators, and that the two integrations and all chart substitutions
  preserve the exact loss claimed.
- Recheck weighted precision propagation from the finite-precision sigma
  initialization, especially for nonzero formal centers.
- Independently verify the tail inequality for every omitted degree and every
  prime used. The p^20 conclusion depends on this, not on numerical agreement.

### E. Terminal exclusion
- Check that every rational point in the positive region lands in a covered
  residue disk and a compatible Kummer/Omega state.
- Verify that a disk is discarded only on a certified no-root result; zero
  polynomials, precision failures, and depth limits must remain unresolved.
- Compare primary and independent solvers on exact inputs and ensure their
  exclusion flags agree.
- Recompute the eight state-count transitions from certificates; counts are
  not rational-point counts and cannot alone certify completeness.

## Important caution

The supplied summary is detailed enough to identify a coherent proof strategy,
but not enough to validate the computational claims. In particular, no
certificate hashes, raw transcripts, complete Omega trees, exact alpha data,
or per-disk terminal certificates were included in the message. Do not mark
CLOSED_UNCONDITIONAL as independently verified until these are inspected.

## Efficient next audit sequence

1. Read FIBER_DATA_AND_CERTIFICATE_INDEX.md and the final audit first; use their
   hashes and commands as the index rather than asking for the entire archive.
2. Inspect the all-order tail proof and its chart-by-chart hypotheses before
   rerunning finite computations.
3. Validate one representative fiber end-to-end (prefer (38,29), for which
   some independent local work already exists), then test whether the same
   scripts and lemmas apply uniformly to the other seven.
4. Only investigate discrepancies or missing certificate links; do not
   rediscover the claimed rank descents, finite-field counts, or polynomial
   identities if the supplied transcripts genuinely certify them.

## (71,64)

Treat this only as a first-stage reduction until its own rank-one pair, Omega
coverage, tail estimate, and terminal state elimination are supplied.
