# Two-adic strengthening of the all-odd T-branch determinant-energy bound

**Date:** 2026-12-11  
**Claim:** M-136  
**Status:** exact hand-proved theorem for a hypothetical primitive perfect cuboid in the all-odd rank-two Kummer-\(T\) branch. It strengthens both constants in M-132 on the subbranch \(\delta_2\ge3\). It is not an elimination theorem.

## 1. Setup

Use the notation of M-131/M-132:
\[
Q=q_Aq_Bq_C,\quad T=D/Q,\quad
\Delta_X=\gcd(q_X,T),\quad
\lambda_X=q_X/\Delta_X,
\]
\[
x_E=\frac{E}{vq_C},\quad x_F=\frac{F}{uq_B},\quad
x_G=\frac{G}{eq_A},
\]
\[
r_{EF}=\gcd(x_E,x_F),\quad r_{EG}=\gcd(x_E,x_G),\quad
r_{FG}=\gcd(x_F,x_G),
\]
\[
R=r_{EF}r_{EG}r_{FG},\qquad
\epsilon_E=\frac{x_E}{r_{EF}r_{EG}},\quad
\epsilon_F=\frac{x_F}{r_{EF}r_{FG}},\quad
\epsilon_G=\frac{x_G}{r_{EG}r_{FG}}.
\]
Put
\[
\Phi(r,s,t)=1-rs-rt-st+2rst,\qquad
\delta_2=|v_2(B)-v_2(C)|.
\]
The cross-network determinant identity is
\[
\det C_{FB}\det C_{MF}
=\Delta_A R^2
\Phi(\lambda_A,q_B,q_C)\Phi(\epsilon_E,\epsilon_F,\epsilon_G)
\tag{1}
\]
in the all-odd rank-two Kummer-\(T\) branch, by M-131/M-132.

Assume
\[
q_B>1,\qquad q_C>1,\qquad \delta_2\ge3,
\]
and that \(C_{MF}\) is nonsingular.

## 2. Theorem (M-136)

Under these hypotheses,
\[
\boxed{
\det C_{FB}\det C_{MF}\ge
\begin{cases}
30\,720\,\Delta_A R^2,&\lambda_A=1,\\[1mm]
706\,560\,\Delta_A R^2,&\lambda_A>1.
\end{cases}}
\tag{2}
\]
In particular,
\[
\boxed{\det C_{FB}\det C_{MF}\ge30\,720\,\Delta_A R^2.}
\tag{3}
\]

These improve M-132's respective lower bounds \(21\,504\Delta_A R^2\) and \(88\,320\Delta_A R^2\) on the \(\delta_2\ge3\) subbranch.

The constants are lower bounds from the stated arithmetic constraints. The theorem does not claim that either bound is attained by an actual cuboid.

## 3. Proof

### 3.1 The two-adic classification of the matching/face residual triple

M-135 gives, for every hypothetical primitive perfect cuboid,
\[
(\epsilon_E,\epsilon_F,\epsilon_G)\equiv
(1,1,1)\quad\hbox{or}\quad(5,5,5)\pmod8
\tag{4}
\]
when \(\delta_2\ge3\).

Since \(C_{MF}\) is nonsingular, at most one of
\(\epsilon_E,\epsilon_F,\epsilon_G\) equals \(1\) as an integer (M-126).

Every residual coordinate is odd, pairwise coprime to the other two, and has all prime factors \(1\bmod4\) (M-127). Hence none is divisible by \(3\).

We first record the resulting lower bounds for the matching/face determinant factor:
\[
\boxed{\Phi(\epsilon_E,\epsilon_F,\epsilon_G)\ge384.}
\tag{5}
\]
Indeed, there are three cases.

**Case I: all three residual coordinates are \(5\bmod8\).** Each is greater than \(1\). A number whose prime factors are all \(1\bmod4\) and which is \(5\bmod8\) has at least one prime factor \(5\bmod8\) to odd exponent. Since the three coordinates are pairwise coprime, they contain three distinct primes congruent to \(5\bmod8\). The three smallest such primes are \(5,13,29\). Thus, after ordering the coordinates,
\[
(\epsilon_E,\epsilon_F,\epsilon_G)\ge(5,13,29)
\]
coordinatewise, and monotonicity of \(\Phi\) on arguments at least \(5\) gives
\[
\Phi(\epsilon_E,\epsilon_F,\epsilon_G)
\ge\Phi(5,13,29)=3184.
\]

