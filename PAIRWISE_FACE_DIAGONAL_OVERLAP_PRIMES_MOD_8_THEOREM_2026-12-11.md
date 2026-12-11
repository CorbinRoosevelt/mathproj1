# Pairwise face-diagonal overlap primes are 1 modulo 8

**Date:** 2026-12-11  
**Claim:** M-133  
**Status:** exact hand-proved theorem for every hypothetical primitive perfect cuboid with integral body diagonal. It gives a sharper prime restriction on the three pairwise overlap factors in the matching/face gcd matrix. It does not eliminate the matching/face singular case.

## 1. Setup

Use M-124 notation:
\[
x_E=\frac{E}{vq_C},\qquad
x_F=\frac{F}{uq_B},\qquad
x_G=\frac{G}{eq_A},
\]
\[
r_{EF}=\gcd(x_E,x_F),\quad
r_{EG}=\gcd(x_E,x_G),\quad
r_{FG}=\gcd(x_F,x_G),
\]
and
\[
\epsilon_E=\frac{x_E}{r_{EF}r_{EG}},\quad
\epsilon_F=\frac{x_F}{r_{EF}r_{FG}},\quad
\epsilon_G=\frac{x_G}{r_{EG}r_{FG}}.
\]
The M-124 theorem gives
\[
\gcd(x_E,x_F,x_G)=1
\]
and pairwise coprimality of \(r_{EF},r_{EG},r_{FG}\). The physical face-diagonal identities are
\[
2A^2=E^2+F^2-G^2,\quad
2B^2=E^2+G^2-F^2,\quad
2C^2=F^2+G^2-E^2.
\tag{1}
\]

## 2. Theorem (M-133)

Every prime divisor of each of the three pairwise overlap factors is congruent to \(1\pmod8\):
\[
\boxed{
p\mid r_{EF}r_{EG}r_{FG}
\quad\Longrightarrow\quad p\equiv1\pmod8.
}
\tag{2}
\]
Consequently,
\[
\boxed{r_{EF}\equiv r_{EG}\equiv r_{FG}\equiv1\pmod8.}
\tag{3}
\]

More specifically, if any one residual coordinate equals \(1\), then the corresponding normalized face-diagonal quotient is \(1\pmod8\):
\[
\boxed{
\epsilon_E=1\Rightarrow x_E\equiv1\pmod8,\quad
\epsilon_F=1\Rightarrow x_F\equiv1\pmod8,\quad
\epsilon_G=1\Rightarrow x_G\equiv1\pmod8.
}
\tag{4}
\]
Thus in the remaining M-132 singular case, where at least two of the \(\epsilon\)'s equal \(1\), at least two of \(x_E,x_F,x_G\) are \(1\pmod8\). In addition, the physical 2-adic parity pattern gives \(x_E\equiv x_F\pmod8\) for every primitive perfect cuboid. Consequently, if a singular pair includes \(\epsilon_G=1\), then all three \(x\)-coordinates are \(1\pmod8\); if the singular pair is \(\epsilon_E=\epsilon_F=1\), then \(x_E,x_F\equiv1\pmod8\), with no conclusion here on \(x_G\).

## 3. Proof

First consider a prime \(p\mid r_{EF}\). Then \(p\mid x_E\) and \(p\mid x_F\), hence \(p\mid E,F\). The prime is odd because the \(x\)-coordinates are odd: their pairwise products are the primitive matching-triangle hypotenuses \(h_A=x_Ex_F\), \(h_B=x_Ex_G\), and \(h_C=x_Fx_G\), all of which are odd.

We claim \(p\nmid G\). If \(p\mid G\) as well, then all three identities (1) imply \(p\mid A,B,C\), contradicting \(\gcd(A,B,C)=1\). Thus \(G\) is nonzero modulo \(p\).

Reducing the first two identities in (1) modulo \(p\) gives
\[
2A^2\equiv-G^2\pmod p,\qquad
2B^2\equiv G^2\pmod p.
\]
Since \(p\nmid G\), both \(2\) and \(-2\) are quadratic residues modulo \(p\):
\[
\left(\frac2p\right)=1,\qquad
\left(\frac{-2}p\right)=1.
\]
The standard supplementary laws for the Legendre symbol give
\[
\left(\frac2p\right)=1
\iff p\equiv\pm1\pmod8,
\qquad
\left(\frac{-2}p\right)=1
\iff p\equiv1,3\pmod8.
\]
Their intersection is \(p\equiv1\pmod8\).

The same argument applies cyclically to \(p\mid r_{EG}\) and \(p\mid r_{FG}\): a prime dividing any two of \(x_E,x_F,x_G\) divides the corresponding two face diagonals and not the third, and the two remaining face identities force both \(2\) and \(-2\) to be quadratic residues. This proves (2). Since the three \(r\)-factors are pairwise coprime, every prime factor of each is \(1\pmod8\), proving (3).

