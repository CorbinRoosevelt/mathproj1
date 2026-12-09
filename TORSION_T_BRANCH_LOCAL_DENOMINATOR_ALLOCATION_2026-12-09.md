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
4. If \(p\equiv3\pmod4\), exactly one \(e_i\) is nonzero. The other two coordinates are \(p\)-adic units. If the nonzero valuation is positive, those two units are congruent to the same sign \(\pm1\pmod p\); if it is negative, they are congruent to opposite signs.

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

## 4. The prime \(2\) and all primes where \(-1\) is not a square

The same local square-class argument also applies at \(p=2\), because
\(-1\) is not a square in \(\mathbb Q_2\).

**Corollary.** For every prime \(p\mid N\) such that
\[
p=2\quad\text{or}\quad p\equiv3\pmod4,
\]
exactly one of \(v_p(t_1),v_p(t_2),v_p(t_3)\) is nonzero.

For odd \(p\equiv3\pmod4\), the two unit coordinates have the same sign modulo \(p\) when the nonzero valuation is positive, and opposite signs when it is negative, as proved in §4 below. At \(p=2\), the same-sign distinction is not meaningful modulo 2.

**Proof.** The proof in §4 below that all three valuations cannot be nonzero used only that \(-1\) is not a square in the local field: multiplying the three individual square conditions and dividing by the square condition for \(q/N\) shows that \((-1)^m\) must be a local square, where \(m\) is the number of negative valuations. Compatibility and the unique-minimum valuation argument force \(m\) to be odd if all three valuations are nonzero. This contradicts nonsquareness of \(-1\) in \(\mathbb Q_2\), as well as in \(\mathbb Q_p\) for \(p\equiv3\pmod4\). Thus at least one valuation is zero. Their sum is odd, so the number of nonzero valuations is odd; with at least one zero among three, it must be exactly one. \(\square\)

## 5. A global denominator divisibility bound

This local allocation has a global consequence in the original rational coordinates.

Write each parameter in lowest terms:
\[
t_i=\frac{a_i}{b_i},\qquad 0<a_i<b_i,\qquad
\gcd(a_i,b_i)=1.
\]
Define
\[
D_i=b_jb_k-a_ja_k,\qquad
S_i=b_jb_k+a_ja_k,
\qquad \{i,j,k\}=\{1,2,3\}.
\]
All six integers are positive.

Let
\[
N_{\mathrm{ns}}=
\prod_{\substack{p\mid N\\p=2\ \text{or}\ p\equiv3\pmod4}}p
\]
be the squarefree part of \(N\) supported on primes at which \(-1\) is not a local square.

**Theorem.** In the all-odd torsion-\(T\) branch,
\[
\boxed{\quad
N_{\mathrm{ns}}\ \mid\
\prod_{i=1}^3(D_iS_i)
=
\prod_{i=1}^3
\left((b_jb_k)^2-(a_ja_k)^2\right).
\quad}
\]
In particular, with \(H=b_1b_2b_3\),
\[
\boxed{N_{\mathrm{ns}}<H^4.}
\]

### Proof

Fix an odd prime \(p\mid N\) with \(p\equiv3\pmod4\). By the preceding corollary, there is a unique index \(i\) with \(v_p(t_i)\ne0\); the other two parameters \(t_j,t_k\) are \(p\)-adic units.

If \(v_p(t_i)>0\), compatibility gives
\[
t_jt_k+t_i(t_j+t_k)=1,
\]
hence \(t_jt_k\equiv1\pmod p\). Therefore
\[
a_ja_k\equiv b_jb_k\pmod p,
\]
so \(p\mid D_i\).

If \(v_p(t_i)<0\), the residue refinement in §4 gives
\(t_jt_k\equiv-1\pmod p\). Therefore
\[
a_ja_k\equiv-b_jb_k\pmod p,
\]
so \(p\mid S_i\).

