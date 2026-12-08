# 16. Why ideas die fast: six failure modes and a pre-flight filter

Dec 6, 2026, ~4:30 PM MST. Written after ~25 killed ideas:
- LS1–LS12 (docs/08);
- the docs/11 and docs/13 lines;
- B1–B8 (docs/14);
- this session's step-5 attempts.

**Process error.** Each barrier was recorded after the idea died, but never turned into a test applied
*before* generating or computing. Almost every death below could have been predicted in a minute.

## The six failure modes (with the ideas each one killed)
**F1. Necessary-condition / Galois-invariant properties (within the tested comparison-field setup).**
- What it is: anything derived from the cuboid equations by algebra, Galois theory or local analysis
  over a general field.
- Why it fails: cuboids exist over fields of every degree ≥ 2 (Euler bricks, Colman, Bremner's cubic
  fields), so every such property also holds for those cuboids and cannot distinguish Q.
- Killed: LS1–LS3, LS5, the 2-adic depth tower (docs/15), odd-ℓ congruences, odd degree (OD),
  Kummer injectivity over general fields.
- **Kill test:** run the argument over Colman's Q(√−209), a brick field Q(√2929), and a cubic Bremner
  field. Name the step that breaks. If none breaks, the proposed field-uniform mechanism does not distinguish Q. This does not rule out a modified argument that uses a genuinely Q-specific arithmetic input.

**F2. Near-miss (obstruction-class) data.**
- What it is: statistics of the class d of the one irrational length in near-cuboids: residues, prime
  counts, class numbers of Q(√d) or Q(i, √d).
- Why it fails: a Q-cuboid has d = 1, and d = 1 satisfies every multiplicative, residue or
  class-group pattern trivially. Patterns on d are either forced by the near-cuboid's own structure
  (genus theory, sum of two squares) or are size statements ("d is never small"), which are
  abc-type and unprovable.
- Killed: LS6, LS10, GC_h, sqf-prime residues, 4 | h of edge-type fields.
- **Kill test:** does the pattern exclude d = 1 for a reason other than size? If not, it is dead.

**F3. Per-instance finiteness.**
- What it is: finiteness for fixed data, such as a twist class c, a set of primes S, a group Γ, a
  fiber, or a single curve.
- Why it fails: the cuboid generates its own data, which is unbounded.
- Killed: B1, Chabauty per twist, Brauer–Manin per twist (LS7), the Subspace theorem (LS12),
  rank-uniform unit equations (B7).
- **Kill test:** is the bound uniform over all data a solution can generate itself? If it is only
  uniform per instance, it is dead.

**F4. Re-encoding.**
- What it is: passing to Galois representations, Kani gluing or genus-2 Jacobians, Bianchi forms,
  Siegel threefold points, Res_{K/Q}, direction cosines, or Stoll–Testa's Z.
- Why it fails: the new object's moduli space is B or a twist of it.
- Killed: LS11, the GSp₄ image classification (docs/14 addendum 6), the Y and Z reformulations.
- **Kill test:** write down the moduli space of the new object. If it is birational to (a twist of)
  B, it is only a reformulation. Such moves are useful only if they import a theorem *about that
  moduli space* that is not about its rational points.

**F5. Structure X does not have.**
- What it is: tools that need 1-forms, an Albanese, étale covers, dominant self-maps, or a group law.
- Why it fails: X has q = 0 and π₁ = 1, and it is of general type, so Kobayashi–Ochiai leaves it only
  a finite group of birational self-maps.
- Killed on B itself: LS4 (descent), LS8, B8 (Mazur, direct Chabauty/formal immersion), the derived-brick symmetry.
- **Kill test:** does the tool need a map out of X, a cover of X, or a self-map of X? If so, dead.

**F6. Special locus only.**
- What it is: a method that excludes a closed subset (isogenous locus, étale correspondences,
  octahedral graphs).
- Why it fails: it cannot reach the generic point (B4).
- **Kill test:** does the argument use a structure, such as an isogeny or a lift, that exists only on
  a curve inside X? If so, it can only ever close that curve.

## Scope and limitations of this filter

This filter summarizes failure modes encountered in the approaches studied so far; it is not a classification theorem for all possible methods. Its broad statements should be applied to the exact mechanism of a proposed argument, not to superficial similarities in vocabulary. For example, a method involving Galois data is not automatically F1: ask whether the decisive implication truly holds over the comparison fields. A method involving a curve, cover, or group action is not automatically F5: identify the specific structure required and prove that the projective surface lacks it in the relevant setting. New mathematics can invalidate, refine, or bypass a filter. Record such counterexamples and revise the filter rather than protecting it.

**Important boundary of F5:** it concerns a method that needs the missing structure on the parameter surface \(B\) itself. It does not rule out constructing an auxiliary curve or cover over a single fiber/parameter and applying Chabauty there. Such a route is instead exposed to F3: the rank or point bound must be uniform over all admissible parameters. The Peschmann genus-five cover in docs/26 §§2.11–2.14 is an example of this distinction; its five-elliptic decomposition is real structural progress, but its rank sum is not yet uniformly bounded.

## The common root
- All of the cuboid condition's geometric, Galois and local content is the single surface B, with its
  level-8 structure. That content is the same over every field (F1, F4).
- The one input specific to Q is that the point is **rational over Q**. Used as Galois invariance,
  rationality only gives F1 (other fields have Galois-invariant points too).
