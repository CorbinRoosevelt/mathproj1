# The full legacy Gaussian twist triple is the physical opposite-edge matching triple

**Claim:** M-97  
**Date:** 2026-12-10  
**Status:** exact hand derivation from the cuboid equations, primitive Pythagorean factorization, and the six-atom support theorem. This completes M-95 from \(c_1\) to all three twist coordinates. It is a cross-coordinate identity, not a cuboid obstruction. External literature priority has not been exhaustively checked.

## 1. Main result

Use the standard primitive cuboid notation:
- odd edge \(A\), even edges \(B,C\);
- face diagonals \(E^2=A^2+B^2\), \(F^2=A^2+C^2\), \(G^2=B^2+C^2\);
- space diagonal \(D^2=A^2+B^2+C^2\).

The six pairwise-coprime atoms are
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
Define the three physical opposite-edge classes
\[
X=[u q_B],\qquad Y=[v q_C],\qquad Z=[e q_A]
\]
in \(\mathbb Q^*/\mathbb Q^{*2}\).

The legacy model in cuboid/model.py uses
\[
s=\frac{B+iC}{D-A},\qquad
s=c_1\alpha^2,\quad s^2+1=c_2\beta^2,\quad s^2-1=c_3\gamma^2,
\]
with \(c_i\in\mathbb Q^*/\mathbb Q^{*2}\). Then the exact twist dictionary is
\[
\boxed{
(c_1,c_2,c_3)=
(2^\epsilon Z,\;Y,\;X),
\qquad
\epsilon=
\begin{cases}
1,&v_2(B)<v_2(C),\\
0,&v_2(C)<v_2(B).
\end{cases}}
\tag{1}
\]
Thus the old three-coordinate Gaussian twist class is exactly the modern three-coordinate opposite-edge matching class, up to the factor \(2^\epsilon\) in \(c_1\), selected by the 2-adic ordering of the even edges. M-95 is the first coordinate of this theorem.

Equivalently, the derived-triangle gcd characters satisfy
\[
[K_A]=c_3c_2,\qquad
[K_B]=2^\epsilon c_2c_1,\qquad
[K_C]=2^\epsilon c_3c_1.
\tag{2}
\]
This follows from the existing \(K_A=XY,\ K_B=YZ,\ K_C=XZ\) factorization.

## 2. The first coordinate \(c_1\)

M-95 proves
\[
c_1=[s]=
\begin{cases}
[2e q_A],&v_2(B)<v_2(C),\\
[e q_A],&v_2(C)<v_2(B).
\end{cases}
\]
The key ingredients are
\[
\gcd(A,D)=\gcd(A,G)=q_A,\qquad
D-A=2q_A r_-^2,
\]
and the two primitive Gaussian orientations
\[
B/e\text{ odd}:\quad B/e+iC/e=(m+ni)^2,
\]
\[
B/e\text{ even}:\quad B/e+iC/e=i(m-ni)^2.
\]
Since \([i]=[2]\) in \(\mathbb Q(i)^*/\mathbb Q(i)^{*2}\), the unit \(i\) toggles the factor of 2.

## 3. The other two coordinates: exact Gaussian norm identities

Since
\[
(D-A)(D+A)=G^2=(B+iC)(B-iC),
\]
we may rewrite
\[
s=\frac{D+A}{B-iC}.
\]
Consequently
\[
s^2+1=\frac{2z_2}{(B-iC)^2},\qquad
z_2=E^2+AD-iBC,
\tag{3}
\]
and
\[
s^2-1=\frac{2z_3}{(B-iC)^2},\qquad
z_3=F^2+AD+iBC.
\tag{4}
\]
The cuboid equation gives the exact norm identities
\[
N(z_2)=(E^2+AD)^2+B^2C^2=E^2(D+A)^2,
\tag{5}
\]
\[
N(z_3)=(F^2+AD)^2+B^2C^2=F^2(D+A)^2.
\tag{6}
\]
The companion polynomial audit verifies these identities modulo \(D^2-A^2-B^2-C^2\).

