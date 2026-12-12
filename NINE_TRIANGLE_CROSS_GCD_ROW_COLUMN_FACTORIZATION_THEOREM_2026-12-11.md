# M-144 — row/column factorization of the nine-triangle area–hypotenuse gcd array

> **Correction notice (M-171, 2026-12-11).** The individual row/column formulas below omit balanced ordinary-edge primes shared by \((v,x_E)\), \((u,x_F)\), or \((e,x_G)\). At \(p\mid v,x_E\), with \(c=v_p(v)\), \(\alpha=v_p(x_E)\), the row exponents are \((0,3m,3m,3m,3m,3\alpha,0,0,3n)\), and the column exponents are \((0,0,4m+\alpha+n,0,0,0,4m+\alpha+n,4m+\alpha+n,0)\), where \(m=\min(c,\alpha)\), \(n=\min(2c,\alpha)\). The other two cases are cyclic. See [M-171](CORRECTED_NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md) for the universal aggregate correction and proof.


**Date:** 2026-12-11  
**Claim:** M-144  
**Status:** exact row/column factorization after the balanced-overlap correction in M-171 §6. The displayed uncorrected factors are the no-balanced-overlap baseline; the globally valid factors are obtained by multiplying the explicit row and column correction factors defined below. This is a necessary identity, not an E1 obstruction or nonexistence result.

## 1. Setup

Write
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2.
\]
Use the pairwise-coprime physical atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\qquad Q=q_Aq_Bq_C,\quad T=D/Q.
\]
The normalized face, body, and matching hypotenuses are
\[
F_A=G/e,\quad F_B=F/u,\quad F_C=E/v,\qquad H_X=D/q_X,
\]
\[
h_A=x_Ex_F,\quad h_B=x_Ex_G,\quad h_C=x_Fx_G,
\]
where
\[
x_E=\frac{E}{vq_C},\quad x_F=\frac{F}{uq_B},\quad
x_G=\frac{G}{eq_A},\quad Z=x_Ex_Fx_G.
\]
The nine primitive triangle areas, in the matching order, are
\[
\mathcal A_9=
(\mathcal F_{AB},\mathcal F_{AC},\mathcal F_{BC},
\mathcal B_A,\mathcal B_B,\mathcal B_C,
\mathcal M_A,\mathcal M_B,\mathcal M_C),
\]
with
\[
\begin{aligned}
\mathcal F_{AB}&=AB/(2v^2),&
\mathcal F_{AC}&=AC/(2u^2),&
\mathcal F_{BC}&=BC/(2e^2),\\
\mathcal B_A&=AG/(2q_A^2),&
\mathcal B_B&=BF/(2q_B^2),&
\mathcal B_C&=CE/(2q_C^2),\\
\mathcal M_A&=ABCD/(2(uvq_Bq_C)^2),&
\mathcal M_B&=ABCD/(2(veq_Aq_C)^2),&
\mathcal M_C&=ABCD/(2(ueq_Aq_B)^2).
\end{aligned}
\]
Let
\[
\mathcal H_9=(F_A,F_B,F_C,H_A,H_B,H_C,h_A,h_B,h_C).
\]
For \(X\in\{A,B,C\}\), put
\[
\Omega_X=\gcd(q_X,X/q_X),\qquad
\Delta_X=\gcd(q_X,T),
\]
and
\[
\Omega=\Omega_A\Omega_B\Omega_C,\qquad
\Delta=\Delta_A\Delta_B\Delta_C.
\]
Finally set
\[
r_{EF}=\gcd(x_E,x_F),\quad
r_{EG}=\gcd(x_E,x_G),\quad
r_{FG}=\gcd(x_F,x_G).
\]
These three overlap factors are pairwise coprime, and
\(R=r_{EF}r_{EG}r_{FG}=\gcd(h_A,h_B,h_C)\).

For an area \(U\) and a hypotenuse \(K\), define the row and column energies
\[
\mathscr R(U)=\prod_{K\in\mathcal H_9}\gcd(U,K),\qquad
\mathscr C(K)=\prod_{U\in\mathcal A_9}\gcd(U,K).
\]

## 2. Theorem (M-144)