**Case II: all three residual coordinates are \(1\bmod8\), and exactly one equals \(1\).** The other two are pairwise coprime integers greater than \(1\), congruent to \(1\bmod8\), and with all prime factors \(1\bmod4\). The two smallest possibilities are \(17\) and \(25\). Therefore
\[
\Phi(\epsilon_E,\epsilon_F,\epsilon_G)
\ge\Phi(1,17,25)=384.
\]

**Case III: all three residual coordinates are \(1\bmod8\), and none equals \(1\).** The three smallest pairwise-coprime eligible values are \(17,25,41\). Hence
\[
\Phi(\epsilon_E,\epsilon_F,\epsilon_G)
\ge\Phi(17,25,41)=32704.
\]
These three cases prove (5).

The monotonicity used above follows directly from
\[
\frac{\partial\Phi}{\partial r}=2st-s-t>0
\]
for \(s,t\ge5\), with the one-unit specialization
\[
\Phi(1,s,t)=(s-1)(t-1).
\]

### 3.2 Case \(\lambda_A>1\)

By M-131, the face/body residual triple is
\[
(\lambda_A,q_B,q_C),
\]
with all three entries greater than \(1\), pairwise coprime, and with all prime factors \(1\bmod4\). The three smallest possible pairwise-coprime values are \(5,13,17\). Thus
\[
\Phi(\lambda_A,q_B,q_C)\ge\Phi(5,13,17)=1840.
\]
Combining this with (5) and (1) gives
\[
\det C_{FB}\det C_{MF}
\ge1840\cdot384\,\Delta_A R^2
=706560\,\Delta_A R^2.
\]
This is the second line of (2).

### 3.3 Case \(\lambda_A=1\)

Now
\[
\Phi(\lambda_A,q_B,q_C)
=\Phi(1,q_B,q_C)
=(q_B-1)(q_C-1).
\tag{6}
\]
There are two possibilities for the matching/face residual triple.

**Case A: none of \(\epsilon_E,\epsilon_F,\epsilon_G\) equals \(1\).** If the triple is \(5\bmod8\), the bound from Case I above gives \(\Phi_{MF}\ge3184\). If it is \(1\bmod8\), Case III gives \(\Phi_{MF}\ge32704\). Also \(q_B,q_C\) are pairwise coprime eligible integers greater than \(1\), so
\[
(q_B-1)(q_C-1)=\Phi_{FB}\ge(5-1)(13-1)=48.
\]
Consequently
\[
\Phi_{FB}\Phi_{MF}\ge48\cdot3184=152832.
\tag{7}
\]

**Case B: exactly one of \(\epsilon_E,\epsilon_F,\epsilon_G\) equals \(1\).** By (4), the other two must both be \(1\bmod8\). Let the four nonunit residual coordinates be
\[
q_B,\ q_C,\ \epsilon_Y,\ \epsilon_Z,
\]
where \(\{Y,Z\}\) is the pair of nonunit matching/face coordinates. They are pairwise coprime by M-127 and the six-coordinate coprimality in M-132. Each has the form
\[
1+4n_i
\]
for a distinct positive integer \(n_i\). None is divisible by \(3\), so
\[
n_i\not\equiv2\pmod3.
\]
For the two \(\epsilon\)-coordinates, the additional congruence \(1+4n_i\equiv1\pmod8\) forces \(n_i\) to be even. Thus at least two of the four distinct indices \(n_i\) are even.

