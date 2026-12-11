# Cross-theorem audit: the nine-area common content is invisible to all nine hypotenuses

**Date:** 2026-12-11  
**Type:** cross-family scan across M-75/M-142 and M-116/M-121/M-139/M-140/M-171.  
**Status:** exact hand-proved coprimality consequence. No new M-number, no E1 proof, and no perfect-cuboid nonexistence result.

## 1. Question exposed by the scan

M-142 identifies the exact common content \(\Gamma\) of all nine primitive triangle areas. Independently, M-121/M-139 describe the nine primitive triangle hypotenuses through the disjoint prime sources \(D\) and \(Z\), while M-171 corrects the 81 area–hypotenuse gcd energy for balanced ordinary-atom primes.

This suggests a cross-network question:

> **Can a prime dividing the common content of all nine primitive areas also divide any of the nine primitive hypotenuses? Equivalently, is the area-network common content visible at all in the hypotenuse network?**

**Answer: no.**
\[
\boxed{\gcd\!\left(\Gamma,\prod_{H\in\mathcal H_9}H\right)=1,\qquad
\gcd(\Gamma,DZ)=1.}
\]
In particular, \(\Gamma\) is coprime to every individual face-, body-, and matching-derived primitive hypotenuse, and to every pairwise gcd-energy factor formed from those hypotenuses.

## 2. Definitions and proof

Use M-142's
\[
\Gamma=\frac12
\gcd\!\left(u,\frac{AC}{u^2}\right)
\gcd\!\left(v,\frac{AB}{v^2}\right)
\gcd\!\left(e,\frac{BC}{e^2}\right),
\]
where \(u=\gcd(A,C),v=\gcd(A,B),e=\gcd(B,C)\), and its nine primitive areas. Let
\[
x_E=\frac{E}{vq_C},\quad x_F=\frac{F}{uq_B},\quad
x_G=\frac{G}{eq_A},\quad Z=x_Ex_Fx_G,
\]
and let \(\mathcal H_9\) be the nine primitive hypotenuses from M-121/M-139:
\[
(G/e,F/u,E/v,\ D/q_A,D/q_B,D/q_C,\ x_Ex_F,x_Ex_G,x_Fx_G).
\]

Because the physical atoms \(u,v,e,q_A,q_B,q_C\) are pairwise coprime, an odd prime \(p\mid\Gamma\) belongs to exactly one ordinary atom. By symmetry take \(p\mid v\), and write
\[
r=v_p(A),\quad s=v_p(B),\quad h=\min(r,s),\quad
\delta=|r-s|.
\]
M-142's exact area-content valuation is
\[
v_p(\Gamma)=\min(h,\delta)>0.
\]
Thus \(r\ne s\). Since \(p\mid A,B\) but \(p\nmid C\), the equations
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2
\]
give
\[
v_p(E)=h,\qquad p\nmid FGD.
\]
Also \(p\nmid q_A,q_B,q_C\), so \(v_p(x_E)=v_p(E/v)=h-h=0\), and \(x_F,x_G\) are p-units. Consequently all nine entries of \(\mathcal H_9\) are p-units: the three face hypotenuses are p-units, the three body hypotenuses divide the p-unit \(D\), and the matching hypotenuses are products of p-unit x-coordinates.

For \(p=2\), every primitive Pythagorean hypotenuse is odd, so no factor of \(\mathcal H_9\) is divisible by 2. These cases exhaust the prime divisors of \(\Gamma\), proving both boxed coprimalities. The second follows also from the first and the M-139 identity \(\prod\mathcal H_9=(DZ)^3\).

## 3. Why the balanced-prime correction does not interfere

M-171's balanced overlap primes satisfy, for example, \(p\mid v\) and \(p\mid x_E\). In the primitive face triangle \((A/v,B/v,E/v)\), this forces
\[
v_p(A)=v_p(B)=v_p(v),
\]
so \(\delta=0\) and therefore \(p\nmid\Gamma\). Thus the two phenomena occupy disjoint prime strata:

- \(p\mid\Gamma\): ordinary-atom endpoints have unequal valuations; the corresponding normalized face hypotenuse is a p-unit, and all nine hypotenuses are p-units.
- \(p\mid\mathcal B\) in M-171: the ordinary-atom endpoints are balanced; the corresponding normalized face hypotenuse is divisible by p, but the common area content has p-valuation zero.

Hence
\[
\boxed{\gcd(\Gamma,\mathcal B)=1}
\]
as well. This is the clean separation behind the area-content and cross-energy descriptions: the common area content never appears in the hypotenuse network, while the balanced correction appears only where the common area content vanishes.

## 4. Literature check

The targeted search looked for a perfect-cuboid statement identifying the common gcd of all nine primitive triangle areas and its coprimality with all nine primitive hypotenuses. It located adjacent but not equivalent results:

- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), proves restrictions on the seven physical lengths and that every prime factor of the primitive body diagonal is \(1\bmod4\); it does not form the nine primitive triangle area/hypotenuse networks or state this common-content coprimality. Primary source: https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf.
- Leech, *A Remark on Rational Cuboids* (1981), studies simultaneous Pythagorean conditions and rational-cuboid constructions, not the nine-triangle common area content. https://doi.org/10.4153/CMB-1981-058-1.
- The AMRAL common-hypotenuse programme studies prime support and Gaussian representations of the body diagonal, but the inspected body-diagonal results do not state the \(\Gamma\)-versus-nine-hypotenuse coprimality. https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/.

No equivalent statement was located in this targeted search. This is a negative result relative to the inspected corpus, not an exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority search. The proof uses elementary valuation facts and the existing M-142/M-139 structures; the candidate contribution is the exact cross-network separation, not a new primitive-triple fact.

## 5. Disposition and limits

- **Proved:** \(\gcd(\Gamma,\prod\mathcal H_9)=\gcd(\Gamma,DZ)=\gcd(\Gamma,\mathcal B)=1\).
- **Interpretation:** area common content is supported on unequal-valuation ordinary atoms; hypotenuse-visible balanced ordinary primes have zero area common-content valuation.
- **Not claimed:** a new M-theorem, a new E1 restriction, a contradiction, or nonexistence.
- **Dependencies:** M-75, M-116, M-121/M-139, M-142, M-171.
