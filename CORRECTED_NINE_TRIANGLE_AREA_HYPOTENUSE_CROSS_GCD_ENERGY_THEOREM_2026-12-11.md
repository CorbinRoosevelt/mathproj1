# M-171 — corrected nine-triangle area–hypotenuse cross-gcd energy

**Date:** 2026-12-11  
**Type:** main-branch cross-theorem scan, proof-gap repair, and exact prime-local correction.  
**Status:** hand proof from the primitive cuboid equations and the established physical-atom support facts. This corrects the global formula proposed in M-143; it does not prove a perfect cuboid exists or does not exist.

## 1. Question exposed by scanning the theorem sequence

M-139/M-140 classify the nine primitive hypotenuses and their complete gcd-energy spectrum. M-142 classifies the nine primitive areas. M-143/M-144 then combine those two networks through the 81 cross-gcds. But M-153 identified a gap in the \(Z\)-support case: a prime can divide an ordinary physical gcd atom and the corresponding normalized face hypotenuse. The simultaneous Master and space-diagonal square conditions are locally compatible at such a prime (M-154), so the missing case cannot simply be discarded by a one-prime argument.

The precise question is:

> **What is the exact contribution of a balanced ordinary-edge prime \(p\mid v,x_E\), \(p\mid u,x_F\), or \(p\mid e,x_G\) to the 81-entry area–hypotenuse gcd product? Can M-143 be repaired by a universal correction factor rather than by proving these primes impossible?**

The answer is yes: there is an explicit correction factor, determined only by the ordinary atom valuation and the corresponding normalized face-hypotenuse valuation.

## 2. Notation

Use
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\quad Q=q_Aq_Bq_C,\quad T=D/Q,
\]
and
\[
x_E=\frac{E}{vq_C},\quad x_F=\frac{F}{uq_B},\quad
x_G=\frac{G}{eq_A},\quad Z=x_Ex_Fx_G.
\]
Let \(\mathcal A_9\) be the nine primitive triangle areas and \(\mathcal H_9\) the nine primitive triangle hypotenuses, in the ordering of M-144. Define
\[
\mathscr C=\prod_{U\in\mathcal A_9}\prod_{K\in\mathcal H_9}\gcd(U,K).
\]
Retain
\[
R=\gcd(h_A,h_B,h_C),\quad \Delta=\gcd(Q,T),\quad
\Omega=\prod_{X=A,B,C}\gcd(q_X,X/q_X).
\]

Define the balanced-overlap prime set
\[
\mathcal P_{\rm bal}=
\{p:\ p\mid v x_E\}\ \cup\
\{p:\ p\mid u x_F\}\ \cup\
\{p:\ p\mid e x_G\}.
\]
In this definition the intended condition is simultaneous divisibility: \(p\mid v\) and \(p\mid x_E\), or \(p\mid u\) and \(p\mid x_F\), or \(p\mid e\) and \(p\mid x_G\). The three alternatives are disjoint because the six physical atoms are pairwise coprime. For each \(p\in\mathcal P_{\rm bal}\), let \(c_p\) be its valuation in the corresponding atom \(v,u,e\), and let \(\alpha_p\) be its valuation in the corresponding \(x_E,x_F,x_G\). Set
\[
\mathcal B=
\prod_{p\in\mathcal P_{\rm bal}}
p^{\,12\min(c_p,\alpha_p)+3\min(2c_p,\alpha_p)}.
\tag{1}
\]
The product is finite; an empty product is 1.

## 3. Theorem (M-171): corrected 81-entry identity

For every hypothetical primitive positive perfect cuboid with integral face and body diagonals,
\[
\boxed{
\mathscr C
=D^9\Omega^9\Delta^4Z^3R^4\,\mathcal B.
}
\tag{2}
\]
Consequently
\[
\boxed{
\operatorname{sf}(\mathscr C)
=\operatorname{sf}(D\Omega Z\mathcal B).
}
\tag{3}
\]
In particular, the original M-143 formula is recovered exactly when \(\mathcal B=1\), equivalently when no ordinary atom shares a prime with its corresponding normalized face hypotenuse.

The cross-network comparison with M-140 is therefore
\[
\boxed{
\left[\frac{\mathscr C}{\mathfrak G_3}\right]
=[\Omega\mathcal B]
\quad\text{in }\mathbb Q_{>0}^{*}/\mathbb Q_{>0}^{*2},
}
\tag{4}
\]
not merely \([\Omega]\) without the extra balanced-overlap factor.

## 4. Proof of the balanced-prime classification

It suffices to treat \(p\mid v\) and \(p\mid x_E\); the other two cases follow by permuting \(A,B,C\).

