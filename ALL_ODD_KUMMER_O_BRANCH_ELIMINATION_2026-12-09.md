# Elimination of the all-odd Kummer-O branch

**Date:** 2026-12-09  
**Scope:** positive cuboid configurations on \(D_N\), with \(N\) positive and squarefree.  
**Status:** proved branch exclusion. This is not a proof of perfect-cuboid nonexistence.

## Theorem

Let
\[
D_N:\quad N\eta^2=t(1-t^2),\qquad 0<t<1,
\]
and let \(Q_i=(t_i,\eta_i)\in D_N(\mathbb Q)\) satisfy
\[
t_1t_2+t_1t_3+t_2t_3=1.
\]
Use the positive-coordinate isomorphism \(F:D_N\to E_N\), where
\[
E_N:\quad Y^2=X^3-N^2X,
\]
and put \(P_i=F(Q_i)\).

There is no relation
\[
r_1P_1+r_2P_2+r_3P_3=O
\]
with all three integers \(r_i\) odd.

Equivalently, in a primitive rank-two relation with all three coefficients odd, the Kummer 2-torsion target cannot be \(O\); it must be the nonzero target \(T=(N,0)\).

The proof uses only the standard Kummer homomorphism and the positive cuboid compatibility equation. In particular, it does not use the residual quartic or any rank computation for a specialization.

## 1. Kummer consequence

For \(P_i=F(Q_i)\), the three Kummer coordinates are
\[
\kappa(P_i)=
\bigl([N(1-t_i^2)],[2Nt_i(1-t_i)],[2N(1-t_i)]\bigr)
\]
in \((\mathbb Q^\*/\mathbb Q^{\*2})^3\).

If all \(r_i\) are odd, then
\[
\kappa(r_iP_i)=\kappa(P_i),
\]
because multiplication by an odd integer acts trivially on \(E_N(\mathbb Q)/2E_N(\mathbb Q)\). If
\[
r_1P_1+r_2P_2+r_3P_3=O,
\]
the homomorphism property of the Kummer map gives
\[
\prod_i\kappa(P_i)=(1,1,1).
\]
Taking the quotient of the second and third coordinates yields
\[
[t_1t_2t_3]=1.
\]
Thus
\[
q:=t_1t_2t_3\in\mathbb Q^{\*2}. \tag{1}
\]



### Coordinate translation

The project also uses the origin-preserving map
\[
G(Q)=(-Nt,N^2\eta),
\]
for which the positive-coordinate map satisfies
\[
F(Q)=U_E-G(Q),\qquad U_E=(-N,0).
\]
If all three coefficients \(r_i\) are odd, then
\[
\sum_i r_iF(Q_i)=O
\quad\Longleftrightarrow\quad
\sum_i r_iG(Q_i)=U_E.
\]
Thus the theorem excludes **every odd-coefficient relation to \(U_E=(-N,0)\)** in the origin-preserving model. This extends the earlier signed unit-coefficient exclusion for that target from coefficients \(\pm1\) to arbitrary odd integers. The other all-odd target in the origin-preserving model, \(S=(0,0)\), corresponds to target \(T=(N,0)\) in the positive-coordinate model and remains open for arbitrary odd coefficients.

## 2. Local valuation lemma

Fix a prime \(p\mid N\), and set \(e_i=v_p(t_i)\). Since \(N\) is squarefree,
\[
v_p(N)=1.
\]
The curve equations imply
\[
e_i+v_p(1-t_i^2)-1=2v_p(\eta_i). \tag{2}
\]
Consequently:

- if \(e_i>0\), then \(v_p(1-t_i^2)=0\), and (2) forces \(e_i\) odd;
- if \(e_i<0\), then \(v_p(1-t_i^2)=2e_i\), and (2) forces \(3e_i-1\) even, so \(e_i\) is odd;
- if \(e_i=0\), then \(v_p(1-t_i^2)\) is a positive odd integer.