Put
\[
g_2=\gcd(E^2+AD,BC),\qquad
g_3=\gcd(F^2+AD,BC).
\]
Then \(z_2/g_2\) and \(z_3/g_3\) are primitive Gaussian integers of square norm, hence Gaussian squares up to a unit. The prime-by-prime atom calculation below shows
\[
[g_2]_{\text{odd}}=[v q_C],\qquad
[g_3]_{\text{odd}}=[u q_B].
\tag{7}
\]

### Odd-prime valuation calculation for \(g_2\)

A prime dividing \(g_2\) must divide \(BC\). Before the atom cases, exclude primes dividing only one of \(B,C\). If \(p\mid B\) but \(p\nmid A,C,D\), then \(E^2\equiv A^2\) and \(D^2\equiv A^2+C^2\pmod p\); \(E^2+AD\equiv0\) would force \(D\equiv-A\), then \(D^2\equiv A^2\), hence \(p\mid C\), a contradiction. If \(p\mid C\) but \(p\nmid A,B,D\), then \(D^2\equiv E^2\pmod p\); \(E^2+AD\equiv0\) would imply \(D\equiv-E^2/A\), and squaring gives \(E^2\equiv A^2\), hence \(p\mid B\), again a contradiction. Thus singleton-edge primes do not divide \(g_2\), and every prime divisor of \(g_2\) is in one of \(v,e,q_B,u,q_C\).

- If \(p\mid v\), then \(p\mid A,B\), while \(C,D\) are units. Put \(r=\min(v_p(A),v_p(B))=v_p(v)\). If \(v_p(A)=r\), then \(v_p(AD)=r\) and \(v_p(E^2)\ge2r\), so \(v_p(E^2+AD)=r\). If \(v_p(A)>r\), then \(v_p(B)=r\), so \(v_p(BC)=r\), while both terms of \(E^2+AD\) are divisible by \(p^r\). In either case \(v_p(g_2)=r\).
- If \(p\mid q_C\), then \(p\mid C,D,E\), while \(A,B\) are units. Put \(r=\min(v_p(C),v_p(E))=v_p(q_C)\). If \(v_p(C)>r\), then \(v_p(E)=r\) and \(D^2=E^2+C^2\) gives \(v_p(D)=r\); hence \(v_p(E^2+AD)=r\). If \(v_p(C)=r\), then \(v_p(BC)=r\), while both terms of \(E^2+AD\) are divisible by \(p^r\). In either case \(v_p(g_2)=r\).
- If \(p\mid q_B\), then \(E^2+AD\equiv A^2\not\equiv0\pmod p\); if \(p\mid u\), the same expression is congruent to \(B^2\). Neither contributes.
- If \(p\mid e\), put \(h=\min(v_p(B),v_p(C))\). Then \(A,D\) are units and \(D\equiv\pm A\pmod p\). If \(D\equiv A\), then \(E^2+AD\equiv2A^2\not\equiv0\pmod p\), so \(p\nmid g_2\). If \(D\equiv-A\), then \(D-A\) is a unit and
  \[
  (D-A)(E^2+AD)=DB^2+AC^2.
  \]
  The right side is divisible by \(p^{2h}\). If \(v_p(B)\ne v_p(C)\), its lower-valuation term is unique and has valuation \(2h\), so \(v_p(E^2+AD)=2h\). If both endpoint valuations equal \(h\), then \(v_p(BC)=2h\) and \(v_p(E^2+AD)\ge2h\), so again \(v_p(g_2)=2h\). Thus the contribution of \(e\) to \(g_2\) is always even.

Therefore the odd squareclass of \(g_2\) is exactly \(v q_C\).

### Odd-prime valuation calculation for \(g_3\)

