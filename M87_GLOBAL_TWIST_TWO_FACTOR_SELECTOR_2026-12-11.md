# M-87 local half-angle signs admit a global two-factor selector

**Date:** 2026-12-11  
**Type:** exact global arithmetic consequence of M-87's normalized ratios.  
**Scope:** odd primes \(p\mid q_A\) with \(p\mid N_T\) in the all-odd rank-two Kummer-\(T\) branch of M-87.  
**Status:** proved. This constrains the local twists across primes by two fixed coprime (away from 2) integer factors. It does not produce a single quadratic character, prove E1, or obstruct a perfect cuboid.

## 1. Question

M-87 defines a local sign \(\tau_p\) by two equal normalized \(p\)-adic ratios:
\[
\tau_p=\overline{\frac{ED}{EG+AC}}
      =\overline{\frac{FD}{FG+AB}}\in\{+1,-1\}.
\tag{1}
\]
The bars mean that the common \(p\)-adic valuation of numerator and denominator is first cancelled. Is this family of local signs unconstrained prime-by-prime, or do the actual shared-side ratios force a global organization?

The answer is: **there is a global two-factor selector.** Every M-87 prime with \(\tau_p=+1\) divides one fixed integer \(C_+\); every such prime with \(\tau_p=-1\) divides another fixed integer \(C_-\). The odd parts of \(C_+\) and \(C_-\) are coprime.

## 2. The two global ratios

Set the positive integers
\[
N_1=ED,\quad M_1=EG+AC,\qquad
N_2=FD,\quad M_2=FG+AB.
\]
Let
\[
g_1=\gcd(N_1,M_1),\qquad g_2=\gcd(N_2,M_2),
\]
and define the signed integers
\[
X_1=\frac{N_1-M_1}{g_1},\quad
Y_1=\frac{N_1+M_1}{g_1},
\]
\[
X_2=\frac{N_2-M_2}{g_2},\quad
Y_2=\frac{N_2+M_2}{g_2}.
\tag{2}
\]
Finally put
\[
\boxed{C_+=\gcd(X_1,X_2),\qquad C_-=\gcd(Y_1,Y_2),}
\tag{3}
\]
where gcds are nonnegative and \(\gcd(0,n)=|n|\).

These are global integers depending only on the cuboid coordinates. They do not depend on the prime \(p\).

## 3. Global selector theorem

**Theorem.** For every odd prime \(p\) in M-87's stated scope,
\[
\boxed{
\tau_p=+1\iff p\mid C_+,\qquad
\tau_p=-1\iff p\mid C_-.
}
\tag{4}
\]
In particular, the two sign classes are disjoint:
\[
\boxed{\gcd(C_+,C_-)\mid2.}
\tag{5}
\]
Thus every odd (q_A)-prime covered by M-87 is contained in the odd prime support of (C_+C_-), with the sign read off by which factor contains the prime. No conclusion is asserted here for (q_A)-primes outside M-87's Kummer-(T) scope.

**Proof.** Fix an M-87 prime \(p\). Equation (1) says that both ratios are \(p\)-adic units after cancellation and that their residues equal the same sign \(\tau_p\). In particular,
\[
v_p(N_j)=v_p(M_j)\quad(j=1,2).
\]
Since \(g_j\) is the ordinary integer gcd, division by \(g_j\) removes exactly this common \(p\)-valuation. Hence \(X_j,Y_j\) are the difference and sum of two \(p\)-adic units whose quotient has residue \(\tau_p\).

If \(\tau_p=+1\), then
\[
N_j/g_j\equiv M_j/g_j\pmod p,
\]
so \(p\mid X_j\) for \(j=1,2\), hence \(p\mid C_+\). Also \(p\nmid Y_j\), since its residue is twice a nonzero unit and \(p\) is odd.

If \(\tau_p=-1\), then
\[
N_j/g_j\equiv-M_j/g_j\pmod p,
\]
so \(p\mid Y_j\) for \(j=1,2\), hence \(p\mid C_-\). In this case \(p\nmid X_j\).