We claim
\[
\boxed{n_1n_2n_3n_4\ge120.}
\tag{8}
\]
The positive indices not congruent to \(2\bmod3\), in increasing order, begin
\[
1,3,4,6,7,9,10,\ldots.
\]
If four such distinct indices have at least two even members and product below \(120\), the only possible set is \(\{1,3,4,6\}\): if the least index is not \(1\), or the second is not \(3\), the product is already at least \(126\) or \(168\); after \(1,3\), the third must be \(4\), and the smallest even fourth index is \(6\). But this exceptional set gives the four residual values
\[
5,13,17,25,
\]
which are not pairwise coprime because \(\gcd(5,25)=5\). This contradiction proves (8). Equality in the arithmetic minimization is possible at the index set \(\{1,3,4,10\}\), which gives \(5,13,17,41\), a pairwise-coprime four-tuple.

Since
\[
\Phi(1,1+4a,1+4b)=16ab,
\]
equations (6) and (8) give
\[
\Phi_{FB}\Phi_{MF}
=256n_1n_2n_3n_4
\ge256\cdot120
=30720.
\tag{9}
\]

The lower bound in (9) is smaller than (7), so it controls Case B. Combining (1) and (9) proves the first line of (2). This completes the proof. \(\square\)

## 4. What is new in the synthesis

M-132 gives the general all-odd-\(T\)-branch bounds \(21504\) and \(88320\), using pairwise coprimality of the six residual coordinates. M-135 supplies information absent from that minimization: when \(\delta_2\ge3\), the entire matching/face residual triple is either \(1\bmod8\) or \(5\bmod8\).

That congruence has two distinct effects:
- in the no-unit matching/face case, it raises the minimum cubic factor from the generic \(1840\) to at least \(3184\);
- in the one-unit case, it forces both nonunit matching/face coordinates to be \(1\bmod8\), so two of the four nonunit cross-network indices in M-132 must be even. The old formal minimum \(84\) is replaced by \(120\), after excluding the only smaller candidate by pairwise gcd.

The result is a branch-specific strengthening that uses both the two-adic geometry of the matching triangles and the six-way residual-coordinate coprimality.

## 5. Prior-art boundary

The inspected literature includes:
- Tim S. Roberts, *Some constraints on the existence of a perfect cuboid* (2010), for classical modular and prime-factor restrictions: https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Thomas A. Plick, *A New Constraint on Perfect Cuboids*, *Integers* 17 (2017), A3, for modular restrictions on the seven segment lengths: https://math.colgate.edu/~integers/r3/r3.pdf
- René Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks* (2026), and *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026), for the master-tuple/E1 framework: https://arxiv.org/abs/2604.09328 and https://arxiv.org/abs/2605.00573
- AMRAL's 2026 common-hypotenuse/body-diagonal programme, including its two-adic valuation gate: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

The targeted searches included the exact constants \(30720\), \(706560\), the residual pattern \(1,1,1\) versus \(5,5,5\bmod8\), and the combination of matching/face Smith nonsingularity with the all-odd \(T\)-branch. I did not locate this determinant-energy refinement in the inspected sources. The Pythagorean, modular, prime-factor, and gcd-matrix ingredients are not claimed as new. The novelty claim is **candidate new synthesis relative to the inspected corpus**, not an absolute priority certificate.

## 6. Scope and limitations

- The theorem is exact and hand-proved under the stated all-odd rank-two Kummer-\(T\) branch, \(q_B,q_C>1\), \(\delta_2\ge3\), and \(C_{MF}\) nonsingular.
- It does not show that \(C_{MF}\) must be nonsingular.
- It does not eliminate the all-odd \(T\)-branch, prove E1, force \(T\) to be a square, or prove perfect-cuboid nonexistence.
- The arithmetic minima are necessary-condition bounds; no abstract extremal residual tuple is asserted to be realized by a cuboid.
- No computational or Lean formalization is claimed.

## 7. Dependencies

- M-124: normalized matching/face coordinates and six-coordinate gcd structure.
- M-126/M-127: determinant cubic, singularity criterion, pairwise coprimality, and prime-factor restrictions.
- M-131: all-odd \(T\)-branch anti-resonance and \((\lambda_A,q_B,q_C)\).
- M-132: original determinant-energy formula and six-coordinate coprimality.
- M-135: complete two-adic residual-coordinate dichotomy.