The argument is symmetric with \(B,C\) exchanged. The same congruence argument excludes primes dividing only one of \(B,C\) from \(g_3\): if \(p\mid B\) alone, \(D^2\equiv F^2\) and \(F^2+AD\equiv0\) would force \(D\equiv-F^2/A\), hence \(F^2\equiv A^2\) and \(p\mid C\); if \(p\mid C\) alone, \(F^2\equiv A^2\) and \(F^2+AD\equiv0\) would force \(D\equiv-A\), hence \(p\mid B\). So only the five shared-atom cases remain:
- \(p\mid u\) contributes exactly \(v_p(u)\): if \(v_p(A)=v_p(u)\), then \(AD\) has that valuation and \(F^2\) has at least twice it; otherwise \(v_p(C)=v_p(u)\) and \(BC\) has that valuation.
- \(p\mid q_B\) contributes exactly \(v_p(q_B)\): if \(v_p(B)>v_p(q_B)\), then \(v_p(F)=v_p(q_B)\) and \(D^2=F^2+B^2\) gives the same valuation for \(D\); otherwise \(BC\) has the \(q_B\)-valuation.
- \(p\mid v\) or \(q_C\) contributes nothing because \(F^2+AD\) is a unit modulo \(p\).
- \(p\mid e\) contributes an even exponent. If \(D\equiv A\pmod p\), then \(F^2+AD\equiv2A^2\not\equiv0\pmod p\). If \(D\equiv-A\pmod p\), then \(D-A\) is a unit and
  \[
  (D-A)(F^2+AD)=DC^2+AB^2.
  \]
  The right side is divisible by \(p^{2h}\). If the endpoint valuations differ, the lower term has valuation \(2h\); if both equal \(h\), then \(v_p(BC)=2h\) and \(v_p(F^2+AD)\ge2h\). In either case \(v_p(g_3)\) is even.
Therefore the odd squareclass of \(g_3\) is exactly \(u q_B\).

## 4. The 2-adic unit correction in \(c_2,c_3\)

Let \(b=v_2(B)\), \(c=v_2(C)\), and \(\alpha=v_2(D+A)\). Since \(B/e,C/e\) are the opposite-parity legs of a primitive Pythagorean triple, \(b\ne c\) and
\[
v_2(G)=\min(b,c).
\]
Both \(D-A\) and \(D+A\) are even, and
\[
v_2(D-A)+v_2(D+A)=2\min(b,c).
\]
Thus
\[
\alpha<2\min(b,c)\le 2b,2c.
\]
Now
\[
E^2+AD=A(D+A)+B^2,\qquad
F^2+AD=A(D+A)+C^2.
\]
The first summands have valuation \(\alpha\), while the second have valuations \(2b,2c>\alpha\). Therefore
\[
v_2(g_2)=v_2(g_3)=\alpha.
\]
By M-95, \(D+A=2q_A r_+^2\) with \(q_A\) odd, so \(\alpha\) is odd. Consequently \(z_2/g_2\) and \(z_3/g_3\) have odd real part and even imaginary part; their Gaussian unit is a square unit (\(\pm1\)), not \(i\). Hence
\[
[z_2]=[g_2],\qquad [z_3]=[g_3].
\]
Equations (3)–(7) now give
\[
c_2=[2g_2]=[v q_C]=Y,\qquad
c_3=[2g_3]=[u q_B]=X,
\]
because \(v_2(g_2)=v_2(g_3)\) is odd and the leading factor 2 cancels it in the squareclass. This completes (1).

## 5. Cross-check against the legacy relabeling code

The formulas agree with the permutation behavior encoded in cuboid/model.py:
- swapping \(B,C\) exchanges \(Y\) and \(X\), while \(c_1\) acquires the factor \([i]=[2]\);
- choosing \(B\) or \(C\) as the distinguished odd coordinate in the same two-triangle derivation sends the first twist coordinate to \(u q_B=X\) or \(2v q_C=2Y\), matching the corresponding stored relabeling rules.

This is a consistency cross-check, not an independent proof; the derivation above establishes the classes directly.

## 6. The new global coordinate dictionary

The older twist triple and the modern matching triple are now explicitly related:
\[
(c_1,c_2,c_3)\sim(Z,Y,X).
\]
Therefore the older \(Q(i)\)-twist descent is not using three unrelated squareclasses: its base twist coordinates are the three opposite-edge matching coordinates of the physical K4, with a factor-of-2 twist correction selected by the 2-adic ordering; as a global squareclass, this factor can also affect odd-prime local unit classes. This places the legacy genus-17 twist-cover program and the modern atom/derived-triangle program on a common squareclass input layer.

It does **not** identify their covering curves, Selmer groups, or local conditions. The legacy genus-17 covers and the newer genus-five master-fiber curve remain different geometric objects.