Finally,
\[
x_E=r_{EF}r_{EG}\epsilon_E,\quad
x_F=r_{EF}r_{FG}\epsilon_F,\quad
x_G=r_{EG}r_{FG}\epsilon_G.
\]
If \(\epsilon_E=1\), then (3) gives \(x_E\equiv1\pmod8\); the other two implications are identical. If the matching/face residual core is singular, M-126 says at least two \(\epsilon\)'s equal \(1\), so at least two corresponding \(x\)-coordinates are \(1\pmod8\). \(\square\)


## 3A. A parity crosslink between the two odd face quotients

There is a second physical congruence, independent of the prime-divisor argument:
\[
\boxed{x_E\equiv x_F\pmod8.}\tag{5}
\]
To see this, relabel the edges so that \(A\) is odd and \(B,C\) are even. In a primitive perfect cuboid, \(B,C\) are both divisible by \(4\), while \(u,v,q_A,q_B,q_C\) are odd. Put \(b=v_2(B)\), \(c=v_2(C)\), so \(b,c\ge2\). Since
\[
K_B=veq_Aq_C,\qquad K_C=ueq_Aq_B,
\]
we have
\[
v_2(K_B)=v_2(K_C)=\min(b,c).
\]
The two legs of \(T_B\) have 2-adic valuations \(b-\min(b,c)\) and \(c-\min(b,c)\); the two legs of \(T_C\) have the same two valuations in reverse order. Both are primitive Pythagorean triangles, so \(|b-c|\ge2\), and their even legs have the same 2-adic valuation.

For a primitive Pythagorean triangle, the odd hypotenuse is \(5\pmod8\) when the even leg has 2-adic valuation exactly \(2\), and is \(1\pmod8\) when that valuation is at least \(3\). Therefore
\[
h_B\equiv h_C\pmod8.
\]
Using \(h_B=x_Ex_G\), \(h_C=x_Fx_G\), and the oddness of \(x_G\), we obtain (5).

Combining (5) with (4) refines the singular alternatives:
- if \(\epsilon_E=\epsilon_G=1\), or \(\epsilon_F=\epsilon_G=1\), then \(x_E\equiv x_F\equiv x_G\equiv1\pmod8\);
- if \(\epsilon_E=\epsilon_F=1\), then \(x_E\equiv x_F\equiv1\pmod8\), while this argument leaves \(x_G\) unrestricted modulo \(8\).

This still does not rule out any of the singular cases.

## 4. Relevance to the M-132 singular case

M-132 leaves open the case in which at least two of \(\epsilon_E,\epsilon_F,\epsilon_G\) equal \(1\). M-133 adds a concrete physical congruence to that exact degeneracy:

- every prime shared by two normalized face diagonals is \(1\pmod8\), not merely \(1\pmod4\);
- each unit-\(\epsilon\) coordinate is therefore \(1\pmod8\);
- in every singular matching/face core, at least two normalized face-diagonal quotients are \(1\pmod8\).

For example, if \(\epsilon_E=\epsilon_F=1\), then
\[
x_E=r_{EF}r_{EG}\equiv1\pmod8,\qquad
x_F=r_{EF}r_{FG}\equiv1\pmod8.
\]
This is a necessary condition, not a contradiction. The primitive face hypotenuses are \(E/v=q_Cx_E\), \(F/u=q_Bx_F\), and multiplication by \(q_B,q_C\) can still give either permitted odd hypotenuse class modulo \(8\). No exclusion of the singular core follows from this congruence alone.

## 5. Scope and literature boundary

The result is unconditional within the primitive integral-body-diagonal cuboid hypotheses; it does not use the all-odd Kummer-\(T\) branch or E1. The proof is elementary quadratic reciprocity applied to the three face-diagonal identities.

Targeted searches did not locate the exact statement that a prime dividing two face diagonals of a primitive perfect cuboid must be \(1\pmod8\). The standard literature records the primitive Pythagorean hypotenuse restriction \(p\equiv1\pmod4\) and many modular restrictions on cuboid segments; those are background, not the same pairwise-face-overlap assertion. This is a candidate new local lemma relative to the inspected sources, not an absolute priority claim. The perfect-cuboid problem remains open.

Relevant background:
- Roberts, *Some constraints on the existence of a perfect cuboid* (2010): https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Plick, *A New Constraint on Perfect Cuboids* (2017): https://math.colgate.edu/~integers/r3/r3.pdf
- Korec, *Lower bounds for perfect rational cuboids* (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf

## 6. Dependencies

- M-124: pairwise-coprime overlap factors and the exact matching/face gcd matrix.
- M-126: the matching/face singularity criterion.
- The three physical face-diagonal identities (1).

This theorem does not prove E1, force \(T\) to be a square, eliminate the all-odd \(T\)-branch, or prove perfect-cuboid nonexistence.