- So a viable idea must use rationality over Q in a way that is **not** Galois-theoretic. That means
  arithmetic size or discreteness: Z is discrete in R, Q has exactly one place at infinity and it is
  real, and Z has no units of infinite order.
- It must also be uniform (F3) and must not need extra structure on X (F5).
- This is exactly the profile of a Diophantine-approximation method on surfaces. Such methods exist
  for integral points (Corvaja–Zannier) and for subvarieties of abelian varieties (Faltings, Vojta),
  but not for rational points on simply connected surfaces of general type.

## Pre-flight filter (apply before any computation; record which tests the idea passes)
1. F1: name the step that fails over Q(√−209), Q(√2929) and a cubic Bremner field.
2. F2: if it uses near-miss data, explain why d = 1 is excluded other than by size.
3. F3: check that the bound is uniform in the data the solution generates.
4. F4: identify the new moduli space. If it is B, name the non-rational-point theorem being imported.
5. F5: check that the idea needs no map out of X, cover of X or self-map of X.
6. F6: check that it reaches the generic point.

An idea that cannot pass 1, 3 and 5 is usually not worth an expensive computation. But first identify the exact mechanism and the precise failed step. A cheap exploratory calculation may still be useful for discovering a counterexample, locating the boundary of a filter, or exposing a missing hypothesis. The filter is a navigation aid, not a substitute for mathematical analysis.

## Navigation: what passes the filter, and the cheapest calibrating probe
Step 1 asks which property of Q, as against every other field, is used. The candidates:

| Q-feature | also held by | cuboids known there? |
|---|---|---|
| one infinite place | imaginary quadratic fields | yes: Colman, Q(√−209), h = 20 |
| unit rank 0 | imaginary quadratic fields | yes: Colman |
| unit rank 0 **and** class number 1 | the 9 Heegner fields Q(√−d) | **unknown** |
| one infinite place, and it is real | Q only | — |

So the cheapest navigation probe is: **does X have non-degenerate points over Q(i)**, or over another
Heegner field? A cuboid with all seven lengths in Q(i), say.
- If one is found, every argument based on {discrete ring of integers, unique factorisation, no units}
  is dead in one stroke. Only "the unique place at infinity is real" would remain as Q's distinguishing
  feature, which tells a proof what it must use.
- If none is found, the probe is inconclusive, but cheap.
- Result: see the addendum below.

## Addendum: the Q(i) probe (Dec 6, 2026, ~4:50 PM MST)
- Literature: Colman (Fibonacci Quart. 32, 1994) built a Gaussian-integer cuboid with nonzero edges
  but a zero diagonal, and asked for one with all seven lengths nonzero. That question appears open.
  (The paper's host was unreachable from here; this is from the search snippet.)
- Search (`scripts/experiments/gaussian_cuboid.c`): edges u + vi with |u|, |v| ≤ 200.
  - Found 58 554 Gaussian Euler bricks (all faces nonzero): 282 of rational type, where every edge is
    real or purely imaginary, and 58 272 genuinely Gaussian.
  - **No perfect cuboid.**
- Calibration: a Gaussian integer of absolute value A is a square with probability about 1/(4A).
  Summing over the bricks, the **expected number of perfect cuboids is ≈ 0.11**.
- Zero observed is therefore **no evidence either way**. Reaching an expectation near 1 would need far
  larger R at cost ~R⁴: the bound-raising trap. Stopped.
- **Navigation verdict.** The probe that would separate "unit rank 0 + class number 1" from "unique real
  place" cannot be settled by search. Gaussian bricks are ~200× more plentiful than rational-type
  bricks at this size, yet the heuristic still predicts almost no perfect ones. So "no cuboid over
  Q(i)" is heuristically as expected as "no cuboid over Q", and it gives no structural signal.
- **Lesson (added to F2/F3).** Before running a search as a probe, compute the expected number of hits
  under the random model. If it is ≪ 1, a null result carries no information, so do not run it.

## F7 (added Dec 6, 2026, from docs/18). Counting is not finiteness
Uniform unconditional upper bounds N(X, H) ≪ H^{θ+ε}, with θ > 0 (determinant method), never reach
zero. Sparseness heuristics have the same flaw. **Kill test:** does the method's bound tend to a
constant as H → ∞? If not, it cannot prove non-existence.

## Unification (docs/18)
F3 and B1 are the core: every unconditional finiteness method works once the twist class's support
is bounded (SC), and none can prove SC. **New ideas must target SC directly, or show why the support
is bounded.**

## F8 (added Dec 7, 2026, from ledger row 11). Size-blind conditions
- The cuboid condition and SC are Galois conditions: the Kummer classes c_j are *rational*, with
  bounded support. Height, radical and abc/Szpiro inequalities constrain only magnitudes.
- Example: abc over Q(i) forces |c₁c₂c₃| ≫ H^{2−ε}, while a random s has |c₁c₂c₃| ≈ H⁶.
- **Kill test (two-line scaling check):** compute what the inequality demands and what a random point
  achieves. If random points satisfy it easily, the inequality cannot detect cuboids.

## F9 (added Dec 7, 2026, from docs/19). Genericity fallacy
- The error: treating a special (closed) condition as preserved under deformation. Example: an
  orbifold signature with m = 1 at a cone point needs special contact with the exceptional curve, and a
  generic deformation destroys it.
- **Kill test:** for every "it moves, so contradiction" argument, check that the property used is
  *open* in the family. If it is closed, the argument is invalid.