The nine row energies factor as follows:
\[
\boxed{\begin{aligned}
\mathscr R(\mathcal F_{AB})&=(q_Aq_B)^3\Delta_A\Delta_B,\\
\mathscr R(\mathcal F_{AC})&=(q_Aq_C)^3\Delta_A\Delta_C,\\
\mathscr R(\mathcal F_{BC})&=(q_Bq_C)^3\Delta_B\Delta_C,\\[2pt]
\mathscr R(\mathcal B_A)&=\Omega_A^3x_G^3(r_{EG}r_{FG})^2,\\
\mathscr R(\mathcal B_B)&=\Omega_B^3x_F^3(r_{EF}r_{FG})^2,\\
\mathscr R(\mathcal B_C)&=\Omega_C^3x_E^3(r_{EF}r_{EG})^2,\\[2pt]
\mathscr R(\mathcal M_A)&=(q_AT)^3\Omega_B^3\Omega_C^3\Delta_B\Delta_C,\\
\mathscr R(\mathcal M_B)&=(q_BT)^3\Omega_A^3\Omega_C^3\Delta_A\Delta_C,\\
\mathscr R(\mathcal M_C)&=(q_CT)^3\Omega_A^3\Omega_B^3\Delta_A\Delta_B.
\end{aligned}}\tag{1}
\]

The nine column energies factor as follows:
\[
\boxed{\begin{aligned}
\mathscr C(F_A)&=(q_A\Omega_A)^3\Delta_A^2x_Gr_{EG}r_{FG},\\
\mathscr C(F_B)&=(q_B\Omega_B)^3\Delta_B^2x_Fr_{EF}r_{FG},\\
\mathscr C(F_C)&=(q_C\Omega_C)^3\Delta_C^2x_Er_{EF}r_{EG},\\[2pt]
\mathscr C(H_A)&=(D/q_A)^3\Delta_A^2\Omega_B^3\Omega_C^3,\\
\mathscr C(H_B)&=(D/q_B)^3\Delta_B^2\Omega_A^3\Omega_C^3,\\
\mathscr C(H_C)&=(D/q_C)^3\Delta_C^2\Omega_A^3\Omega_B^3,\\[2pt]
\mathscr C(h_A)&=h_Ar_{EG}r_{FG},\\
\mathscr C(h_B)&=h_Br_{EF}r_{FG},\\
\mathscr C(h_C)&=h_Cr_{EF}r_{EG}.
\end{aligned}}\tag{2}
\]

Multiplying the nine row formulas, or independently the nine column formulas, gives
\[
\boxed{\prod_{U\in\mathcal A_9}\prod_{K\in\mathcal H_9}
\gcd(U,K)=D^9\Omega^9\Delta^4Z^3R^4\mathcal B,}\tag{3}
\]
recovering the corrected M-171 aggregate. Equations (1) and (2), with the correction factors of §2A, are strictly finer: they determine the product of the nine gcds incident to each individual area and to each individual hypotenuse, not merely the product of all 81 entries.

## 2A. Universal correction factors (M-171)

The formulas (1)–(2) above are the baseline factors and are valid as written when there is no balanced overlap. Define the balanced-prime set
\[
\mathcal P_{\rm bal}
=
\{p:\ p\mid v,\ p\mid x_E\}
\cup
\{p:\ p\mid u,\ p\mid x_F\}
\cup
\{p:\ p\mid e,\ p\mid x_G\}.
\]
For each \(p\in\mathcal P_{\rm bal}\), let \(c_p\) be its valuation in the corresponding ordinary atom and \(\alpha_p\) its valuation in the corresponding normalized face hypotenuse. Put
\[
m_p=\min(c_p,\alpha_p),\qquad n_p=\min(2c_p,\alpha_p).
\]

For the \(v,x_E\) case, in the row order of (1), the correction exponent vector beyond the baseline is
\[
(0,3m_p,3m_p,3m_p,3m_p,0,0,0,3n_p),
\]
and in the column order of (2) it is
\[
(0,0,4m_p+n_p,0,0,0,4m_p+n_p,4m_p+n_p,0).
\]
For the \(u,x_F\) and \(e,x_G\) cases, use the corresponding cyclic permutation of the area and hypotenuse labels. Let \(\mathcal R_i\) (respectively \(\mathcal C_j\)) be the product over all balanced primes of \(p\) raised to the corresponding \(i\)-th row (respectively \(j\)-th column) correction exponent. Then the universal row and column energies are the right sides of (1) and (2), respectively, multiplied by \(\mathcal R_i\) and \(\mathcal C_j\). The aggregate of either correction vector is
\[
12m_p+3n_p
\]
at each balanced prime, agreeing with the factor \(\mathcal B\) in M-171.
## 3. Proof

