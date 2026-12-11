# M-157 — valuation-leader star to nine-hypotenuse decoder

**Date:** 2026-12-11  
**Question:** For an odd prime \(p\mid D\), does the valuation-leader star in the three primitive matching triangles determine the prime's complete support and valuation profile among the nine primitive face/body/matching hypotenuses?  
**Status:** exact hand-proved cross-network theorem, obtained by composing M-83, M-121, and M-139 with the six-atom support decoder. It is a local classification theorem for a hypothetical primitive perfect cuboid, not a nonexistence result. Targeted literature review found the adjacent ingredients but no statement of this cross-network decoder; candidate-new relative to the inspected sources only.

## 1. The pattern noticed across the main branch

The earlier K4 matching-triangle analysis (M-83 and its weighted refinement) says that for every odd prime in the squarefree physical support, the six normalized matching legs occupy the star at the unique valuation-leading vertex. The later nine-hypotenuse analysis (M-121 and M-139) says that a prime dividing the body diagonal occupies either three or four of the nine primitive hypotenuses, with the four-place case occurring precisely when the body-diagonal endpoint is valuation-leading on a diagonal atom.

These statements are recorded in different networks and at different points in the branch. Their shared local datum is the valuation leader of the physical K4 support. The question is whether the weighted star itself, together with the atom label, decodes the full nine-hypotenuse profile.

## 2. Notation

Let \(A,B,C,D\) be the primitive edges and body diagonal, with face diagonals \(E,F,G\). The six normalized matching legs are
\[
\frac{AD}{K_A},\frac{BC}{K_A},
\frac{BD}{K_B},\frac{AC}{K_B},
\frac{CD}{K_C},\frac{AB}{K_C},
\]
where
\[
K_A=uvq_Bq_C,\quad K_B=veq_Aq_C,\quad
K_C=ueq_Aq_B,
\]
and
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\quad q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
The nine primitive hypotenuses are
\[
(F_A,F_B,F_C,H_A,H_B,H_C,h_A,h_B,h_C),
\]
with
\[
(F_A,F_B,F_C)=(G/e,F/u,E/v),\qquad
(H_A,H_B,H_C)=(D/q_A,D/q_B,D/q_C),
\]
and \(h_A,h_B,h_C\) the three matching-derived hypotenuses.

Fix an odd prime \(p\mid D\), and write \(d=v_p(D)\).

## 3. Theorem (M-157)

Exactly one of the following cases occurs.

### (I) Singleton body-diagonal support

If \(p\) has physical support \(\{D\}\), then the normalized matching-leg valuations form the \(D\)-star: the three legs incident to \(D\) have valuation \(d\), and the other three have valuation zero. The nine-hypotenuse valuation vector is
\[
\boxed{(0,0,0,d,d,d,0,0,0).}
\]
Thus exactly three primitive hypotenuses are divisible by \(p\), namely the three body hypotenuses, all to exponent \(d\).

### (II) Diagonal-atom support

Otherwise \(p\) lies on a unique diagonal atom \(XD\), with \(X\in\{A,B,C\}\). Put \(x=v_p(X)\). The support-parity theorem gives \(x+d\) odd, hence \(x\ne d\). The six normalized matching-leg valuations are supported on the star at the larger of \(X,D\). On the physical edge \(XD\), the normalized leg has valuation \(x+d\); on the other two edges incident to the leading endpoint, the normalized legs each have valuation \(|x-d|\); all other normalized legs are \(p\)-units.

The nine-hypotenuse vector has exactly four potentially nonzero entries:
\[
\boxed{
v_p(F_X)=\min(x,d),\quad
v_p(H_X)=\max(d-x,0),\quad
v_p(H_Y)=v_p(H_Z)=d,
}
\tag{1}
\]
where \(\{X,Y,Z\}=\{A,B,C\}\); all other face and matching-derived hypotenuses are \(p\)-units.

Equivalently, the two possible orientations are:

| Valuation leader | Matching-leg star | Nonzero nine-hypotenuse valuations | Occupancy |
|---|---|---|---:|
| \(X\), so \(x>d\) | \(X\)-centered | \(F_X=d,\ H_Y=H_Z=d\) | 3 |
| \(D\), so \(d>x\) | \(D\)-centered | \(F_X=x,\ H_X=d-x,\ H_Y=H_Z=d\) | 4 |

In both orientations the sum of the nine hypotenuse valuations is \(3d\), as in M-121/M-139.

### Decoder formulation

