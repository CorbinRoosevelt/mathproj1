# Mordell–Weil lattice and explicit 3-torsion of the torsion-T elliptic surface

Date: 2026-12-09

This note records an online classification result and an independent symbolic calculation for the elliptic surface used in the all-odd torsion-\`T\` branch reduction. It does not determine the arithmetic Mordell–Weil rank over \(\mathbb Q(k)\), nor solve the perfect cuboid problem.

## 1. The family

The completed-square Weierstrass model is
\[
E_k:\quad W^2=X^3+(4+12k)X^2+(32k^2+96k)X
+16k^2(k^2-8k+36).
\]
Its discriminant is
\[
\Delta=-4096k^3(k-4)^3(27k^2-108k+8).
\]
The singular fibers established in the companion audit are \(I_3\) at \(k=0\), \(I_3\) at \(k=4\), two \(I_1\) fibers at the roots of \(27k^2-108k+8\), and type \(IV\) at infinity. Thus the reducible-fiber root lattice is
\[
A_2\oplus A_2\oplus A_2=A_2^3.
\]
The geometric generic rank is \(2\), by Shioda–Tate for the rational elliptic surface.

## 2. Online classification identifies the geometric Mordell–Weil lattice

Oguiso and Shioda, *The Mordell-Weil lattice of a rational elliptic surface*, classify the Mordell–Weil group from the reducible-fiber root lattice. In their main table, the row with \(T=A_2^{\oplus3}\) is row 39: it has rank \(2\), \(\det T=27\), torsion order \(3\), narrow Mordell–Weil lattice \(A_2\), and full Mordell–Weil group
\[
E(\overline{\mathbb Q}(k))\simeq A_2^*\oplus\mathbb Z/3\mathbb Z
\]
as a group with height pairing on the free part. In particular, the geometric torsion is exactly \(\mathbb Z/3\mathbb Z\), and the geometric free Mordell–Weil lattice is \(A_2^*\), of determinant \(1/3\).

Source: K. Oguiso and T. Shioda, “The Mordell-Weil lattice of a rational elliptic surface,” *Comment. Math. Univ. St. Pauli* 40 (1991), 83–99; online copy:
https://www.researchgate.net/profile/Tetsuji-Shioda/publication/240320684_The_Mordell-Weil_lattice_of_a_rational_elliptic_surface/links/5704b7fe08ae44d70ee06790/The-Mordell-Weil-lattice-of-a-rational-elliptic-surface.pdf

The relevant table row is 39, where the \(A_2^{\oplus3}\) entry gives \(r=2\), \(n=3\), and \(E(K)=A_2^*\oplus\mathbb Z/3\mathbb Z\).

This is a geometric statement over the algebraic closure of the function field. It does not by itself say whether the second independent free section is defined over \(\mathbb Q(k)\) or over an extension.

## 3. Explicit rational 3-torsion section

For a Weierstrass equation \(W^2=X^3+a_2X^2+a_4X+a_6\), the 3-division polynomial is
\[
\psi_3(X)=3X^4+4a_2X^3+6a_4X^2+12a_6X+(4a_2a_6-a_4^2).
\]
For this family, direct factorization gives
\[
\boxed{\psi_3(X)=(X+4k)\left(
3X^3+(16+36k)X^2+(48k^2+512k)X
+192k^4-1728k^3+4864k^2
\right).}
\]
Substitution \(X=-4k\) into the Weierstrass cubic gives
\[
W^2=16k^2(k-4)^2.
\]
Hence
\[
\boxed{R_3=(-4k,\;4k(k-4))}
\]
is a rational section of exact order \(3\) (and its negative is the other nonzero point in the cyclic subgroup). It is nonzero as a section, and the 3-division polynomial vanishes identically there, so it has order dividing \(3\); therefore its order is exactly \(3\).

The classification above shows that this is the entire geometric torsion subgroup.

## 4. Consequences and what remains open

1. The family has a visible rational 3-torsion section; a torsion-free assumption would be incorrect.
2. The geometric free part has rank \(2\) and lattice \(A_2^*\), of determinant \(1/3\). This agrees with the determinant formula:
   \[
   \det(\mathrm{MWL})=
   \frac{|\mathrm{MW}_{\rm tors}|^2}{\det(A_2^3)}
   =\frac{9}{27}=\frac13.
   \]
3. The previously constructed section \(Q\) is defined over \(\mathbb Q(k)\) and is nontorsion. Thus the arithmetic rank over \(\mathbb Q(k)\) is at least \(1\) and at most \(2\).
4. The remaining concrete task is to find a second independent section and determine its field of definition. The geometric lattice result guarantees one over \(\overline{\mathbb Q}(k)\), but does not identify its coordinates or its field.
5. None of this eliminates the cuboid branch. The original rationality, positivity, square-class, and individual \(\eta_i\)-conditions still need to be imposed on any section or rational point arising from the quartic reduction.

## 5. Verification note

The factorization was independently checked by substituting the family coefficients into the standard 3-division polynomial and factoring over \(\mathbb Q[k,X]\). The ordinate check is direct. The literature classification is applied only after the singular-fiber configuration \(I_3,I_3,IV\) has been established for this particular surface.