For a prime \(p\), the valuation of a row energy is
\[
v_p(\mathscr R(U))=\sum_{K\in\mathcal H_9}
\min\{v_p(U),v_p(K)\},
\]
and the valuation of a column energy is the analogous sum over the nine areas. We classify the same prime-support cases used in M-139 and M-143.

### 3.1 Primes outside \(DZ\), and singleton support \(\{D\}\)

If \(p\nmid DZ\), every member of \(\mathcal H_9\) is a \(p\)-unit, so all row and column energies are \(p\)-units. Every factor on the right sides of (1) and (2) is also a \(p\)-unit.

Now suppose \(p\mid D\) has singleton physical support \(\{D\}\), and write \(d=v_p(D)\). The only area valuations are
\[
v_p(\mathcal M_A)=v_p(\mathcal M_B)=v_p(\mathcal M_C)=d,
\]
and the only hypotenuse valuations are
\[
v_p(H_A)=v_p(H_B)=v_p(H_C)=d.
\]
Thus each matching-area row has exponent \(3d\), each body-hypotenuse column has exponent \(3d\), and all other rows and columns have exponent zero. This is exactly (1) and (2), since \(v_p(T)=d\) and all \(q_X,\Omega_X,\Delta_X,x_\bullet,r_{\bullet\bullet}\) are \(p\)-units.

### 3.2 A diagonal support atom \(XD\)

Suppose the physical support is \(XD\), for \(X\in\{A,B,C\}\). Put
\[
a=v_p(X),\quad d=v_p(D),\quad x=\min(a,d),\quad
t=d-x,\quad o=\min(x,a-x),\quad \delta=\min(x,t).
\]
The support-parity theorem gives \(a\ne d\). The local area and hypotenuse profiles, after relabeling \(X=A\), are
\[
\begin{aligned}
(v_p(\mathcal A_i))_{i=1}^9
&=(a,a,0,\ a-x,0,0,\ a+d,\ a+d-2x,\ a+d-2x),\\
(v_p(K_j))_{j=1}^9
&=(x,0,0,\ t,d,d,\ 0,0,0).
\end{aligned}\tag{4}
\]
At this prime,
\[
v_p(q_X)=x,\quad v_p(T)=t,\quad
v_p(\Omega_X)=o,\quad v_p(\Delta_X)=\delta,
\]
and all other \(q_Y,\Omega_Y,\Delta_Y\) are \(p\)-units.

Taking minima in (4) gives the following complete row profile:
- the two face-area rows incident to \(X\) have exponent \(3x+\delta\);
- the body-area row \(\mathcal B_X\) has exponent \(3o\);
- the matching-area row \(\mathcal M_X\) has exponent \(3d\);
- each of the other two matching-area rows has exponent \(3t+3o+\delta\);
- all other rows have exponent zero.

These are exactly the valuations of the right sides of (1). The formula is symmetric in \(A,B,C\), so it holds for every diagonal atom \(XD\).

The column profile obtained from the same vector (4) is:
- the face-hypotenuse column \(F_X\) has exponent \(3x+3o+2\delta\);
- the body-hypotenuse column \(H_X\) has exponent \(3t+2\delta\);
- each of the other two body-hypotenuse columns has exponent \(3d+3o\);
- all other columns have exponent zero.

These are exactly the valuations on the right sides of (2). This proves all diagonal-support cases.

**Historical correction note (M-153/M-171):** the original (Z)-support proof omitted balanced ordinary-edge primes. M-171 supplies their exact local row/column contributions, now incorporated into the universal correction factors in §2A. The uncorrected baseline formulas (1)–(2) must not be quoted without either multiplying by those factors or assuming no balanced overlap.

### 3.3 Matching-square-root support \(p\mid Z\)