For disjointness, \(\gcd(N_j/g_j,M_j/g_j)=1\). Therefore
\[
\gcd(X_j,Y_j)
=\gcd\!\left(\frac{N_j-M_j}{g_j},\frac{N_j+M_j}{g_j}\right)
\mid 2.
\]
Any common odd prime divisor of \(C_+\) and \(C_-\) would divide both \(X_1\) and \(Y_1\), impossible. This proves (4) and (5). \(\square\)

Equivalently, if \(\mathcal P_A\) denotes the set of odd primes in M-87's q_A/Kummer-\(T\) scope, then
\[
\prod_{p\in\mathcal P_A}p\ \mid\ \operatorname{rad}_{\rm odd}(C_+C_-),
\]
and the two factors partition this prime set according to \(\tau_p\).

## 4. What this says about a “single global squareclass”

This is a genuine global gluing law, but it is **not** a single quadratic-character law. The primes in the scope of M-87 satisfy \(p\equiv1\pmod4\) by the split-prime theorem M-43. Thus both residues \(+1\) and \(-1\) are squares modulo \(p\); the Legendre symbol cannot distinguish the two signs. In particular, the obvious normalized ratio \(N_j/M_j\) has Legendre symbol \(+1\) in either case.

The correct global object supplied by the shared-side ratios is the *pair* \((C_+,C_-)\), not one rational squareclass. It assigns each relevant prime to one of two coprime odd supports. It does not imply that all \(\tau_p\) are equal, nor that they are values of a fixed quadratic character.

The statement is stronger than merely saying each \(\tau_p\) is the residue of a global rational number: it uses both equal M-87 ratios simultaneously and proves that the same prime must enter the same-sign factor on both sides.

## 5. Relation to the six-Gaussian generator system

The exponent generator (G) records which of \(\pi,\bar\pi\) divides each of the six primitive Gaussian integers. The shared-side equations (S) were previously left as nonlinear coordinate constraints because valuations of real and imaginary parts can involve cancellation.

The selector theorem identifies one exact global consequence of that cancellation: on q_A primes in the M-87 branch, the normalized leading-unit sign is detected by divisibility of the two fixed cross-difference or cross-sum integers in (2). It therefore supplies a concrete arithmetic constraint to append to (G),(S), without pretending that real/imaginary coordinate valuations are linear in Gaussian prime exponents.

It does not yet constrain the face-triangle orientation bits, the q_B/q_C composition selectors, or the genus-five all-six common twist. The earlier K3 matrix comparison remains a shared linear operator, not an identification of those arithmetic inputs.

## 6. Literature check and novelty boundary

The targeted literature search located the standard six Pythagorean equations for a perfect cuboid and the Gaussian-prime factorization theory for individual primitive Pythagorean triples. Wongpradit–Sangwisut (2023) develop the free-abelian Gaussian-triple structure and enumerate triples with a fixed hypotenuse; this is prior art for the individual Gaussian factors and their orientation freedom. Standard perfect-cuboid references state the six coupled Pythagorean equations. The targeted search did not locate the specific two-global-gcd selector (3) arising from M-87's two normalized shared-side ratios.

The proof itself is an elementary gcd argument once M-87's exact local identities are in hand. The repository-specific synthesis is the use of both ratios to turn the local twist into the global coprime-support pair \((C_+,C_-)\). This is a candidate-new cross-theorem consequence, not an absolute priority claim.

References:
- Wongpradit–Sangwisut, *The group of primitive Pythagorean triples over Gaussian integers* (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/
- *Perfect Cuboid*, Wolfram MathWorld (six defining Pythagorean equations): https://mathworld.wolfram.com/PerfectCuboid.html

## 7. What remains open

1. Determine whether the cuboid equations force either \(C_+=1\) or \(C_-=1\), or impose stronger valuations on these factors. No such claim is proved here.
2. Relate the prime divisors of \(C_+\) and \(C_-\) to the exact signed master-gcd channels \(d_{++},d_{+-},d_{-+}\).
3. Compare this q_A selector with the q_B/q_C conjugate/direct selectors. A common global factorization across all three diagonal atoms could be more restrictive.
4. Use the E1 square condition only after these exact gcd channels have been reconciled; the present theorem alone gives no E1 contradiction.

No new M-number is assigned. This is a proved global consequence of M-87, not a perfect-cuboid nonexistence result.
