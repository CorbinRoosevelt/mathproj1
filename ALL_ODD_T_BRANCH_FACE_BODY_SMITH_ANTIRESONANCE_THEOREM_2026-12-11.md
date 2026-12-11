# All-odd T-branch anti-resonance for the face/body Smith invariant

**Date:** 2026-12-11  
**Claim:** M-131  
**Status:** exact branch-conditional theorem for a hypothetical primitive perfect cuboid. It combines the all-odd rank-two Kummer-\(T\) local valuation theorem with the nine-triangle face/body Smith coordinates. It does not prove E1 or perfect-cuboid nonexistence.

## 1. Setup

Let \(A,B,C\) be the primitive edges, \(D\) the integral body diagonal, and \(E,F,G\) the face diagonals. Put
\[
q_A=\gcd(A,G),\qquad q_B=\gcd(B,F),\qquad q_C=\gcd(C,E),
\]
\[
Q=q_Aq_Bq_C,\qquad T=D/Q,\qquad H=q_Bq_C.
\]
The three \(q\)-atoms are pairwise coprime divisors of \(D\).

For the face/body gcd matrix of M-123/M-126, define
\[
\Delta_X=\gcd(q_X,T),\qquad
\lambda_X=q_X/\Delta_X\quad(X=A,B,C),
\]
and its first Smith middle invariant
\[
\delta_{FB}=\gcd(\lambda_A-1,\lambda_B-1,\lambda_C-1),
\]
with \(\gcd(0,0,0)=0\). The M-128 E1–dual-Smith resonance divisor is
\[
J=\gcd(H,\delta_{FB},\delta_{MF}),
\]
where \(\delta_{MF}\) is the matching/face Smith middle invariant. Only the definition of \(J\) is needed below.

Assume the hypothetical cuboid lies in the **all-odd rank-two Kummer-\(T\) branch**. Let
\[
N=\operatorname{sf}(ABCD/2).
\]
For every odd \(p\mid N\), the M-25 torsion-index theorem says that exactly one of the three half-angle parameters \(t_1,t_2,t_3\) is nonunit at \(p\).

The M-82 qB/qC refinement, recorded in Section 4A of QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md, proves the following geometric consequence: if \(p\mid q_B\) or \(p\mid q_C\), then
\[
v_p(D)=v_p(q_X),
\]
where \(X=B\) or \(C\), respectively. Its proof uses the unique-nonunit assertion together with
\[
(EF-BC)(EF+BC)=(AD)^2.
\]

## 2. Theorem (M-131): no face/body Smith resonance on the E1 common-content atoms

Under these hypotheses,
\[
\boxed{\gcd(H,T)=1.}
\tag{1}
\]
Consequently,
\[
\boxed{\Delta_B=\Delta_C=1,\qquad
\lambda_B=q_B,\quad\lambda_C=q_C.}
\tag{2}
\]
Moreover,
\[
\boxed{\gcd(H,\delta_{FB})=1,\qquad J=1.}
\tag{3}
\]

Thus no prime in the E1 common-content layer \(q_Bq_C\) can divide the face/body Smith middle invariant. In particular, the simultaneous E1–dual-Smith resonance measured by M-128 is absent throughout the all-odd rank-two \(T\)-branch. This conclusion does not require the E1 square condition: it is forced already by the Kummer-\(T\) branch and the physical cuboid equations.

### Face/body determinant corollary

By M-126, \(C_{FB}\) is singular exactly when at least two of \(\lambda_A,\lambda_B,\lambda_C\) equal \(1\). In this branch, (2) gives the exact criterion
\[
\boxed{
C_{FB}\text{ is singular}
\iff
\text{at least two of }\lambda_A,q_B,q_C\text{ equal }1.
}
\tag{4}
\]
In particular, if \(q_B>1\) and \(q_C>1\), then \(C_{FB}\) is automatically nonsingular.

## 3. Proof

Take any prime \(p\mid H=q_Bq_C\). Since \(q_B,q_C\) are coprime, \(p\) divides exactly one of them; call it \(q_X\), with \(X\in\{B,C\}\). By the physical atom property \(q_X\mid D\), so \(p\mid D\). The body diagonal \(D\) is odd, hence \(p\mid N=\operatorname{sf}(ABCD/2)\).

