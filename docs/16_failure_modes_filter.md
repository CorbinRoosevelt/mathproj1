# 16. Failure modes as a falsifiable navigation aid (not a blacklist)

Dec 6, 2026, ~4:30 PM MST. Written after ~25 killed ideas:
- LS1–LS12 (docs/08);
- the docs/11 and docs/13 lines;
- B1–B8 (docs/14);
- this session's step-5 attempts.

**Process lesson, with an important limit.** These tests can expose repeated logical failures, but they are not a catalogue of dead mathematical subjects. A filter entry applies only when the proposed argument uses the exact mechanism described. A new combination, invariant, hypothesis, or cross-link can reopen a route at any time. Do not reject an idea merely because it uses a familiar tool or resembles a listed failure.

## The tested failure mechanisms (with the arguments they currently constrain)
**F1. Necessary-condition / Galois-invariant properties (within the tested comparison-field setup).**
- What it is: a proposed necessary condition whose decisive derivation is field-uniform and transfers unchanged to the comparison fields tested.
- Why that version fails: cuboid analogues exist over fields of several degrees (Euler bricks, Colman, Bremner's cubic fields), so a condition satisfied there cannot by itself distinguish the rational-field case. This does not exclude a Galois/local argument with a genuinely Q-specific ingredient, nor an interaction between local data at different places.
- Killed: LS1–LS3, LS5, the 2-adic depth tower (docs/15), odd-ℓ congruences, odd degree (OD),
  Kummer injectivity over general fields.
- **Kill test:** run the argument over Colman's Q(√−209), a brick field Q(√2929), and a cubic Bremner
  field. Name the step that breaks. If none breaks, the proposed field-uniform mechanism does not distinguish Q. This does not rule out a modified argument that uses a genuinely Q-specific arithmetic input.

**F2. Near-miss (obstruction-class) data.**
- What it is: statistics of the class d of the one irrational length in near-cuboids: residues, prime
  counts, class numbers of Q(√d) or Q(i, √d).
- Why the tested versions stall: at a perfect cuboid the near-miss parameter specializes to d = 1. Any statistic that becomes tautological at d = 1 supplies no obstruction. Other statistics must be evaluated at that specialization individually; they are not ruled out by this observation.
- Killed: LS6, LS10, GC_h, sqf-prime residues, 4 | h of edge-type fields.
- **Kill test:** does the pattern exclude d = 1 for a reason other than size? If not, it is dead.

**F3. Per-instance finiteness.**
- What it is: finiteness for fixed data, such as a twist class c, a set of primes S, a group Γ, a
  fiber, or a single curve.
- Why it is insufficient alone: the cuboid generates its own data, which is unbounded. Per-instance finiteness can still be useful when combined with a uniform theorem, a descent between instances, or a restriction on the data.
- Killed: B1, Chabauty per twist, Brauer–Manin per twist (LS7), the Subspace theorem (LS12),
  rank-uniform unit equations (B7).
- **Scope test:** is the bound uniform over all data a solution can generate itself? If not, record the missing uniformity input. Do not call the per-instance theorem useless or the whole method dead.

**F4. Re-encoding.**
- What it is: passing to Galois representations, Kani gluing or genus-2 Jacobians, Bianchi forms,
  Siegel threefold points, Res_{K/Q}, direction cosines, or Stoll–Testa's Z.
- Why re-encoding alone has not reduced the problem: in the tested cases the new object's moduli space is B or a twist of it. A different arithmetic theorem on that object, a useful integral model, or an exploitable map may still make the re-encoding productive.
- Killed: LS11, the GSp₄ image classification (docs/14 addendum 6), the Y and Z reformulations.
- **Kill test:** write down the moduli space of the new object. If it is birational to (a twist of)
  B, it is only a reformulation. Such moves are useful only if they import a theorem *about that
  moduli space* that is not about its rational points.

**F5. Structure X does not have.**
- What it is: tools that need 1-forms, an Albanese, étale covers, dominant self-maps, or a group law.
- Why the listed direct-on-B arguments lack their required input: X has q = 0 and π₁ = 1, and is of general type, so the particular methods requiring those structures cannot be applied directly. This says nothing against auxiliary varieties or a different construction.
- Killed on B itself: LS4 (descent), LS8, B8 (Mazur, direct Chabauty/formal immersion), the derived-brick symmetry.
- **Scope test:** does the tool require a map out of X, a cover of X, or a self-map of X? If so, verify that this exact structure exists on the object to which the theorem is applied; if not, try auxiliary varieties rather than discarding the subject.

**F6. Special locus only.**
- What it is: a method that excludes a closed subset (isogenous locus, étale correspondences,
  octahedral graphs).
- Why it fails: it cannot reach the generic point (B4).
- **Kill test:** does the argument use a structure, such as an isogeny or a lift, that exists only on
  a curve inside X? If so, it can only ever close that curve.

## Scope and limitations of this filter

This filter summarizes failure modes encountered in the approaches studied so far; it is not a classification theorem for all possible methods. Its entries are provisional, mechanism-specific, and explicitly open to revision. Its broad statements should be applied to the exact mechanism of a proposed argument, not to superficial similarities in vocabulary. For example, a method involving Galois data is not automatically F1: ask whether the decisive implication truly holds over the comparison fields. A method involving a curve, cover, or group action is not automatically F5: identify the specific structure required and prove that the projective surface lacks it in the relevant setting. New mathematics can invalidate, refine, or bypass a filter. Record such counterexamples and revise the filter rather than protecting it.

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

An idea that appears not to pass 1, 3 or 5 should trigger a scope check and, where useful, a cheap exploratory test—not automatic rejection. First identify the exact mechanism and precise failed step. A cheap calculation may expose a counterexample, a missing hypothesis, a hidden interaction, or a way around the filter. The filter is a navigation aid, not a substitute for mathematical analysis.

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
- If one is found, any argument relying solely on those shared features would be invalidated. Other combinations of those features with genuinely Q-specific input would remain open.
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

## Current common bottleneck in the methods surveyed (docs/18)
In the standard unconditional finiteness methods surveyed in docs/18, bounded twist support (SC) is a recurring sufficient input, and none of those surveyed methods proves SC. This is a map of the methods examined, not an impossibility theorem and not proof that every future route must establish SC. A new method may bypass twist support entirely.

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