**Lemma.** Exactly two of \(e_1,e_2,e_3\) cannot be nonzero.

**Proof.** Suppose, after relabeling, \(e_3=0\) and \(e_1,e_2\ne0\). The valuations of the three terms in
\[
t_1t_2+t_1t_3+t_2t_3=1
\]
are
\[
e_1+e_2,\qquad e_1,\qquad e_2.
\]
There are three sign possibilities.

1. If \(e_1,e_2>0\), all three valuations are positive. Their sum cannot equal \(1\).
2. If \(e_1,e_2<0\), then \(e_1+e_2\) is the unique minimum and is negative. A sum with a unique term of minimum \(p\)-adic valuation has that valuation, again impossible.
3. If \(e_1<0<e_2\), then \(e_1\) is the unique minimum and is negative. The case \(e_2<0<e_1\) is symmetric.

This proves the lemma. \(\square\)

## 3. The square-class contradiction

By (1),
\[
e_1+e_2+e_3=v_p(q)\equiv0\pmod2. \tag{3}
\]
Every nonzero \(e_i\) is odd by (2). Therefore the number of nonzero \(e_i\) must be even.

There are only four possible cardinalities for the set of nonzero valuations: \(0,1,2,3\). Equation (3) leaves \(0\) or \(2\), and the local valuation lemma excludes \(2\). Hence
\[
e_1=e_2=e_3=0. \tag{4}
\]

If \(p\) is odd, the third case of (2) gives
\[
v_p(1-t_i^2)>0,
\]
so each \(t_i\) reduces to a sign \(\epsilon_i\in\{1,-1\}\) modulo \(p\). Reducing the compatibility equation gives
\[
\epsilon_1\epsilon_2+
\epsilon_1\epsilon_3+
\epsilon_2\epsilon_3\equiv1\pmod p.
\]
For three signs, the left side is either \(3\) or \(-1\). Neither is congruent to \(1\) modulo an odd prime, since that would force \(p\mid2\). This contradiction proves that no odd prime divides \(N\).

Since \(N\) is squarefree,
\[
N\in\{1,2\}. \tag{5}
\]

## 4. Final exclusion

A positive cuboid configuration contains rational points on \(D_N\) with \(0<t_i<1\). Under the isomorphism \(D_N\simeq E_N\), each such point is non-torsion. But \(N=1\) and \(N=2\) are not congruent numbers (Fermat's classical theorem), so \(E_1(\mathbb Q)\) and \(E_2(\mathbb Q)\) have rank zero and contain no such point. This contradicts (5).

Therefore the all-odd relation with Kummer target \(O\) is impossible. \(\square\)

## 5. Verification and relation to prior work

The companion script all_odd_kummer_O_branch_audit.py exhaustively checks the parity/valuation case split in a finite box and checks the sign-residue obstruction for odd primes up to a fixed bound. The mathematical proof is the valuation argument above; the finite audit is only an independent consistency check.

The cuboid-to-\(D_N\) correspondence and the rank-at-least-two theorem are due to the existing literature; see Asiryan, *On the Rank Condition for Perfect Cuboids* (2026), especially the configuration definition and Theorem 1. Fermat's non-congruence of 1 and 2 is classical; a modern exposition is Keith Conrad, *The Congruent Number Problem*, Theorem 2.1.

A targeted search did not locate this Kummer-target elimination in the cited rank-condition paper or the searched cuboid literature. The novelty claim is limited to this branch-specific argument and is provisional; it is not a claim that the underlying valuation techniques are new.

**Remaining case:** the all-odd Kummer target \(T=(N,0)\) is not addressed by this theorem. The result does not eliminate rank-two relations with a different odd-index set or prove perfect-cuboid nonexistence.


## Cross-program links (second-generation)

THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md concerns a separate Sharipov polynomial and must not be conflated with this rank-zero branch; FINITE_PRIME_ROOT_SIEVE_LIMITATION_2026-12-09.md limits a different local-root sieve; RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md provides the broader parity taxonomy.
