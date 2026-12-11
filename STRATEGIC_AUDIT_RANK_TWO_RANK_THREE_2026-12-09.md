> **SUPPORTING HISTORICAL AUDIT.** The QuarterFree route is not the primary line; Asiryan's rank-at-least-two theorem closes the rank-one bottleneck. Current priorities are in [research/STATUS.md](research/STATUS.md).

# Strategic audit: do not spend the main effort on QuarterFree

**Date:** 2026-12-09  
**Purpose:** distinguish a useful auxiliary lemma from a line that can advance global nonexistence.

## Finding

The external formalization yachi/lean-playground, file LeanPlayground/PerfectCuboid/KummerDescent.lean, gives the exact logical role of the quarter condition:

- pattern_quarter derives a quarter abscissa from the rank-one pattern.
- not_inRankOne_of_quarterFree uses the absence of quarter points to exclude rank-one configurations.
- quarterFree_iff and its variants translate that auxiliary condition back to a square condition on a derived cuboid triangle.
- The file explicitly notes that the degenerate box (a,b,0) satisfies the quarter condition. Thus a proof of QuarterFree cannot come from a blanket congruence obstruction; it must use positivity in an essential global way.

This was a meaningful approach before the rank-one issue was settled. But Asiryan's arXiv:2610.10643 (2026) now proves unconditionally that the three points attached to any positive cuboid generate a subgroup of rank at least two. The older rank-one bottleneck is therefore already closed by an independent result. Proving QuarterFree would not eliminate a remaining possibility for a perfect cuboid; it would only give another route to a known rank lower bound.

## Decision on recent work

The conditional valuation filter in QUARTER_TRIANGLE_PRIME_SUPPORT_AUDIT_2026-12-09.md is mathematically valid, but it does not change the global problem. It is retained as an audit trail, not promoted as a main research direction.

Likewise:
- the pair-O quartic is the standard 2-isogenous curve;
- the rank-two lattice observation is a rewriting of the primitive relation and does not bound its odd coefficients;
- Gaussian prime allocation and the broad common-hypotenuse setup are already in the 2026 literature.

These directions should not be extended unless a new consequence is found that rules out a genuine rank-two or rank-three configuration.

## The actual remaining target

For a hypothetical cuboid, the attached points generate rank at least two. The fixed-squareclass finiteness theorem (arXiv:2609.38650) gives finitely many similarity classes for each fixed squarefree invariant and a weighted zero-density result, but it does not rule out an isolated point for a particular invariant.

The remaining problem is therefore to exclude rational points on the positive compatibility surface in the rank-at-least-two setting, or to obtain a uniform arithmetic restriction that makes the finite set empty. Rank two and rank three must be treated separately:

1. **Generated rank two:** the three points have one primitive integral relation. The unresolved issue is to control the actual coefficients, not merely their parity modulo two. Any proposed elliptic-net or division-polynomial argument must handle arbitrary coefficients and prove a uniform estimate or a contradiction with positivity.
2. **Generated rank three:** the three points are independent. No rank-two relation or seven-pattern Kummer audit applies. This case requires a genuinely three-dimensional Mordell–Weil / compatibility-surface argument.

## Working criterion

Do not count another necessary congruence, squareclass identity, or finite search as progress unless it does at least one of the following:
- excludes a named nonempty rank-two or rank-three case;
- proves a new uniform height/denominator bound;
- reduces the remaining rational-point problem to a curve or covering whose rational points can actually be determined;
- identifies a local obstruction that applies to every positive cuboid, not merely to one selected parametrization.

**Status:** no proof of nonexistence has been obtained. The perfect-cuboid problem remains open. The main effort is now redirected away from the rank-one/quarter-free detour and toward the rank-two and rank-three compatibility problem.
