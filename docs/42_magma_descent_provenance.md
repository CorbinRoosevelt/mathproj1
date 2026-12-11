# Magma descent provenance: narrowing the rank-audit question

Date: 2026-12-08

The current Magma Handbook gives a much sharper answer than the generic
"RankBounds may use analytic methods" warning.

## Exact unconditional route

The documented intrinsic

  TwoPowerIsogenyDescentRankBound(E, T : Cutoff, MaxSteps, ...)

computes an upper bound for rank E(Q) from Selmer groups attached to an
isogeny with rational 2-torsion kernel and its dual, iterating higher
2-power isogeny descents. The handbook describes the bound directly as an
upper bound obtained from these Selmer images. It does not invoke analytic
rank or Heegner points in this intrinsic's description.

For the eight curves with full rational 2-torsion, the proof's reference to
"rational 2-isogeny descents" is therefore plausible and can be genuinely
unconditional if the saved Magma transcripts call this intrinsic (or the
documented algebraic 2-descent routines) and retain its returned bound.

The distinction matters because Magma's general RankBounds / Rank /
MordellWeilGroup machinery can, depending on release and circumstances,
combine 2-, 4-, 8-, 3-descent with analytic-rank and Heegner methods. A
transcript that merely reports RankBounds is not enough to identify which
branch supplied the result.

## What to inspect in the certificate

1. Exact Magma version and exact intrinsic name.
2. For TwoPowerIsogenyDescentRankBound: curve coefficients, chosen rational
   2-torsion point, Cutoff, MaxSteps, and the returned integer bound.
3. Confirm that the returned bound equals the number of independent
   non-torsion points certified separately.
4. If the transcript uses RankBound(E : Isogeny := phi) or RankBound(E :
   Isogeny := two), tie it to the handbook's algebraic descent implementation
   and preserve the descent transcript.
5. Do not infer unconditionality from a generic RankBounds result or from
   proof.all(true) alone; the latter is not a substitute for identifying
   the algorithm used.

References:
- Magma Handbook v2.30-1, "Mordell-Weil Groups and Descent Methods":
  https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/mordell-weil.html
- Magma Handbook index, elliptic curves over Q:
  https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/index-elliptic-curves-over-qand-number-fields.html
- Magma V2.21 release notes (general Mordell-Weil machinery may use descent,
  analytic rank and Heegner points):
  https://magma.maths.usyd.edu.au/magma/releasenotes/2/21/

## Research-direction decision

This is worth checking once against the actual saved transcript, not by
re-running all eight descents. If it is the named intrinsic and the returned
bounds match the point ranks, close the rank-provenance audit and move on.
The research bottleneck remains the all-order p-adic height tail and the
terminal-state certificates, not further rank computation.
