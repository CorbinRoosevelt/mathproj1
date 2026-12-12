# M-153 — balanced ordinary-edge primes on the matching-square-root support: an audit and open perfect-cuboid question

**Date:** 2026-12-11  
**Type:** cross-theorem proof audit and open question; not a new perfect-cuboid theorem.  
**Scope:** M-143, M-149, M-150, M-49, and the master-tuple description of body cuboids.

## 1. The question exposed by the main-branch scan

M-143's proof of its matching-square-root support case states that if \(p\mid Z\), then all six physical atoms \(u,v,e,q_A,q_B,q_C\) are \(p\)-units. Its argument says, for example, that if \(p\mid u=(A,C)\), the support theorem gives unequal positive valuations on \(A,C\), and the other cases follow cyclically.

But the unequal-endpoint classification in M-49 / FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md is explicitly derived for \(p\mid g=\gcd(U_1,U_2)\). It is not a classification of every prime dividing \(u,v,e\). M-149 and M-150 separately retain equal endpoint valuations on the ordinary atoms \(u,v\), for primes outside \(g\).

This raises the precise question:

> **Does the additional perfect-space-diagonal condition \(f_1=\square\) rule out a prime \(p\) that divides an ordinary physical atom and also divides the corresponding normalized face hypotenuse \(x_E=E/(v q_C)\), \(x_F=F/(u q_B)\), or \(x_G=G/(e q_A)\)?**

The distinction is important. A prime dividing both \(v\) and \(x_E\) divides \(Z=x_Ex_Fx_G\) as well as the ordinary atom \(v\). Thus it is exactly the overlap excluded in M-143 §3.4.

## 2. The overlap is possible for genuine Euler bricks

The answer without the perfect-space-diagonal condition is **yes**. Here is an exact master-tuple example.

Take the two primitive Euclid pairs
\[
(a,b)=(9,8),\qquad (m,n)=(11,6).
\]
Then
\[
(U_1,V_1,W_1)=(17,144,145),\qquad
(U_2,V_2,W_2)=(85,132,157),
\]
and
\[
g=\gcd(U_1,U_2)=17,\qquad u_0=U_1/g=1,\quad v_0=U_2/g=5.
\]
The associated edges and face diagonals are
\[
(A,B,C)=(85,720,132),
\]
\[
(E,F,G)=(725,157,732).
\]
Direct verification gives
\[
85^2+720^2=725^2,\quad
85^2+132^2=157^2,\quad
720^2+132^2=732^2.
\]
So this is an integral Euler brick. But
\[
D^2=A^2+B^2+C^2=543049
\]
is not a square (it lies strictly between \(736^2=541696\) and \(737^2=543169\)).

For this brick,
\[
v=\gcd(A,B)=5,\qquad q_C=\gcd(C,E)=1,\qquad
x_E=\frac{E}{v q_C}=145.
\]
Consequently
\[
\boxed{\gcd(v,x_E)=\gcd(5,145)=5.}
\]
The prime \(5\) is outside the master gcd \(g=17\), and
\[
v_5(A)=v_5(B)=1,\qquad v_5(E/v)=1.
\]
This is exactly the balanced ordinary-edge configuration that the \(p\mid g\) support calculation does not cover.

The example is not a perfect cuboid. It therefore does **not** disprove the possible stronger statement under \(f_1=\square\). It does disprove any attempt to infer the required disjointness from the ordinary \(p\mid g\) support lemma alone.

## 3. Exact local algebra

In the master tuple, write
\[
A=g u_0v_0,\quad B=v_0V_1,\quad C=u_0V_2,\quad
E=v_0W_1,\quad F=u_0W_2.
\]
For a prime \(p\nmid g\) dividing \(v_0\), the pairwise-coprime physical-atom conditions give \(p\nmid u_0\). If also \(p\nmid V_1\), then
\[
v_p(A)=v_p(B)=v_p(v_0).
\]
If \(p\mid W_1\), then, when \(q_C\) is a \(p\)-unit,
\[
v_p(x_E)=v_p(W_1)>0.
\]
Thus the balanced overlap is the elementary master-tuple condition
\[
p\mid U_2,\quad p\mid W_1,\quad
p\nmid gV_1V_2U_1,
\]
with the indicated atom coprimalities. The Euler-brick example above realizes it with \(p=5\).

For such a prime, \(p\nmid D\) and \(p\nmid G\) are locally compatible: the two norms defining the space diagonal and the remaining face diagonal have a \(p\)-adic unit summand. Therefore no contradiction follows merely by reducing the Pythagorean equations modulo \(p\).