The M-82 local refinement applies and gives
\[
v_p(D)=v_p(q_X).
\]
Therefore
\[
v_p(T)=v_p(D)-v_p(q_Aq_Bq_C)=0,
\]
because \(p\) divides no other \(q\)-atom. Since this holds for every prime divisor of \(H\), it proves \(\gcd(H,T)=1\).

Now \(\Delta_B=\gcd(q_B,T)=1\) and \(\Delta_C=\gcd(q_C,T)=1\), proving (2). For the same prime \(p\mid q_X\), equation (2) gives \(p\mid\lambda_X=q_X\). Hence
\[
\lambda_X\equiv0\pmod p,\qquad
\lambda_X-1\equiv-1\pmod p.
\]
Since \(\delta_{FB}\) divides every \(\lambda_X-1\), it follows that \(p\nmid\delta_{FB}\). This holds for every \(p\mid H\), so \(\gcd(H,\delta_{FB})=1\). Taking the gcd with \(\delta_{MF}\) gives \(J=1\). This proves (3).

Finally, M-126 says \(C_{FB}\) is singular exactly when at least two of its three residual coordinates \(\lambda_A,\lambda_B,\lambda_C\) equal \(1\). Substituting \(\lambda_B=q_B,\lambda_C=q_C\) gives (4). If both \(q_B,q_C>1\), at most \(\lambda_A\) can equal \(1\), so the matrix is nonsingular. \(\square\)

## 4. What this changes in the nine-triangle resonance picture

M-128 shows, without the Kummer-\(T\) branch restriction, that a prime in \(J\) must lie on a \(q_B\)- or \(q_C\)-atom and must satisfy
\[
v_p(D)\ge 2v_p(X).
\]
M-82 gives the opposite endpoint balance on the all-odd rank-two \(T\)-branch:
\[
v_p(D)=v_p(q_X)=v_p(X).
\]
The two statements cannot coexist at a prime. The result is not merely \(J=1\) by cancellation in a gcd: the stronger identity \(\gcd(q_Bq_C,T)=1\) removes the entire \(q_B/q_C\) overlap with the residual body content before either Smith invariant is considered.

The practical branch reduction is:
- the common E1 content \(H=q_Bq_C\) is disjoint from \(T\);
- the face/body residual coordinates simplify to \((\lambda_A,q_B,q_C)\);
- the face/body Smith middle invariant is coprime to \(H\);
- the M-129 nontrivial-resonance progression \(1\bmod 4J\) cannot arise with \(J>1\) in this branch.

This is a useful compatibility theorem between two independently developed local systems: the half-angle Kummer valuation allocation and the nine-triangle Smith lattice.

## 5. Scope and limitations

- The theorem is restricted to the all-odd rank-two Kummer-\(T\) branch.
- It does not address generated rank three, the two-odd coefficient patterns, or any branch not covered by the M-25/M-82 local allocation.
- It does not prove the all-odd \(T\)-branch itself impossible.
- It does not prove the universal E1 conjecture, nor does it imply that \(T\) is a square.
- The conclusion is unconditional within the stated branch hypotheses; it is not a computational observation.

## 6. Prior-art boundary

Primary sources inspected:
- Peschmann, *Odd-exponent blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573, especially §§2 and 4.5. It establishes the master-tuple setup and formulates E1 as Conjecture 4.14, but does not introduce the physical \(q_B,q_C,T\) overlap or the face/body Smith invariant used here.
- Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526, especially §1 and §§2–3. It develops the genus-five Kummer and local-global methods and proves a bounded-fiber elimination; the inspected text does not state the universal q-atom endpoint equality \(v_p(D)=v_p(q_X)\) or its consequence for a cross-network Smith invariant.

The exact conclusion (1)–(3) was not located in these primary sources or in the targeted searches for the displayed gcd/Smith expressions. This is a **candidate novel branch-specific synthesis**, not an absolute priority certificate. The component inputs M-25, M-82, and M-128 are explicitly credited; the novelty is their new implication that the entire E1 common-content support is excluded from the face/body Smith middle invariant on the all-odd \(T\)-branch.

## 7. Dependencies

- M-25: unique nonunit half-angle parameter at every odd \(p\mid N\) in the all-odd rank-two \(T\)-branch.
- M-82: qB/qC endpoint equality \(v_p(D)=v_p(q_X)\) and the product-triangle support refinement.
- M-123/M-126: face/body gcd matrix and singularity criterion.
- M-128: definition of the E1–dual-Smith resonance divisor \(J\) and the unrestricted resonance localization.
