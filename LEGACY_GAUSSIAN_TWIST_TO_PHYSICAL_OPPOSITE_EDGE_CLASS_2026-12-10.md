# The legacy Gaussian twist coordinate is a 2-adic refinement of one physical opposite-edge atom class

**Claim:** M-95  
**Date:** 2026-12-10  
**Classification:** exact hand derivation connecting the older \(Q(i)\)-twist-class model in the consolidated Python package to the modern six-atom K4 model. This refines the support containment recorded in docs/20; it is not a new global obstruction. No absolute literature-priority claim is made.

## 1. Prior-art gate and exact delta

The older package defines
\[
s=\frac{B+Ci}{D-A},\qquad
s=c_1\alpha^2,\quad c_1\in\mathbb Q^*/\mathbb Q^{*2},
\]
after identifying its box coordinates \((a,b,c,d)\) with \((A,B,C,D)\); see cuboid/model.py. The historical status note docs/20 records the support restriction
\[
\operatorname{supp}(c_1)\subseteq
\operatorname{supp}\bigl(2\,\gcd(A,D)\gcd(B,C)\bigr).
\]
The modern physical-atom system uses
\[
e=\gcd(B,C),\qquad q_A=\gcd(A,G),\qquad G^2=B^2+C^2.
\]
The new exact refinement is that \(\gcd(A,D)=q_A\), and the whole squareclass \(c_1\), not just its support, is determined:
\[
\boxed{
c_1=
\begin{cases}
[2e q_A],&v_2(B)<v_2(C),\\
[e q_A],&v_2(C)<v_2(B).
\end{cases}}
\tag{1}
\]
Equivalently \(c_1\) is the physical opposite-edge class
\[
Z=[e q_A]
\]
with a factor of \(2\) selected by the 2-adic ordering of the two even edges. The prior note gave only containment in the support of \(2e q_A\); (1) supplies the exact squareclass and its orientation bit.

## 2. The two Pythagorean triangles used

Assume a primitive cuboid specialization with odd edge \(A\), even edges \(B,C\), face diagonal \(G\), and space diagonal \(D\):
\[
G^2=B^2+C^2,\qquad D^2=A^2+G^2.
\]
Set
\[
e=\gcd(B,C),\qquad q_A=\gcd(A,G).
\]

First,
\[
\boxed{\gcd(A,D)=\gcd(A,G)=q_A.}
\tag{2}
\]
For an odd prime \(p\), write \(a=v_p(A),d=v_p(D),g=v_p(G)\). From \(D^2-A^2=G^2\), if \(a\ne d\) then \(2g=2\min(a,d)\); if \(a=d\), then \(g\ge a\). In either case
\[
\min(a,d)=\min(a,g).
\]
At \(p=2\), both \(A,D\) are odd, so both gcd valuations are zero. This proves (2).

The first right triangle \((A,G,D)\) has
\[
\gcd(D+A,D-A)=2q_A.
\]
Indeed, \(A,D\) are odd and
\[
\gcd(D+A,D-A)=\gcd(D+A,2A)=2\gcd(A,D).
\]
Put
\[
r_+=\frac{D+A}{2q_A},\qquad
r_-=\frac{D-A}{2q_A}.
\]
These are coprime positive integers, and
\[
r_+r_-=\frac{D^2-A^2}{4q_A^2}
       =\left(\frac{G}{2q_A}\right)^2.
\]
Since their product is a square and they are coprime, both are squares. In particular
\[
\boxed{D-A=2q_A r^2}
\tag{3}
\]
for some positive integer \(r\).

The second right triangle \((B,C,G)\), after division by \(e\), is primitive:
\[
b=B/e,\quad c=C/e,\quad g=G/e,\qquad b^2+c^2=g^2.
\]
Its legs \(b,c\) have opposite parity.

## 3. The Gaussian square and the unit correction