## 7. Scope and next target

- The proof is conditional on the full cuboid square conditions \(E,F,G,D\in\mathbb Z\); the \(c_2,c_3\) norm-square steps use \(E,F\in\mathbb Z\).
- It is a coordinate identity, not an obstruction to a perfect cuboid.
- It does not identify the genus-17 Selmer set with the genus-five Kummer image or the full-five descent.
- The next useful question is whether the common squareclass input dictionary can be lifted to compatible local Selmer conditions on the two different covering constructions. Stop if this requires an unproved isomorphism of curves or Jacobians.

## 8. Crosslinks

- cuboid/model.py — legacy \(s,c_1,c_2,c_3\) definition and relabeling code.
- LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md — M-95 first-coordinate derivation.
- OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md — physical matching classes \(X,Y,Z\).
- DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md — \(K_A=XY,K_B=YZ,K_C=XZ\).
- S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md — physical K4 action.
- PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md — shared \(K_3\) incidence operator.
- research/claims.json — machine-readable claim M-97.


## 9. B-star transversal corollary (M-98)

For (p=5), M-92 together with M-75's unique-5-atom theorem puts any 5-divisor of a weighted sum in the B-star ({v,e,q_B}). The three twist supports in (1) meet this B-star in exactly one atom each:
\[
c_1:(e,q_A)\cap\mathcal S_B=\{e\},\quad
c_2:(v,q_C)\cap\mathcal S_B=\{v\},\quad
c_3:(u,q_B)\cap\mathcal S_B=\{q_B\}.
\]
Thus the B-star selects one representative from each opposite-edge pair. This is the support-level transversal recorded as M-98; it does not equate valuations or Kummer signs.


## Follow-on crosslink M-99

M-99 composes this full twist dictionary with the shared \(K_3\) incidence factorization \(T=HO,\Phi=H\Pi\): the legacy twist vector is a third chart on the same matching-character interface, with only the \(p=2\) offset.


## 10. Product class and the common-twist normalizer

Multiplying the three formulas in (1) gives
\[
[c_1c_2c_3]=[2^\epsilon XYZ].
\]
M-20's pairwise-product map
\[
(X,Y,Z)\longmapsto(XY,YZ,XZ)
\]
has diagonal common-twist kernel \((t,t,t)\). Multiplication by \(t\) changes the total product \(XYZ\) by \(t^3=t\), so the total product fixes the representative in that common-twist fiber. Consequently the legacy twist product recovers the M-20 common-twist normalizer up to the explicit factor \(2^\epsilon\). This is an exact squareclass statement, not a Selmer equivalence.


## 11. Quarter-character normal form (M-100)

Combining (2) with the derived-triangle quarter-character orientation gives the fixed formulas
\[
([W_A],[W_B],[W_C])=(c_2c_3,2c_1c_2,c_1c_3),
\]
independent of the ordering of \(v_2(B),v_2(C)\). In particular \([W_AW_BW_C]=[2]\). See [M-100](LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md).


## 12. Exact modular \(X(8)\) parameter identification (M-101)

The legacy parameter satisfies
\[
s=\frac{B+iC}{D-A}=\frac{A+D}{B-iC}=\xi,
\]
where \(\xi\) is the modular parameter in the \(X(8)\) literature crosswalk. Thus its modular twists are \((d_1,d_2,d_3)=(2c_1,c_3,c_2)\). Combining (1), this becomes \((2^{1+\epsilon}Z,X,Y)\). See [M-101](LEGACY_GAUSSIAN_X8_PARAMETER_IDENTIFICATION_2026-12-10.md).


## 13. Exact gcd identity behind the shared atom notation (M-105)

The E1 definitions \(q_A=\gcd(A,G),q_B=\gcd(B,F),q_C=\gcd(C,E)\) equal the physical K4 definitions \(q_A=\gcd(A,D),q_B=\gcd(B,D),q_C=\gcd(C,D)\), by the three Pythagorean identities for \(D\). This is exact integer equality, not just matching prime support. See [M-105](E1_CROSS_GCDS_EQUAL_PHYSICAL_K4_BODY_ATOMS_2026-12-10.md).