For \(p=2\), the unique nonzero valuation again leaves \(t_j,t_k\) odd 2-adic units. Thus their reduced numerators and denominators are all odd, so \(D_i=b_jb_k-a_ja_k\) is even and \(2\mid D_i\). This argument works whether the nonzero valuation is positive or negative.

Thus every prime dividing \(N_{\mathrm{ns}}\) divides at least one of the six integers \(D_i,S_i\). Since \(N\) is squarefree, these distinct primes together divide their product, proving the divisibility. Finally,
\[
0<D_iS_i=(b_jb_k)^2-(a_ja_k)^2<(b_jb_k)^2.
\]
Multiplying over \(i=1,2,3\) gives
\[
0<\prod_iD_iS_i<(b_1b_2b_3)^4=H^4,
\]
and hence \(N_{\mathrm{ns}}<H^4\). \(\square\)

This gives a denominator-height lower bound
\[
H>N_{\mathrm{ns}}^{1/4}.
\]
It is a restriction on the nonresidue-prime part of \(N\), not on primes \(p\equiv1\pmod4\). It does not give an absolute bound on \(N\), since the rational denominators may grow.

## 4. The prime \(2\) and all primes where \(-1\) is not a square

The same local square-class argument also applies at \(p=2\), because
\(-1\) is not a square in \(\mathbb Q_2\).

**Corollary.** For every prime \(p\mid N\) such that
\[
p=2\quad\text{or}\quad p\equiv3\pmod4,
\]
exactly one of \(v_p(t_1),v_p(t_2),v_p(t_3)\) is nonzero.

For odd \(p\equiv3\pmod4\), the two unit coordinates have the same sign modulo \(p\) when the nonzero valuation is positive, and opposite signs when it is negative, as proved in §4 below. At \(p=2\), the same-sign distinction is not meaningful modulo 2.

**Proof.** The proof in §4 below that all three valuations cannot be nonzero used only that \(-1\) is not a square in the local field: multiplying the three individual square conditions and dividing by the square condition for \(q/N\) shows that \((-1)^m\) must be a local square, where \(m\) is the number of negative valuations. Compatibility and the unique-minimum valuation argument force \(m\) to be odd if all three valuations are nonzero. This contradicts nonsquareness of \(-1\) in \(\mathbb Q_2\), as well as in \(\mathbb Q_p\) for \(p\equiv3\pmod4\). Thus at least one valuation is zero. Their sum is odd, so the number of nonzero valuations is odd; with at least one zero among three, it must be exactly one. \(\square\)

## 5. A global denominator divisibility bound

This local allocation has a global consequence in the original rational coordinates.

Write each parameter in lowest terms:
\[
t_i=\frac{a_i}{b_i},\qquad 0<a_i<b_i,\qquad
\gcd(a_i,b_i)=1.
\]
Define
\[
D_i=b_jb_k-a_ja_k,\qquad
S_i=b_jb_k+a_ja_k,
\qquad \{i,j,k\}=\{1,2,3\}.
\]
All six integers are positive.

Let
\[
N_{\mathrm{ns}}=
\prod_{\substack{p\mid N\\p=2\ \text{or}\ p\equiv3\pmod4}}p
\]
be the squarefree part of \(N\) supported on primes at which \(-1\) is not a local square.

**Theorem.** In the all-odd torsion-\(T\) branch,
\[
\boxed{\quad
N_{\mathrm{ns}}\ \mid\
\prod_{i=1}^3(D_iS_i)
=
\prod_{i=1}^3
\left((b_jb_k)^2-(a_ja_k)^2\right).
\quad}
\]
In particular, with \(H=b_1b_2b_3\),
\[
\boxed{N_{\mathrm{ns}}<H^4.}
\]

### Proof

Fix an odd prime \(p\mid N\) with \(p\equiv3\pmod4\). By the preceding corollary, there is a unique index \(i\) with \(v_p(t_i)\ne0\); the other two parameters \(t_j,t_k\) are \(p\)-adic units.