For a diagonal-atom prime, let \(s\) be the valuation of the normalized matching leg on the physical atom \(XD\), and let \(g\) be either of the two equal positive valuations on the other edges of the leading star. Then
\[
s=x+d,\qquad g=|x-d|,
\]
so the unordered endpoint valuations are recovered by
\[
\boxed{\{x,d\}=\left\{\frac{s+g}{2},\frac{s-g}{2}\right\}.}
\]
The center of the star tells which endpoint is the larger one. The atom label \(XD\) tells which face hypotenuse and which own body hypotenuse are involved. Thus the weighted K4 star plus the physical atom label recovers (1) without a separate valuation comparison.

## 4. Proof

The singleton case is the singleton-\(D\) specialization of the exact normalized-leg formulas in M-83 and of the singleton-\(D\) case of M-121/M-139.

Now suppose the support is \(XD\), and write the endpoint valuations as \(x,d>0\). Pairwise coprimality of the six physical atoms means that no other edge or diagonal coordinate is divisible by \(p\). The exact normalized matching-leg formulas in M-83 give the three positive valuations
\[
x+d,\quad |x-d|,\quad |x-d|,
\]
on the physical atom edge and the two other edges incident to the larger endpoint. This proves the star assertion and the recovery formula.

For the nine hypotenuses, M-121's diagonal-prime conservation law (or the explicit M-139 \(D\)-side profile) gives
\[
v_p(F_X)=\min(x,d),\quad
v_p(H_X)=\max(d-x,0),\quad
v_p(H_Y)=v_p(H_Z)=d,
\]
and all other entries zero. The strict inequality \(x\ne d\) follows because \(x+d\) is odd. If \(x>d\), the star center is \(X\), \(F_X\) and \(H_Y,H_Z\) have valuation \(d\), and \(H_X\) is a unit. If \(d>x\), the star center is \(D\), and all four displayed entries are positive. Their valuation sum is
\[
\min(x,d)+\max(d-x,0)+d+d=3d.
\]
This proves every assertion. \(\square\)

## 5. The false-positive trap

A tempting but false simplification is: “a \(D\)-centered matching star means four hypotenuses are divisible by \(p\).” Singleton-\(D\) support is a counterexample to that inference: it also gives the \(D\)-star, but only the three body hypotenuses are divisible.

The correct decoder must retain the physical support type:
- \(D\)-star plus singleton support \(\{D\}\): occupancy \(3\);
- \(D\)-star plus diagonal atom \(XD\): necessarily \(d>x\), occupancy \(4\);
- \(X\)-star plus diagonal atom \(XD\): necessarily \(x>d\), occupancy \(3\).

Thus the star center alone is insufficient; the star center together with the six-atom support label is complete.

## 6. Literature review

The searched question was specifically whether prior work relates the valuation-leader star of the three normalized matching triangles to the prime-by-prime support/valuation vector across all nine primitive face/body/matching hypotenuses.

The inspected literature supplies neighboring results:
- Korec's *Lower bounds for perfect rational cuboids* studies common-hypotenuse prime restrictions and the factorization of the body diagonal, but the inspected theorem statements do not give this normalized-matching-star/nine-hypotenuse decoder.
- Colman's *A Perfect Cuboid in Gaussian Integers* gives a Gaussian-integer parametrization, but not this incidence crosswalk.
- Plick's *A New Constraint on Perfect Cuboids* gives modular divisibility constraints on the seven physical segment lengths, not the nine primitive derived hypotenuses or the weighted matching-leg star.
- The recent AMRAL body-diagonal factorization study treats prime support and common-hypotenuse factorization of \(D\), but the inspected abstract and theorem summary do not state the three-matching-triangle star decoder.
- Standard references such as MathWorld record the seven physical lengths and four defining Pythagorean equations, not the nine normalized derived triangles.

No equivalent statement was located in this targeted search. This is a negative search result, not proof of priority; an exhaustive MathSciNet/zbMATH, dissertation, and multilingual search has not been done.

References:
- Korec (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Colman (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Plick (2017): https://math.colgate.edu/~integers/r3/r3.pdf
- AMRAL body-diagonal factorization (2026): https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- Standard perfect-cuboid equations: https://mathworld.wolfram.com/PerfectCuboid.html

## 7. Dependencies and scope

- M-83: VALUATION_LEADER_STAR_THEOREM_2026-12-10.md and its weighted refinement WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md.
- M-121: NINE_TRIANGLE_CUBIC_HYPOTENUSE_LAW_2026-12-11.md.
- M-139: NINE_TRIANGLE_VALUATION_TRICHOTOMY_AND_CUBE_LCM_THEOREM_2026-12-11.md.
- M-49 / six-atom support theorem: FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md.

M-157 is an exact prime-local interface theorem. It does not prove E1, force \(T\) to be a square, construct a perfect cuboid, or prove nonexistence.