Suppose \(p\mid Z\). If \(p\in\mathcal P_{\rm bal}\), its row/column contributions have already been handled in §2A. For the remaining \(Z\)-support primes, \(\gcd(D,Z)=1\), \(Q\mid D\), and the exclusion of the three simultaneous ordinary-atom overlaps imply that all six physical atoms are \(p\)-units. Put
\[
\alpha=v_p(x_E),\quad\beta=v_p(x_F),\quad\gamma=v_p(x_G).
\]
M-124 gives \(\gcd(x_E,x_F,x_G)=1\), so at least one of \(\alpha,\beta,\gamma\) is zero. The local area and hypotenuse profiles are
\[
\begin{aligned}
(v_p(\mathcal A_i))_{i=1}^9
&=(0,0,0,\ \gamma,\beta,\alpha,\ 0,0,0),\\
(v_p(K_j))_{j=1}^9
&=(\gamma,\beta,\alpha,\ 0,0,0,\
\alpha+\beta,\alpha+\gamma,\beta+\gamma).
\end{aligned}\tag{5}
\]
Only the three body-area rows and the six face/matching-hypotenuse columns can be nonzero.

For example, the \(\mathcal B_A\) row exponent is
\[
3\gamma+2\min(\gamma,\alpha)+2\min(\gamma,\beta).
\]
Since
\[
v_p(r_{EG})=\min(\alpha,\gamma),\qquad
v_p(r_{FG})=\min(\beta,\gamma),
\]
this is the valuation of \(x_G^3(r_{EG}r_{FG})^2\). The other two body-area rows follow cyclically.

For the \(F_A\) column, summing the minima against the three nonzero body-area coordinates gives
\[
\gamma+\min(\gamma,\alpha)+\min(\gamma,\beta),
\]
which is the valuation of \(x_Gr_{EG}r_{FG}\). For the \(h_A=x_Ex_F\) column, the sum is
\[
\alpha+\beta+\min(\gamma,\alpha+\beta)
=\alpha+\beta+\min(\gamma,\alpha)+\min(\gamma,\beta),
\]
where the last equality uses that at least one of \(\alpha,\beta,\gamma\) is zero. This is the valuation of \(h_Ar_{EG}r_{FG}\). The remaining face and matching columns follow cyclically. Thus (1) and (2) hold on the entire \(Z\)-side.

The cases are exhaustive by M-139, proving the theorem.

### 3.4 Recovering the total 81-entry energy

The product of the three face-area row formulas is
\[
Q^6\Delta^2.
\]
The product of the three body-area row formulas is
\[
\Omega^3Z^3R^4.
\]
The product of the three matching-area row formulas is
\[
Q^3T^9\Omega^6\Delta^2.
\]
Since \(QT=D\), their product is (3).

Independently, the product of the three face-hypotenuse column formulas is
\[
Q^3\Omega^3\Delta^2ZR^2;
\]
the product of the three body-hypotenuse column formulas is
\[
\frac{D^9}{Q^3}\Delta^2\Omega^6;
\]
and the product of the three matching-hypotenuse column formulas is
\[
Z^2R^2.
\]
Their product is again (3). \(\square\)

## 4. Structural interpretation

The row identities distinguish three mechanisms:
- face-area rows see the two incident diagonal atoms \(q_X,q_Y\), with one residual-overlap factor \(\Delta_X\Delta_Y\);
- body-area rows see the edge-leading overlap \(\Omega_X\) and the two matching-coordinate overlaps incident to their normalized face diagonal;
- matching-area rows see the residual body content \(T\), with the other two diagonal atoms contributing their \(\Omega\)- and \(\Delta\)-channels.

The column identities give the complementary allocation:
- face-hypotenuse columns combine \(q_X,\Omega_X,\Delta_X\) with the matching-coordinate overlaps incident to \(x_{\bullet}\);
- body-hypotenuse columns isolate \(D/q_X\), \(\Delta_X\), and the two other edge-leading overlaps;
- matching-hypotenuse columns are exactly the hypotenuse itself times the two pairwise overlap factors involving its two \(x\)-coordinates.

In particular, the two orientations of a diagonal atom are separated within individual rows and columns, not just in the aggregate exponent \(9v_p(D)+9v_p(\Omega)+4v_p(\Delta)\). This is a refinement of M-143's 81-entry total, not a cuboid-existence contradiction.

### Conditional E1 overlay from M-141

