# M-161 — six-leg / nine-hypotenuse product squareclass bridge

**Date:** 2026-12-11  
**Status:** exact hand-proved cross-theorem identity, obtained by combining the branch-independent matching-leg product with the nine-hypotenuse cube-LCM law. It identifies the precise residual squareclass but does not determine whether that class is trivial for a hypothetical perfect cuboid.

## 1. The pattern noticed across the main branch

A scan across the early physical/K4 results and the later nine-triangle network reveals two unusually rigid product laws:

- **M-112:** the product of the six normalized matching-triangle legs has the forced divisibility \(N_1^3N_2^5\mid\mathcal L_6\), where singleton-support primes contribute at least exponent three and physical-atom primes at least exponent five.
- **M-139:** the product of the nine primitive face-, body-, and matching-derived hypotenuses is exactly the cube of their LCM, namely \((DZ)^3\).

These are not the same family of objects. The cross-network question is:

> **Question.** Does the six-leg product have the same squareclass as the nine-hypotenuse product, or does their quotient retain a physical invariant from the four vertices and six gcd atoms?

The answer is an exact quotient formula. Its squareclass is \([ABC\,P\,EFG]\), with \(P\) the product of the six physical gcd atoms. Thus the two product laws do not by themselves synchronize to a square; the residual physical squareclass is the exact obstruction to that simplification.

## 2. Definitions

Let
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\]
and
\[
P=uveq_Aq_Bq_C.
\]
The three matching-triangle normalizers are
\[
K_A=uvq_Bq_C,\quad K_B=veq_Aq_C,\quad K_C=ueq_Aq_B.
\]
Write the six normalized matching legs as
\[
L_{AD}=AD/K_A,\quad L_{BC}=BC/K_A,\quad
L_{BD}=BD/K_B,\quad L_{AC}=AC/K_B,
\]
\[
L_{CD}=CD/K_C,\quad L_{AB}=AB/K_C,
\]
and put
\[
\mathcal L_6=L_{AD}L_{BC}L_{BD}L_{AC}L_{CD}L_{AB}.
\]

Let \(\mathcal H_9\) be the nine primitive face-, body-, and matching-derived hypotenuses of M-139. That theorem gives
\[
\prod_{K\in\mathcal H_9}K=(DZ)^3,\qquad Z=\frac{EFG}{P}.
\]

## 3. Theorem (M-161)

For every hypothetical primitive positive perfect cuboid with integral body diagonal,
\[
\boxed{
\mathcal L_6=\frac{(ABCD)^3}{P^4},
\qquad
\prod_{K\in\mathcal H_9}K=\frac{(DEFG)^3}{P^3}.
}
\tag{1}
\]
Consequently,
\[
\boxed{
\frac{\mathcal L_6}{\displaystyle\prod_{K\in\mathcal H_9}K}
=\frac{(ABC)^3P^{-1}}{(EFG)^3}.
}
\tag{2}
\]
In the rational squareclass group,
\[
\boxed{
\left[\frac{\mathcal L_6}{\displaystyle\prod_{K\in\mathcal H_9}K}\right]
=[ABC\,P\,EFG]
\quad\text{in }\mathbb Q_{>0}^{*}/\mathbb Q_{>0}^{*2}.
}
\tag{3}
\]
In particular, the two products have the same squareclass if and only if \(ABC\,P\,EFG\) is a rational square.

### Proof

First,
\[
K_AK_BK_C
=(uvq_Bq_C)(veq_Aq_C)(ueq_Aq_B)
=(uveq_Aq_Bq_C)^2=P^2.
\]
The six numerators in \(\mathcal L_6\) multiply to
\[
(AD)(BC)(BD)(AC)(CD)(AB)=(ABCD)^3.
\]
The six denominators multiply to \((K_AK_BK_C)^2=P^4\). This proves the first identity in (1).

For the second, M-139 gives the nine-hypotenuse product \((DZ)^3\), while the normalized face/matching coordinates give \(Z=EFG/P\). Thus
\[
(DZ)^3=\left(\frac{DEFG}{P}\right)^3.
\]
Dividing the two identities proves (2). Since odd powers preserve squareclasses and inversion has no effect in a group of exponent two,
\[
\left[\frac{(ABC)^3}{P(EFG)^3}\right]
=[ABC]\,[P]^{-1}\,[EFG]^{-1}
=[ABC\,P\,EFG].
\]
This proves (3). QED.

### 4.1 Reduction of the residual class after removing the ordinary edge gcds