Write
\[
c=v_p(v)>0,\qquad \alpha=v_p(x_E)>0.
\]
Because the six physical atoms are pairwise coprime, \(p\nmid u,e,q_A,q_B,q_C\). Since \(p\mid v\mid A,B\), the fact \(p\nmid u=\gcd(A,C)\) implies \(p\nmid C\). Hence
\[
p\nmid D,\quad p\nmid F,\quad p\nmid G,
\]
by reducing \(D^2=A^2+B^2+C^2\), \(F^2=A^2+C^2\), and \(G^2=B^2+C^2\) modulo \(p\). Thus \(p\nmid x_Fx_G\), and \(p\) occurs in \(Z\) only through \(x_E\).

Moreover \(q_C\) is a \(p\)-unit, so \(p\mid x_E\) is equivalent to \(v_p(E)>c\). The divided face triple
\[
(A/v)^2+(B/v)^2=(E/v)^2
\]
is primitive. Since \(p\mid E/v\), neither leg \(A/v\) nor \(B/v\) can be divisible by \(p\): if one were, the equation would force the other to be divisible by \(p\), contradicting primitivity. Therefore
\[
v_p(A)=v_p(B)=c,\qquad v_p(E)=c+\alpha.
\tag{5}
\]
This is precisely the balanced ordinary-edge profile. The same argument proves the cyclic \(u,x_F\) and \(e,x_G\) cases.

No prime in \(\mathcal P_{\rm bal}\) divides \(D,Q,\Omega,\Delta,R\), or any of the other two \(x\)-coordinates. The only nonzero hypotenuse valuations are
\[
v_p(F_C)=v_p(h_A)=v_p(h_B)=\alpha.
\tag{6}
\]
The nine area valuations, in M-144's order
\[
(\mathcal F_{AB},\mathcal F_{AC},\mathcal F_{BC},
\mathcal B_A,\mathcal B_B,\mathcal B_C,
\mathcal M_A,\mathcal M_B,\mathcal M_C),
\]
are
\[
\boxed{(0,c,c,c,c,c+\alpha,0,0,2c).}
\tag{7}
\]
These follow directly from the area formulas in M-144 and (5).

## 5. Exact contribution to the 81 gcds

For any prime \(p\),
\[
v_p(\mathscr C)
=\sum_{U\in\mathcal A_9}\sum_{K\in\mathcal H_9}
\min\{v_p(U),v_p(K)\}.
\tag{8}
\]
For a balanced prime, (6) says that exactly three hypotenuse columns are nonzero, all with valuation \(\alpha\). Each of those columns sees the area vector (7), so its exponent is
\[
4\min(c,\alpha)+\alpha+\min(2c,\alpha).
\]
There are three such columns. Therefore
\[
\boxed{
v_p(\mathscr C)
=12\min(c,\alpha)+3\alpha+3\min(2c,\alpha).
}
\tag{9}
\]
The old M-143 right side contributes only \(3\alpha\), because \(p\mid Z\) but \(p\nmid D\Omega\Delta R\). The missing exponent is exactly
\[
12\min(c,\alpha)+3\min(2c,\alpha),
\]
which is the exponent in \(\mathcal B\).

For primes not in \(\mathcal P_{\rm bal}\), the existing M-139/M-142 support cases apply:
- \(p\mid D\): the diagonal-atom or singleton-\(D\) profile gives the M-143 contribution \(9v_p(D)+9v_p(\Omega)+4v_p(\Delta)\);
- \(p\mid Z\) but no ordinary-atom overlap: the matching-coordinate profile gives \(3v_p(Z)+4v_p(R)\);
- \(p\nmid DZ\): all nine hypotenuses are \(p\)-units, so the cross-energy is a \(p\)-unit.

The cases are disjoint because \(\gcd(D,Z)=1\), \(Q\mid D\), and the ordinary atoms are pairwise coprime. Combining these valuations with (9) proves (2). Since all exponents of \(D^9,\Delta^4,Z^3,R^4\) are congruent modulo 2 to those of \(D,Z\), respectively, and \(\Omega^9\) has the squareclass of \(\Omega\), (3) follows. Dividing by M-140's \(\mathfrak G_3=DZR^8\Delta^2\) gives (4). \(\square\)

## 6. The row/column-level correction to M-144

For \(p\mid v,x_E\), the local row-energy exponents in M-144's nine area rows are
\[
(0,\ 3m,\ 3m,\ 3m,\ 3m,\ 3\alpha,\ 0,\ 0,\ 3n),
\]
where
\[
m=\min(c,\alpha),\qquad n=\min(2c,\alpha).
\tag{10}
\]
The old M-144 formulas give only the sixth entry \(3\alpha\); the four \(3m\) entries and the ninth entry \(3n\) are the omitted row corrections.

