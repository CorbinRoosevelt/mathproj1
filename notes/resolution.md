# Loop resolution (2026-12-05)

**Outcome: negative, in the only sense available.** No elliptic-free proof of FLT was found.
Every route examined (barrier-atlas.md, rows 1–16) ends at one of three barriers:
- **5a:** the p-part of Cl(ℚ(ζ_p)) and its eigenspaces;
- **2:** counting or density;
- **5b/5c:** abc-strength height bounds, or modularity.

This is **not** a proof that no elliptic-free proof exists. Such a meta-theorem is not formalizable
here, and nothing in this repo claims it.

## Last open item: archimedean smallness for balanced solutions (closed)
Mihăilescu's Runge step for Catalan needs a conjugate of x − ζ that is *exponentially* small
relative to its typical size. For x^p + y^p = z^p with 0 < x ≤ y < z:
- z − y ≥ 1 gives x^p ≥ p·y^{p−1}, so x > y^{1−1/p}. The solution is balanced: x, y, z are all of
  size about z.
- Conjugates: |x + ζ^k y| ≥ y·|1 + ζ^k| − |x − y|·(…). The smallest is at ζ^k ≈ −1, where
  |1 + ζ^k| ≈ π/p. So min_k |x + ζ^k y| ≳ y/p, while the typical size is about y.
- The relative smallness is at most a factor of order p, which is *polynomial*. Runge-type arguments need
  something like (cp)^{−p/2}. So no archimedean smallness exists to exploit. This confirms row 15's
  "FLT is wild and balanced" by direct estimate.

## What a positive resolution would require (unchanged)
1. Uniform-in-p, elliptic-free control of the relevant minus-part eigenspaces of Cl(ℚ(ζ_p))[p].
   It would be stronger than anything Kummer–Vandiver theory gives, since irregular eigenspaces exist.
   Row 16 shows the first-case form of this: N(t) > i(p), which needs mod-p nonvanishing of
   ≥ p/4 incomplete Gauss-type sums for every t.
2. Or a ℤ-specific nonexistence theorem for finite flat group schemes, uniform in p, without modularity.

## GRH
If the announced Alpöge–Claude GRH proof holds, it still does not unlock any route here
(eichler-gap.md, "Would GRH help?").

## Status of the loop
Stopped. Restart only if a new ingredient appears, for example:
- a published lower bound on the sparsity of the Mellin transform of k ↦ t^k mod p beyond √p;
- an unconditional sublinear bound on the irregularity index i(p).