The expression in (3) admits a further cancellation which is important for the forced-squareclass question. Write
\[
A=uv a,\qquad B=ve b,\qquad C=ue c,
\]
where \(a=A/(uv), b=B/(ve), c=C/(ue)\) are positive integers, and retain M-139's \(EFG=PZ\). Then
\[
ABC=(uve)^2abc,\qquad EFG=PZ.
\]
Consequently
\[
ABC\,P\,EFG=(uve)^2P^2\,abcZ,
\]
so the M-161 residual class is exactly
\[
\boxed{[ABC\,P\,EFG]=[abcZ].}
\]
Thus the six-atom class \([P]\) cancels completely in the target after the edge gcd decomposition. In particular, M-160's theorem that \(P\) has nontrivial odd squarefree part does **not** decide M-161's forced-squareclass question. The remaining question is whether the full perfect-cuboid equations force \(abcZ\) to be a square, force another fixed squareclass, or permit variation. The inspected theorem network supplies no such determination: M-15's related \(ABC\cdot Z\) integrality/square-factor statements are branch-conditional and do not prove a universal squareclass for \(abcZ\). No counterexample cuboid is known, so this is not evidence that the class varies.
Moreover, the factors \(a,b,c\) cannot simply be declared coprime to \(Z\): M-153 exhibits an ordinary-edge/normalized-face-hypotenuse overlap in an Euler brick, and M-154 shows that the two relevant square conditions are locally compatible at such a balanced prime. Those results do not construct a perfect cuboid or prove the overlap occurs in one, but they rule out treating coprimality as an automatic local consequence.

### 4.2 The residual class has a restricted prime support

M-116 and M-139 give \(Z=EFG/P=x_Ex_Fx_G\), with \(\gcd(D,Z)=1\). Each \(x_E,x_F,x_G\) divides a primitive Pythagorean hypotenuse (for example, \(x_E\mid h_A=x_Ex_F\)); each prime dividing \(D\) divides at least one primitive body hypotenuse \(H_X=D/q_X\), since the three pairwise-coprime \(q_X\) cannot all contain the same prime. Every odd prime dividing a primitive Pythagorean hypotenuse is \(1\bmod4\). Therefore
\[
D,Z\text{ are odd, and every prime divisor of }DZ\text{ is }1\pmod4.
\]
Since \(N=\operatorname{sf}(ABCD/2)\), the identity \([ABCD]=[2N]\) and M-139's nine-hypotenuse product give the useful exact form
\[
\boxed{[\mathcal L_6/\prod\mathcal H_9]=[2NDZ].}
\]
It follows that the odd primes congruent to \(3\bmod4\) in the residual squareclass are **exactly** the primes congruent to \(3\bmod4\) occurring in \(N\). The 2-adic component is the class of \(2N\), since \(DZ\) is odd. Thus a necessary condition for the two products to have the same squareclass is that \(N\) be even and have no prime factor congruent to \(3\bmod4\); in addition, the \(1\bmod4\) valuations of \(DZ\) must match those of \(N\) modulo two. These are necessary conditions only, not a proof that the class is or is not fixed.

The last condition is genuinely stronger than a simple parity observation: M-139 says \(DZ\) is the LCM of the nine primitive hypotenuses, while M-118/M-117 resolve its body-side content and M-124 its matching-side content. No theorem inspected so far identifies its full \(1\bmod4\) squarefree kernel with that of \(N\).

### 4.3 Exact criterion for equality of the two squareclasses

The preceding support facts give a necessary-and-sufficient criterion, not merely the necessary conditions stated above. Recall
\[
N=\operatorname{sf}(ABCD/2),\qquad
\left[\frac{\mathcal L_6}{\prod\mathcal H_9}\right]=[2NDZ].
\]
We have
\[
D,Z\text{ odd},\quad \gcd(D,Z)=\gcd(N,Z)=1,
\]
and every prime divisor of \(DZ\) is congruent to \(1\pmod4\). Therefore
\[
[2NDZ]=1
\quad\Longleftrightarrow\quad
\boxed{Z\text{ is a square},\quad N\text{ is even},\quad
\operatorname{sf}(D)=N/2.}
\tag{4}
\]

Indeed, because \(Z\) is coprime to \(ND\), triviality of \([2NDZ]\) forces every prime valuation of \(Z\) to be even, so \(Z\) is a square. The remaining condition is \([D]=[2N]\). Since \(D\) is odd and \(N\) is squarefree, this is equivalent to \(N\) being even and the odd squarefree kernel of \(D\) being exactly \(N/2\). The converse follows by substitution. This proves (4).