If \(v_p(t_i)>0\), compatibility gives
\[
t_jt_k+t_i(t_j+t_k)=1,
\]
hence \(t_jt_k\equiv1\pmod p\). Therefore
\[
a_ja_k\equiv b_jb_k\pmod p,
\]
so \(p\mid D_i\).

If \(v_p(t_i)<0\), the residue refinement in §4 gives
\(t_jt_k\equiv-1\pmod p\). Therefore
\[
a_ja_k\equiv-b_jb_k\pmod p,
\]
so \(p\mid S_i\).

For \(p=2\), the unique nonzero valuation again leaves \(t_j,t_k\) odd 2-adic units. Compatibility modulo 2 gives \(t_jt_k\equiv1\pmod2\), so \(2\mid D_i\).

Thus every prime dividing \(N_{\mathrm{ns}}\) divides at least one of the six integers \(D_i,S_i\). Since \(N\) is squarefree, these distinct primes together divide their product, proving the divisibility. Finally,
\[
0<D_iS_i=(b_jb_k)^2-(a_ja_k)^2<(b_jb_k)^2.
\]
Multiplying over \(i=1,2,3\) gives
\[
0<\prod_iD_iS_i<(b_1b_2b_3)^4=H^4,
\]
and hence \(N_{\mathrm{ns}}<H^4\). \(\square\)

This gives a denominator-height lower bound
\[
H>N_{\mathrm{ns}}^{1/4}.
\]
It is a restriction on the nonresidue-prime part of \(N\), not on primes \(p\equiv1\pmod4\). It does not give an absolute bound on \(N\), since the rational denominators may grow.

## 7. Verification

The local statements are proved by valuations; the companion scripts `torsion_t_branch_local_valuation_audit.py` and `torsion_t_branch_denominator_divisibility_audit.py` provide finite consistency checks. The latter enumerates exact rational triples satisfying compatibility and checks the product identity and strict height bound. These computations are audits, not substitutes for the proofs.

## 8. Scope and novelty caution

This is a branch-specific restriction, not an exclusion of the all-odd T-branch and not a proof that perfect cuboids do not exist. It gives a lower bound on the product of the denominators in terms of the part of N supported on 2 and primes 3 modulo 4, but gives no absolute bound on N.

Korec's 1992 Lemma 3.5(i) gives related pairwise-coprimality restrictions in a different integer parameterization when the body diagonal has a prime factor. The targeted search did not locate the local one-nonzero-valuation theorem for primes where -1 is a nonsquare, or the resulting global divisibility statement for N_ns, in this positive t_i model. This is a provisional novelty assessment, not a priority claim; the search is not exhaustive. Related background includes:

- V. Asiryan, *On the Rank Condition for Perfect Cuboids*, arXiv:2610.10643 (2026): https://arxiv.org/abs/2610.10643
- V. Asiryan, *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, arXiv:2609.38650 (2026): https://arxiv.org/abs/2609.38650
- I. Korec, *Lower Bounds for Perfect Rational Cuboids*, Mathematica Slovaca 42 (1992), 565–582: https://dml.cz/handle/10338.dmlcz/132903

The result is compatible with the known open status of the perfect-cuboid problem.


## 4. A sharper restriction at primes \(p\equiv3\pmod4\)

The local theorem has a useful quadratic-residue refinement.

**Corollary.** If \(p\mid N\) is an odd prime with \(p\equiv3\pmod4\), exactly one of \(v_p(t_1),v_p(t_2),v_p(t_3)\) is nonzero. The other two valuations are zero. Moreover:

- If the nonzero valuation is positive, the two \(p\)-adic unit coordinates are congruent to the same sign, either both \(1\) or both \(-1\), modulo \(p\).
- If the nonzero valuation is negative, the two \(p\)-adic unit coordinates are congruent to opposite signs modulo \(p\), and their sum has valuation equal to the negative of the nonzero valuation.