For a primitive Pythagorean triple, the Gaussian integer \(b+ic\) has one of the two exact forms:
\[
b\text{ odd},\ c\text{ even}:
\quad b+ic=(m+ni)^2,
\]
\[
b\text{ even},\ c\text{ odd}:
\quad b+ic=i(m-ni)^2.
\]
Thus
\[
B+iC=e(b+ic)
\]
is \(e\) times a Gaussian square, with an extra unit \(i\) precisely when \(B/e\) is even.

Substitute (3) into the original Gaussian parameter:
\[
s=\frac{B+iC}{D-A}
 =\frac{e(b+ic)}{2q_A r^2}.
\]

If \(B/e\) is odd, the Gaussian factor \(b+ic\) is a square, so
\[
[s]=[e/(2q_A)]=[2e q_A].
\]
If \(B/e\) is even, then \(b+ic=i\gamma^2\). In \(\mathbb Q(i)^*/\mathbb Q(i)^{*2}\),
\[
[i]=[2],\qquad i=\frac{(1+i)^2}{2}.
\]
The unit \(i\) therefore cancels the denominator's factor \(2\), giving
\[
[s]=[e q_A].
\]
Because \(B/e\) is odd exactly when \(v_2(B)<v_2(C)\), and \(C/e\) is odd exactly when \(v_2(C)<v_2(B)\), this proves (1).

## 4. The K4 interpretation

In the physical K4, the six atom edges are
\[
u=AC,\quad v=AB,\quad e=BC,\quad
q_A=AD,\quad q_B=BD,\quad q_C=CD.
\]
Thus \(e\) and \(q_A\) are opposite edges, and their product class is the third matching coordinate
\[
Z=[e q_A]
\]
in the opposite-edge compression
\[
X=[u q_B],\qquad Y=[v q_C],\qquad Z=[e q_A].
\]
The legacy Gaussian twist coordinate \(c_1=[s]\) is therefore not an arbitrary extra squareclass: it is exactly \(Z\) or \(2Z\), with the choice controlled by the quarter-character/2-adic ordering of \(B,C\).

This gives a direct bridge:
\[
\text{legacy }Q(i)\text{ twist coordinate }c_1
\longleftrightarrow
\text{physical K4 matching }(BC,AD)
\longleftrightarrow
\text{opposite-edge class }Z.
\]
M-20 then places \(Z\) in the same three-coordinate system as \(X,Y\), while the derived-triangle classes are \(XY,YZ,XZ\). M-76's quarter-character orientation supplies the same 2-adic ordering that selects whether the legacy representative is \(Z\) or \(2Z\).

## 5. What remains open

- This computes \(c_1=[s]\) only. It does not yet give exact atom formulas for \(c_2=[s^2+1]\) and \(c_3=[s^2-1]\).
- It does not identify the older genus-17 twist-cover Selmer set with the newer genus-five Kummer map.
- It uses only the two right-triangle identities \(G^2=B^2+C^2\) and \(D^2=A^2+G^2\); it does not use the other two face-diagonal square conditions, so it is a necessary coordinate identity rather than a perfect-cuboid obstruction.
- No bound on \(e,q_A\), no finiteness result, and no nonexistence result follows.

The next worthwhile target is to derive \(c_2,c_3\) from the other two physical Gaussian triangles and determine whether the full legacy twist triple \((c_1,c_2,c_3)\) is a permutation/twist of the three opposite-edge classes \((X,Y,Z)\). Stop if the exact formulas require assumptions not present in the model or merely reproduce an already-recorded relabeling identity.

## 6. Crosslinks

- cuboid/model.py — original \(s\)-coordinate and \(D_c\) twist-class definition.
- docs/20_status.md — earlier support containment for \(c_1\).
- docs/46_standing_novelty_gate_and_ledger.md — novelty and evidence discipline.
- K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md — physical six-atom K4.
- OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md — \(X,Y,Z\) and the common-twist kernel.
- DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md — derived-triangle character plane.
- THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md — the three perfect matchings.
- research/claims.json — machine-readable claim M-95.