There is an immediate 2-adic necessary condition. In a primitive cuboid exactly one edge is even: all three odd would make a face-diagonal square congruent to \(2\pmod4\), and two even edges would contradict \(\gcd(A,B,C)=1\). Let \(k\ge1\) be the 2-adic valuation of that even edge. Since \(D,Z\) are odd,
\[
v_2(2NDZ)=1+v_2(N)
=\begin{cases}1,&k\text{ odd},\\2,&k\text{ even}.\end{cases}
\]
Here \(v_2(N)=1\) precisely when \(k-1=v_2(ABC/2)\) is odd. Thus triviality of the residual squareclass requires \(k\) even; in particular, the even edge cannot have valuation one. This is only a necessary condition: it does not establish that \(Z\) is square or that \(\operatorname{sf}(D)=N/2\).

Thus equality of the two product squareclasses is an exceptionally rigid joint condition on the matching square-root \(Z\) and the body diagonal \(D\), relative to the physical squarefree kernel \(N\). The theorem network currently proves the coprimality and prime-support hypotheses used in this equivalence, but does not prove or disprove the three conditions in (4) for every hypothetical perfect cuboid. In particular, the equivalence is not a proof that the residual class is nontrivial.

## 4. Interpretation and exact boundary

The residual class is \([ABC\,P\,EFG]\). The face-diagonal factor is essential: it comes from the denominator \((EFG)^3\) in (2). It must not be dropped when passing to squareclasses.

The two product laws therefore have a real common structure—both are exact global products controlled primewise—but they do not currently imply a common squareclass. The exact comparison reduces that question to whether
\[
ABC\,P\,EFG
\]
is a square in \(\mathbb Q\) under the full perfect-cuboid hypotheses. No theorem in the inspected main-branch corpus settles this.

There is also no contradiction with M-112. M-112 controls the exponents in \(\mathcal L_6\) at primes of the odd squarefree physical support; M-139 controls the total exponent in the distinct nine-hypotenuse family. Equation (3) is the cross-family residue left after those two product identities are combined.

**Logical status:** hand-proved exact identity. The question of whether its residual squareclass is always nontrivial, always trivial, or varies across hypothetical cuboids remains open. No hypothetical cuboid or counterexample is constructed.

## 5. Literature check

The targeted search looked for the exact cross-product comparison, or an equivalent theorem combining normalized matching-leg products with products of primitive face/body/matching hypotenuses.

Inspected adjacent literature:

- Plick, *A New Constraint on Perfect Cuboids*, *Integers* 17 (2017), A3. It proves divisibility conditions for the seven physical segment lengths, including a product-divisibility corollary, but does not define the six normalized matching legs or the nine-element primitive-hypotenuse network. https://math.colgate.edu/~integers/r3/r3.pdf
- Roberts, *Some constraints on the existence of a perfect cuboid* (2010). It gives prime-factor restrictions on the space diagonal and modular constraints, but the inspected paper does not state this cross-network product identity. https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Leech, *A Remark on Rational Cuboids*, *Canadian Mathematical Bulletin* 24 (1981), 377–378. It studies rational-cuboid constructions and simultaneous quadratic conditions, not the six-leg/nine-hypotenuse product quotient. https://doi.org/10.4153/CMB-1981-058-1
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992). It develops Gaussian-integer cuboid parametrizations, but the inspected text does not contain this normalized product comparison. https://www.fq.math.ca/Scanned/32-3/colman.pdf
- The recent AMRAL common-hypotenuse search reports a bounded exclusion through body diagonal \(10^{12}\); it is computational and does not supply the all-scale product identity. https://amral.evemisslab.com/en/perfect-cuboid/papers/search-to-1e12/

**Literature conclusion:** no equivalent formula was found in these inspected sources. The component facts are repository theorems M-112 and M-139 plus direct multiplication. The candidate-new item is only the cross-network quotient identity (2)–(3), not a new theorem about Pythagorean triples or a nonexistence result. This is a targeted literature assessment, not an absolute priority claim.

## 6. Main-branch crosswalk

This observation joins results from separated stages of the branch:

- **M-75–M-86:** physical six-atom support and weighted K4 valuation-leader star;
- **M-107/M-112/M-114:** odd total valuation, the stronger \(N_1^3N_2^5\) divisibility of the six-leg product, and the four-star decoder;
- **M-116–M-124:** primitive hypotenuse normalization and matching/body product identities;
- **M-139:** complete \(3/4/5\) occupancy trichotomy and the nine-hypotenuse cube-LCM law;
- **M-159/M-160:** later area/hypotenuse energy and its synchronization with the early quarter-character squareclass.

The M-161 quotient is not already contained in M-159/M-160: it compares the six matching legs directly with the full nine-hypotenuse product, and it leaves the explicit residual class \(ABC\,P\,EFG\).

## 7. Scope

M-161 is conditional on a hypothetical primitive perfect cuboid with integral body diagonal, as are M-112 and M-139. It does not prove E1, determine the residual class, eliminate any support stratum, or prove perfect-cuboid nonexistence.