**Proof.** Suppose first that all three \(e_i\) are nonzero. Write
\[
t_i=p^{e_i}\alpha_i,\qquad \alpha_i\in\mathbb Z_p^\times,\qquad n=N/p\in\mathbb Z_p^\times.
\]
For \(e_i>0\), the unit part of \(t_i(1-t_i^2)/N\), after removing its even power of \(p\), is \(\alpha_i/n\). For \(e_i<0\), it is \(-\alpha_i^3/n\). Since each quotient is a rational square, each of these unit classes is a square modulo \(p\).

The unit part of \(q/N\) is \(\alpha_1\alpha_2\alpha_3/n\), also a square modulo \(p\). Multiplying the three individual square classes and dividing by this last square class leaves
\[
(-1)^m\left(\frac{\prod_{e_i<0}\alpha_i}{n}\right)^2
\]
as a square modulo \(p\), where \(m=\#\{i:e_i<0\}\). Thus \((-1)^m\) is a quadratic residue modulo \(p\).

The compatibility equation rules out \(m=0\), since then all three terms have positive valuation. The denominator-allocation theorem rules out \(m=2\). Hence, when all \(e_i\ne0\), one has \(m=1\) or \(m=3\), so \(m\) is odd. If \(p\equiv3\pmod4\), then \(-1\) is a nonresidue, a contradiction. Therefore at least one \(e_i=0\).

By the parity relation \(e_1+e_2+e_3\equiv1\pmod2\), the number of nonzero \(e_i\) is odd. Since at least one is zero, exactly one is nonzero.

Let \(e_1\ne0\) and \(e_2=e_3=0\). For each unit coordinate, (1) in the proof of the theorem gives \(v_p(1-t_i^2)>0\), so
\[
t_2,t_3\equiv\pm1\pmod p.
\]
If \(e_1>0\), the term \(t_2t_3\) is the unique term of valuation zero in the compatibility equation, so \(t_2t_3\equiv1\pmod p\). Thus the two signs agree.

If \(e_1<0\), rewrite compatibility as
\[
t_1(t_2+t_3)=1-t_2t_3.
\]
The right side cannot be divisible by \(p\): if \(t_2t_3\equiv1\), then \(t_2,t_3\) have the same sign and \(t_2+t_3\) is a unit, making the left side have negative valuation. Hence \(t_2t_3\equiv-1\pmod p\), so the signs are opposite. The right side is then a unit, and the equality gives \(v_p(t_2+t_3)=-e_1\). \(\square\)

This refinement is specific to odd primes \(p\equiv3\pmod4\). It does not assert that such primes cannot divide \(N\).



## 7. Verification

The local statements are proved by valuations; the companion scripts `torsion_t_branch_local_valuation_audit.py` and `torsion_t_branch_denominator_divisibility_audit.py` provide finite consistency checks. The latter enumerates exact rational triples satisfying compatibility and checks the product identity and strict height bound. These computations are audits, not substitutes for the proofs.

## 8. Scope and novelty caution

This is a branch-specific restriction, not an exclusion of the all-odd T-branch and not a proof that perfect cuboids do not exist. It gives a lower bound on the product of the denominators in terms of the part of N supported on 2 and primes 3 modulo 4, but gives no absolute bound on N.

Korec's 1992 Lemma 3.5(i) gives related pairwise-coprimality restrictions in a different integer parameterization when the body diagonal has a prime factor. The targeted search did not locate the local one-nonzero-valuation theorem for primes where -1 is a nonsquare, or the resulting global divisibility statement for N_ns, in this positive t_i model. This is a provisional novelty assessment, not a priority claim; the search is not exhaustive. Related background includes:

- V. Asiryan, *On the Rank Condition for Perfect Cuboids*, arXiv:2610.10643 (2026): https://arxiv.org/abs/2610.10643
- V. Asiryan, *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, arXiv:2609.38650 (2026): https://arxiv.org/abs/2609.38650
- I. Korec, *Lower Bounds for Perfect Rational Cuboids*, Mathematica Slovaca 42 (1992), 565–582: https://dml.cz/handle/10338.dmlcz/132903

The result is compatible with the known open status of the perfect-cuboid problem.


