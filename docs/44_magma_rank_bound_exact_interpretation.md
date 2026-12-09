# Magma rank-bound audit: precise interpretation of the documented intrinsic

Date: 2026-12-08

This note refines the earlier provenance checklist using the current Magma
Handbook and the V2.21 release notes.

## What the named intrinsic certifies

The Magma Handbook's "Higher 2-power Isogeny Descents" section documents

  TwoPowerIsogenyDescentRankBound(E, T : Cutoff, MaxSteps, ...)

for E/Q with a rational 2-torsion point T. It computes an upper bound for
rank E(Q) from Selmer groups attached to the 2-isogeny and its dual, with
higher 2-power steps and Cassels-Tate refinements. The handbook describes
the output as an integer upper bound plus auxiliary sequences. It also
explains that the bound at step m is obtained from images of Selmer groups
for the iterated isogenies in the first-level Selmer groups.

The V2.21 release notes independently identify the intrinsic as Tom
Fisher's higher-descent rank-bound algorithm. They state that the default
five steps can be increased to six for curves with full rational 2-torsion,
equivalent to a full 8-descent.

This is an algebraic Selmer-descent upper bound. It is unconditional in the
usual sense: it does not require GRH, BSD, analytic rank, or finiteness of
Sha. A matching set of independent rational points then proves the exact
rank.

Sources:
- Magma Handbook 2.30-1:
  https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/mordell-weil.html
- Magma V2.21 release notes:
  https://magma.maths.usyd.edu.au/magma/releasenotes/2/21/
- Earlier Handbook presentation of the same algorithm:
  https://www.math.uzh.ch/sepp/magma-2.25.2-ds/HandbookVolume10.pdf#page=181

## Important distinction for full 2-torsion

For a curve with full rational 2-torsion there are three nonzero rational
2-torsion points, hence three possible 2-isogenies. Magma's handbook
explicitly illustrates that different 2-isogenies can yield different rank
bounds, and recommends trying the alternatives / using full 2-descent when
one bound is weak.

Therefore the certificate audit should record which 2-torsion point T was
used for each quotient. If the run reports a bound equal to the known point
rank, one successful isogeny descent is sufficient; it is not necessary that
all three isogenies give the same bound. If the summary claims all three
were checked, that is a stronger cross-check, not a logical requirement.

## Minimal certificate checklist

For each curve:
1. Verify the exact raw Weierstrass coefficients and the model used in Magma.
2. Verify the exact rational 2-torsion point T.
3. Record MaxSteps (and Cutoff if changed); for full 2-torsion, note whether
   six steps were used when the claimed full 8-descent strength depends on it.
4. Verify the first returned value is the integer rank upper bound.
5. Independently verify the listed rational points and their independence.
6. Check upper bound = number of independent non-torsion points.

Do not confuse this with Magma's generic RankBounds / MordellWeilShaInformation
or a generic Mordell-Weil group computation. The named descent intrinsic is
the clean provenance path.

## Research decision

This question is now resolved at the level of algorithm provenance. It no
longer deserves a separate research branch. Only a quick transcript check is
needed when the certificate is available. The main proof bottleneck remains
the all-order local-height tail and the actual terminal-state emptiness.