The nine column-energy exponents, in the hypotenuse order of M-144, are
\[
(0,\ 0,\ 4m+\alpha+n,\ 0,\ 0,\ 0,\
4m+\alpha+n,\ 4m+\alpha+n,\ 0).
\tag{11}
\]
Thus the three columns \(F_C,h_A,h_B\) each need the additional factor
\[
p^{\,4\min(c,\alpha)+\min(2c,\alpha)}
\]
beyond the old displayed formula. Equations (10) and (11) are cyclically permuted for \(p\mid u,x_F\) and \(p\mid e,x_G\). Multiplying the corrected row or column factors gives (9), so the correction is consistent on both sides of the \(9\times9\) array.

This identifies exactly what must be added to M-144; it does not silently treat the old row/column formulas as globally established. The current M-144 note incorporates these vectors in §2A, and M-145 includes the induced balanced-prime normalizers in its two affected row measurements.

## 7. Squareclass of the correction and the M-153 example

Modulo squares, the exponent in (1) satisfies
\[
12\min(c,\alpha)+3\min(2c,\alpha)
\equiv \min(2c,\alpha)\pmod2.
\]
Hence
\[
\operatorname{sf}(\mathcal B)
=\prod_{\substack{p\in\mathcal P_{\rm bal}\\
\alpha_p\le 2c_p\\
\alpha_p\ {\rm odd}}}p.
\tag{12}
\]
So the balanced correction is not automatically a square. It is a genuine additional squareclass precisely when the corresponding normalized face-hypotenuse exponent \(\alpha_p\) is odd and does not exceed twice the ordinary-atom exponent.

For the Euler brick in M-153, \((A,B,C)=(85,720,132)\), \(p=5\), \(c=\alpha=1\). Formula (9) gives
\[
v_5(\mathscr C)=12+3+3=18,
\]
whereas the uncorrected M-143 expression contributes only \(3\). The missing exponent is 15, exactly as (1) predicts. This example is an Euler brick, not a perfect cuboid; it checks the local algebra but is not a counterexample to any perfect-cuboid statement.

## 8. Literature check

The targeted search asked for the exact 81-entry area–hypotenuse gcd product, a correction for a prime shared by an ordinary edge gcd and its normalized face hypotenuse, and an equivalent squareclass formula.

The inspected sources give adjacent ingredients but no such formula:
- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), proves modular and segment-divisibility constraints for the seven physical lengths; it does not give this normalized nine-triangle cross-gcd array. https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Plick, *A New Constraint on Perfect Cuboids* (2017), proves a 5-adic divisibility alternative among the seven physical segment lengths; it does not give the balanced normalized-hypotenuse overlap correction. https://math.colgate.edu/~integers/r3/r3.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), develops Gaussian parametrizations of cuboid coordinates, not the 81-entry area–hypotenuse gcd energy. https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Leech, *A Remark on Rational Cuboids* (1981), studies rational cuboid constructions and common Pythagorean structure, not this cross-network gcd product. https://www.cambridge.org/core/services/aop-cambridge-core/content/view/26C1C29173FCB3E94C343C4ED8669FB3/S0008439500063608a.pdf/div-class-title-a-remark-on-rational-cuboids-div.pdf

No equivalent published correction or squareclass statement was located in these targeted sources. This is a negative literature result relative to the inspected corpus, not an exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority search. The elementary Pythagorean valuation argument is not claimed as new; the candidate contribution is the exact balanced-profile correction to the 81-entry cross-energy and its row/column distribution.

## 9. Disposition and limits

1. The M-153 balanced overlap is not excluded by the simultaneous square conditions at a single prime; M-154 proves local solubility in its stated balanced stratum.
2. The universal 81-entry formula is now established with the explicit balanced correction factor \(\mathcal B\) in (1). No balanced prime is excluded or assumed to occur globally.
3. M-143 is the original no-balanced-overlap specialization \(\mathcal B=1\); its uncorrected formula is not universal.
4. M-144 now includes the exact balanced-prime row/column correction vectors in §2A. M-145's two affected row measurements have been normalized by their distinct balanced factors \(\mathcal B_{BC}\) and \(\mathcal B_{M_A}\).
5. No E1 proof, perfect-cuboid construction, or nonexistence result follows.

The next arithmetic question is whether the global Master-Hit and E1 conditions force the squareclass in (12) to be trivial, or whether the balanced correction survives in a more global root-allocation identity. A one-prime Hensel argument cannot decide this.