Assume the E1 square split
\[
R_0/H_0=r_+^2,\qquad L_0/H_0=r_-^2,\qquad
H_0=q_Bq_C,\qquad \gcd(r_+,r_-)=1.
\]
M-141 proves
\[
\gcd(q_B,r_+r_-)=\Delta_B,\qquad
\gcd(q_C,r_+r_-)=\Delta_C,
\]
and therefore
\[
\gcd(H_0,r_+r_-)=\Delta_B\Delta_C.
\]
The M-144 row formulas now locate these E1 root-visible contents in individual area rows:
\[
\frac{\mathscr R(\mathcal F_{AB})}{(q_Aq_B)^3\Delta_A}
=\Delta_B=\gcd(q_B,r_+r_-),
\]
\[
\frac{\mathscr R(\mathcal F_{AC})}{(q_Aq_C)^3\Delta_A}
=\Delta_C=\gcd(q_C,r_+r_-),
\]
and
\[
\frac{\mathscr R(\mathcal M_A)}
{(q_AT)^3\Omega_B^3\Omega_C^3}
=\Delta_B\Delta_C
=\gcd(H_0,r_+r_-).
\]
Thus the q_B/q_C part of the E1 common content is visible separately in the two adjacent face-area rows and jointly in the A-matching-area row. This is a conditional compatibility corollary of M-141 and M-144, not an additional proof of E1; the q_A channel remains separate.

## 5. Literature boundary

The search targeted the exact row and column products in (1)–(2), the nine primitive face/body/matching triangle areas, and their cross-gcd array. I did not locate these individual incident-gcd factorizations in the inspected literature.

Primary-source comparisons:
- Dragan, *Notes on a Particular Class of Perfect Cuboids* (2014), uses Euclid parameters for the face triangles and studies three right triangles with a common hypotenuse. Its stated objects are the physical triangle configurations, not the nine primitive-area by nine primitive-hypotenuse row/column gcd energies. The paper also explicitly notes that its generated triangles need not be primitive. https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf
- Plick, *A New Constraint on Perfect Cuboids*, *Integers* 17 (2017), A3, proves a modulo-125 divisibility theorem for the seven physical segment lengths. It does not introduce the nine primitive triangle areas/hypotenuses or the row/column factorization. https://math.colgate.edu/~integers/r3/r3.pdf
- AMRAL's 2026 common-hypotenuse work studies Gaussian prime support among the three body-diagonal representations and explicitly treats its scope as body-diagonal prime allocation; the nine-area/nine-hypotenuse row/column array is not among the stated results. https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

These papers supply nearby Pythagorean, Euclid-parameter, and common-hypotenuse methods, but not the exact identities (1)–(2) in the inspected text. The result is therefore a candidate-new cuboid-specific refinement relative to the inspected corpus, not an absolute priority claim. No exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority search has been completed.

## 6. Dependencies, evidence, and limitations

- M-75 and the six-atom support theorem: pairwise-coprime physical atoms and singleton/two-vertex prime support.
- M-116: \(Q\mid D\), \(T=D/Q\), \(Z\in\mathbb Z\), and \(\gcd(D,Z)=1\).
- M-124: \(\gcd(x_E,x_F,x_G)=1\), pairwise-coprime \(r_{EF},r_{EG},r_{FG}\), and \(R=r_{EF}r_{EG}r_{FG}\).
- M-139: exhaustive prime support and the local nine-hypotenuse valuation profiles.
- M-142/M-143: the nine primitive area formulas and the aggregate 81-entry cross-gcd identity.

The proof is an exact prime-valuation argument. The companion script nine_triangle_cross_gcd_row_column_audit.py checks the local row and column summations over bounded exponent ranges; it is a regression audit, not a cuboid search or proof of realizability of the abstract valuation profiles. No Lean formalization or independent CAS proof is claimed.

M-144 is a strict necessary structural theorem for a hypothetical primitive perfect cuboid. It does not eliminate any support stratum, prove E1, force \(T\) to be a square, or prove nonexistence.

\(\square\)


## Erratum (2026-12-11): matching-hypotenuse column C(h_C)

The formula in (2) for the final matching-hypotenuse column is
\[
\mathscr C(h_C)=h_Cr_{EF}r_{EG},
\]
not \(h_Cr_{EF}r_{FG}\). The committed local audit already used the corrected expression. For example, on a matching-support prime with
\((v_p(x_E),v_p(x_F),v_p(x_G))=(0,1,1)\), direct summation of the nine area valuations gives
\(v_p(\mathscr C(h_C))=2\), whereas the misprinted expression gives 3. The correction restores the stated cyclic rule and makes the product of the nine column identities agree with M-143. No row formula, other column formula, or aggregate theorem is changed.
