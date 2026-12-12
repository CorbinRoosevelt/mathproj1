# Cross-network squareclass comparison with the corrected M-171 energy

**Date:** 2026-12-11  
**Type:** exact cross-theorem squareclass identity and proof-status reconciliation.  
**Status:** hand proof from M-140 and the corrected universal M-171 formula. This is a necessary identity for every hypothetical primitive perfect cuboid with integral face/body diagonals; it does not prove E1 or nonexistence.

## 1. The two aggregates

M-140 gives the three-fold gcd energy of the nine primitive hypotenuses:
\[
\mathfrak G_3=\prod_{|I|=3}\gcd(H_i:i\in I)
=DZ\,R^8\Delta^2.
\tag{1}
\]
M-171 gives the corrected 81-entry area–hypotenuse cross-energy:
\[
\mathscr C
=\prod_{i=1}^9\prod_{j=1}^9\gcd(\mathcal A_i,H_j)
=D^9\Omega^9\Delta^4Z^3R^4\mathcal B.
\tag{2}
\]
Here
\[
Q=q_Aq_Bq_C,\quad T=D/Q,\quad
Z=\frac{EFG}{uveQ},\quad
R=\gcd(h_A,h_B,h_C),\quad
\Delta=\gcd(Q,T),
\]
\[
\Omega=\prod_{X\in\{A,B,C\}}\gcd\!\left(q_X,\frac X{q_X}\right),
\]
and \(\mathcal B\) is M-171's balanced ordinary-edge correction:
\[
\mathcal B
=\prod_{p\in\mathcal P_{\rm bal}}
p^{12\min(c_p,\alpha_p)+3\min(2c_p,\alpha_p)}.
\]

## 2. Exact squareclass identity

Dividing (2) by (1),
\[
\frac{\mathscr C}{\mathfrak G_3}
=
\frac{D^8\Omega^9\Delta^2Z^2\mathcal B}{R^4}
=
\Omega\mathcal B
\left(\frac{D^4\Omega^4\Delta Z}{R^2}\right)^2.
\]
Therefore
\[
\boxed{
\left[\frac{\mathscr C}{\mathfrak G_3}\right]
=[\Omega\mathcal B]
\quad\text{in }\mathbb Q_{>0}^{*}/\mathbb Q_{>0}^{*2}.
}
\tag{3}
\]
The earlier \([\Omega]\) formula was the no-balanced-overlap specialization \(\mathcal B=1\); it is not the universal squareclass.

The supports of \(\Omega\) and \(\mathcal B\) are disjoint. The former is supported on primes of the diagonal atoms \(q_A,q_B,q_C\); the latter is supported on primes of the ordinary atoms \(u,v,e\). Pairwise coprimality of the six physical atoms therefore gives
\[
\gcd(\Omega,\mathcal B)=1,\qquad
\operatorname{sf}(\Omega\mathcal B)
=\operatorname{sf}(\Omega)\operatorname{sf}(\mathcal B).
\tag{4}
\]

## 3. Primewise meaning

For a prime on a diagonal physical atom \(q_X\), put \(d=v_p(D)\), \(x=v_p(X)\). The diagonal support theorem gives \(x\ne d\), and
\[
v_p(\Omega)=
\begin{cases}
\min(d,x-d),&x>d,\\
0,&d>x,
\end{cases}
\qquad
v_p(\Delta)=
\begin{cases}
0,&x>d,\\
\min(x,d-x),&d>x.
\end{cases}
\]
Thus \(\Omega\) records edge-leading diagonal support, while \(\Delta\) records the complementary body-diagonal-leading orientation.

For a balanced ordinary-atom prime, with \(c=v_p(u)\) (or \(v_p(v),v_p(e)\)) and \(\alpha\) the corresponding normalized face-hypotenuse valuation, the correction contributes
\[
v_p(\mathcal B)
=12\min(c,\alpha)+3\min(2c,\alpha)
\equiv\min(2c,\alpha)\pmod2.
\]
Hence
\[
p\mid\operatorname{sf}(\mathcal B)
\iff \alpha\text{ is odd and }\alpha\le2c.
\]
These primes are disjoint from the diagonal overlap \(\Omega\), so the two squareclass contributions cannot cancel each other primewise.

## 4. Proof status and corrected downstream results

The former M-153 gap in the \(Z\)-support case is repaired by M-171's exact balanced correction. M-143 now records only the no-balanced-overlap specialization \(\mathcal B=1\). M-144 incorporates the balanced-prime row/column correction vectors in §2A, and M-145 incorporates the two corresponding row normalizers. Thus (3) is now an established cross-theorem identity in the stated hypothetical-perfect-cuboid scope, not a conditional consequence of the old uncorrected M-143 formula.

This does not imply that \(\Omega\mathcal B\) is a square. The exact squareclass comparison is a necessary identity, not a square-forcing theorem.

## 5. The remaining arithmetic question

The relevant global question is now:

> Do the simultaneous Master-Hit and E1 square conditions force \(\Omega\mathcal B\) to be a square, or do they impose a more refined relation between the edge-leading diagonal selector \(\Omega\) and the balanced ordinary-edge correction \(\mathcal B\)?

M-171 determines the balanced contribution exactly, and the diagonal support theorems determine \(\Omega\) and \(\Delta\). No current theorem forces \(\Omega\mathcal B\) to be square or nonsquare. In particular, the local balanced-prime examples are not global perfect-cuboid realizations.

## 6. Literature and scope

The inspected sources on perfect cuboids, Gaussian parametrizations, and divisibility constraints provide adjacent ingredients but no equivalent 81-entry cross-energy squareclass identity. This is a targeted comparison with the literature already cited in M-140/M-171, not an exhaustive priority search.

No E1 proof, perfect-cuboid construction, or nonexistence result is claimed.
