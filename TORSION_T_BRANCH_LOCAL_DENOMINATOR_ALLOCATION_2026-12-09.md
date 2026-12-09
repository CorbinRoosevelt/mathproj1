# Prime-by-prime denominator allocation in the all-odd torsion-T branch

**Date:** 2026-12-09  
**Branch:** \`research/internet-update-2026-12-09\`  
**Status:** proved local restriction; not a cuboid nonexistence result.

## 1. Setting

Assume a positive rational cuboid configuration in the normalized coordinates
\[
N\eta_i^2=t_i(1-t_i^2),\qquad 0<t_i<1,
\]
\[
t_1t_2+t_1t_3+t_2t_3=1,
\]
where \(N\) is squarefree. In the all-odd rank-two relation branch with Kummer torsion target \(T=(N,0)\), the corrected Kummer calculation gives
\[
[t_1t_2t_3]=[N]\quad\text{in }\mathbb Q^*/\mathbb Q^{*2}.
\]
Write \(q=t_1t_2t_3\). Thus
\[
q/N\in\mathbb Q^{*2}.
\]

The result below uses only these displayed equations and square-class condition. In particular, it applies to every rational triple satisfying them, whether or not it comes from a rank-two relation beyond the stated Kummer consequence.

## 2. The local allocation theorem

**Theorem.** Let \(p\) be any prime divisor of \(N\), and put
\[
e_i=v_p(t_i)\in\mathbb Z.
\]
Then:

1. Each \(e_i\) is either zero or an odd integer.
2. Exactly two of \(e_1,e_2,e_3\) cannot be negative.
3. If all three \(e_i\) are nonnegative, exactly one is positive and the other two are zero.

Equivalently, for each \(p\mid N\), the number of reduced denominators among \(t_1,t_2,t_3\) divisible by \(p\) is \(0\), \(1\), or \(3\), never \(2\). In the zero-denominator case, \(p\) divides the reduced numerator of exactly one \(t_i\), to an odd exponent. Every denominator occurrence has odd exponent as well.

### Proof

Fix \(p\mid N\), so \(v_p(N)=1\). Since
\[
\frac{t_i(1-t_i^2)}{N}=\eta_i^2,
\]
we have
\[
v_p(t_i)+v_p(1-t_i^2)-1\equiv0\pmod2. \tag{1}
\]

Set \(e_i=v_p(t_i)\).

- If \(e_i>0\), then \(v_p(1-t_i^2)=0\), so (1) gives \(e_i\equiv1\pmod2\).
- If \(e_i<0\), then \(v_p(1-t_i^2)=2e_i\), so (1) gives \(3e_i-1\equiv0\pmod2\), hence \(e_i\) is odd.
- If \(e_i=0\), (1) says \(v_p(1-t_i^2)\) is odd.

This proves assertion 1 for every nonzero \(e_i\). Also, because \(q/N\) is a rational square,
\[
e_1+e_2+e_3-1\equiv0\pmod2,
\]
so
\[
e_1+e_2+e_3\equiv1\pmod2. \tag{2}
\]

For assertion 2, suppose exactly two valuations are negative. Relabel so
\[
e_1\le e_2<0\le e_3.
\]
Then
\[
e_1+e_2<e_1+e_3,\qquad e_1+e_2<e_2+e_3.
\]
Consequently, among the three summands
\[
t_1t_2,\quad t_1t_3,\quad t_2t_3
\]
in the compatibility equation, \(t_1t_2\) has a unique strictly smallest \(p\)-adic valuation. In a nonarchimedean valuation, a sum with a unique term of minimal valuation has that same valuation. Hence
\[
v_p(t_1t_2+t_1t_3+t_2t_3)=e_1+e_2<0,
\]
contradicting the fact that this sum equals \(1\). Thus exactly two negative valuations are impossible.

Finally suppose all \(e_i\ge0\). If all three were positive, every term \(t_it_j\) would have positive valuation, so their sum could not equal \(1\). Thus at least one \(e_i=0\). By (2), the number of positive \(e_i\) is odd. It cannot be three, so it is exactly one. The other two valuations are zero. This proves assertion 3 and the equivalent numerator/denominator formulation. \(\square\)

## 3. Consequences for reduced fractions

Write \(t_i=a_i/b_i\) in lowest terms with \(a_i,b_i>0\). For each \(p\mid N\), the theorem gives exactly these possibilities:

- \(p\) divides none of \(b_1,b_2,b_3\); then it divides exactly one numerator \(a_i\), to an odd exponent.
- \(p\) divides exactly one denominator \(b_i\), to an odd exponent.
- \(p\) divides all three denominators, to odd exponents in each.

In particular,
\[
\operatorname{rad}\gcd(b_1,b_2,N)
=\operatorname{rad}\gcd(b_1,b_3,N)
=\operatorname{rad}\gcd(b_2,b_3,N).
\]
This equality concerns only primes dividing \(N\); primes outside \(N\) are not constrained by the parity part of the theorem.

The theorem is useful as an exact sieve on candidate rational triples: for each prime of \(N\), a denominator pattern with precisely two occurrences is impossible before any elliptic-curve rank computation or search over the residual quartic.

## 4. Verification

The proof is valuation-theoretic and applies to every prime, including \(p=2\). The companion script
\`torsion_t_branch_local_valuation_audit.py\`
independently checks the parity deductions and exhaustively checks the resulting valuation-pattern classification in a finite box. The finite enumeration is a consistency audit, not a substitute for the proof above.

## 5. Scope and novelty caution

This is a branch-specific local restriction, not an exclusion of the all-odd \(T\)-branch and not a proof that perfect cuboids do not exist. It does not force any prime divisor of \(N\) into a particular congruence class.

A targeted search of the recent perfect-cuboid literature and older rational-cuboid parameter work did not locate this exact statement in the \(t_i\)-coordinates used here. That search is not exhaustive, so the repository records it as a new derived lemma in this project, not as a definitive priority claim. Related background includes:

- V. Asiryan, *On the Rank Condition for Perfect Cuboids*, arXiv:2610.10643 (2026): https://arxiv.org/abs/2610.10643
- V. Asiryan, *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, arXiv:2609.38650 (2026): https://arxiv.org/abs/2609.38650
- I. Korec, *Lower Bounds for Perfect Rational Cuboids*, Mathematica Slovaca 42 (1992), 565–582: https://dml.cz/handle/10338.dmlcz/132903

The result is compatible with the known open status of the perfect-cuboid problem.