There is also an exact correction to the 81-term cross-gcd valuation in this balanced profile. Write \(c=v_p(v)>0\) and \(\alpha=v_p(x_E)>0\), and assume the other physical atoms, \(D\), and \(G\) are \(p\)-units. Then the nine area valuations and nine hypotenuse valuations are
\[
\mathbf a_p=(0,c,c,c,c,c+\alpha,0,0,2c),
\qquad
\mathbf h_p=(0,0,\alpha,0,0,0,\alpha,\alpha,0).
\]
Consequently
\[
\boxed{
v_p\!\left(\prod_{i,j}\gcd(\mathcal A_i,\mathcal H_j)\right)
=12\min(c,\alpha)+3\alpha+3\min(2c,\alpha).
}
\]
Indeed, only three hypotenuse columns are nonzero, each of valuation \(\alpha\), and the sum of the nine capped area valuations in one such column is
\(4\min(c,\alpha)+\alpha+\min(2c,\alpha)\).
M-143's displayed right-hand side has valuation only \(3\alpha\) at this prime (\(p\nmid D\Omega\Delta R\), while \(v_p(Z)=\alpha\)). Thus the balanced profile would contribute the additional factor
\[
p^{\,12\min(c,\alpha)+3\min(2c,\alpha)}
\]
to the 81-term product. For the explicit brick above, \(c=\alpha=1\), so the actual local exponent is \(18\), whereas the M-143 right-hand side has exponent \(3\). This comparison is an audit of the local formula; because the example is not a perfect cuboid, it does not refute M-143 within its stated scope.

## 4. What the literature says—and does not say

The targeted search found no published perfect-cuboid theorem asserting
\[
\gcd(v,x_E)=\gcd(u,x_F)=\gcd(e,x_G)=1
\]
or excluding the corresponding balanced ordinary-atom primes under the perfect-space-diagonal condition.

Peschmann's 2026 paper defines a Master-Hit by the integrality of the third face diagonal and states that it is a perfect cuboid precisely when the separate norm
\[
f_1=(W_1U_2)^2+(U_1V_2)^2
\]
is a square. It reports the exponent-one blocker conjecture and its verification on 151,575 fully factored Master-Hits, but does not state the ordinary-atom/normalized-hypotenuse disjointness above. See §§2 and 4–4.7: https://arxiv.org/abs/2605.00573.

Roberts' elementary constraints paper proves divisibility conditions on the seven segment lengths and that prime factors of the space diagonal are \(1\bmod4\); it does not address these normalized face-hypotenuse overlaps: https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf.

Accordingly, the literature search supplies **no answer to the perfect-cuboid-specific question**. The exact Euler-brick example answers the weaker question affirmatively, but the extra \(f_1=\square\) condition remains untested by a general theorem.

## 5. Consequence for the current repository proofs

This audit identified a **real proof gap**, not a counterexample to the corrected cross-energy identity.

- M-49's unequal-valuation support calculation is for primes \(p\mid g\); it cannot be invoked for an arbitrary prime on an ordinary physical atom.
- M-149/M-150 retain equal-endpoint ordinary-edge cases and possible excess in the normalized face-hypotenuse coordinates.
- M-154 proves that the simultaneous master and space-diagonal square conditions are locally compatible at the balanced prime, so a one-prime exclusion is unavailable.
- M-171 repairs the global 81-entry identity by adding the exact balanced correction factor \(\mathcal B\), and gives the corresponding row/column correction vectors. M-144 incorporates those corrections; M-145 now includes the induced row normalizers.

Thus the old uncorrected M-143 formula is superseded as a universal statement, not disproved. The universal aggregate identity is M-171. The former M-144 row/column formulas are baseline formulas and are now corrected in §2A of M-144.

**Status:** the local overlap is exhibited by an Euler brick and is locally compatible with the square conditions. Whether it occurs in a genuine perfect cuboid, and whether the global E1/master-tuple equations constrain its aggregate squareclass, remain open. No perfect-cuboid counterexample is known.


## 7. Answer to the local question (M-154) and global repair (M-171)

M-154 answers the local-bridge question: at an odd prime with \(p\mid U_2W_1\) and \(p\nmid U_1V_1V_2\), the Master and space-diagonal radicands are both automatically squares in \(\mathbb Z_p\). If their global roots exist, they obey the exact signed congruence \(s\equiv\pm t\pmod {p^{2v_p(U_2)}}\), with exact valuation \(2v_p(U_2)\). Thus the simultaneous square conditions do not rule out this balanced profile by a one-prime local argument.

M-171 then repairs the global 81-entry identity without excluding the profile: it computes the missing exponent \(12\min(c,\alpha)+3\min(2c,\alpha)\) at each balanced prime. M-144 and M-145 have been updated to incorporate the row/column-level consequences. The remaining problem is no longer a missing cross-energy formula; it is whether the balanced correction and its signed secondary-Euclid routing can be constrained globally by E1/master-tuple compatibility.
