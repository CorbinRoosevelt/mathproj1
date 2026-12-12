# 69. Uniform scalar-integrality criterion across all eight rank-one height/Kummer fibers

Date: 2026-12-12

## Main theorem

Let \(E/\mathbb Q\) have good ordinary reduction at an odd prime \(p\), with
\[
p\nmid \#E(\mathbb F_p).
\]
Assume that at every bad prime \(q\ne p\), the denominator of the rational component correction in the global p-adic height is a p-adic unit (it is enough that \(p\) not divide the exponent of the rational component group). Then, for the standard global p-adic height normalization,
\[
\log_p(E(\mathbb Q))\subset p\mathbb Z_p,
\qquad
h_p(E(\mathbb Q))\subset p\mathbb Z_p.
\]
For every non-torsion \(G\in E(\mathbb Q)\),
\[
\boxed{v_p\!\left(\frac{h_p(G)}{\log_p(G)^2}\right)\ge -1.}
\tag{1}
\]

The proof is local and does not require knowing a Mordell--Weil generator. Rank one is needed only to use this scalar as the coefficient in the global relation \(h_p(P)=\alpha_p\log_p(P)^2\) for every rational point.

If the chosen global height normalization is multiplied by \(p\), the lower bound improves by one. If it is divided by \(p\), the lower bound weakens to \(-2\), which still exceeds the \(-4\) coefficient budget used in the height-tail argument.

## Proof

### Elliptic logarithm

Let \(m\) be the order of the reduction of \(P\). Since \(m\mid\#E(\mathbb F_p)\), it is a p-adic unit. Then \([m]P\) lies in the formal group and
\[
\log_p(P)=m^{-1}\log_{\widehat E}([m]P).
\]
The formal logarithm has coefficients \(a_n/n\), with \(a_n\in\mathbb Z_p\). For a formal parameter \(t\in p\mathbb Z_p\), each term has valuation at least \(n-v_p(n)\ge1\). Thus \(\log_p(P)\in p\mathbb Z_p\). The case reducing to \(O\) is the same with \(m=1\).

### Local contribution at p

For a nonzero residue disk, Bianchi's sigma/division-polynomial identity expresses the full local height as
\[
\lambda_p(P)=-\frac{2}{m^2}
\log_p\!\left(\frac{\sigma_p^{(\gamma)}(mP)}{f_m(P)}\right),
\]
where \(m\) kills the reduced point. The quotient is a p-adic unit after cancellation, so its p-adic logarithm is in \(p\mathbb Z_p\). On the disk reducing to \(O\), use \(\sigma(t)=tS(t)\) with \(S(t)\in1+t\mathbb Z_p[[t]]\) and the standard branch \(\log_p(p)=0\); the logarithm of every nonzero \(t\in\mathbb Q_p\) is also in \(p\mathbb Z_p\). Hence the local p-height contribution is p-integral with one factor of p.

### Bad primes

For \(q\ne p\), the local height \(\lambda_q(P)\) is rational with denominator supported on the component-group exponent and fixed factors such as 2 and 12. Under the stated hypothesis it lies in \(\mathbb Z_p\). But
\[
\log_p(q)\in p\mathbb Z_p
\]
for every rational prime \(q\ne p\), because \(q\in\mathbb Z_p^\times\) and the p-adic logarithm kills its Teichmüller part. Thus every bad-prime summand \(\lambda_q(P)\log_p(q)\) lies in \(p\mathbb Z_p\). Summing the local terms proves \(h_p(P)\in p\mathbb Z_p\), and (1) follows.

## Verification for the eight rank-one rows in Table (14)

The eight fibers, their rank-one quotient pairs, and their sieve primes are exactly those in Cipollini's Table (14). We independently checked all 38 curve/prime combinations by direct finite-field point counts and exact discriminant arithmetic.

In the table below, each entry is \(\#E(\mathbb F_p)/a_p\), where \(a_p=p+1-\#E(\mathbb F_p)\). Every entry has \(p\nmid\#E(\mathbb F_p)\) and \(a_p\not\equiv0\pmod p\), so every reduction is good ordinary and the logarithm/sigma multiplication index is prime to p.

| Fiber | p | Quotient data: \(E:\#E/a_p\) |
|---|---:|---|
| (38,29) | 11 | UV: 8/4; UW: 16/−4 |
| (38,29) | 13 | UV: 16/−2; UW: 16/−2 |
| (41,18) | 11 | UW: 8/4; VW: 16/−4 |
| (41,18) | 13 | UW: 16/−2; VW: 16/−2 |
| (64,49) | 11 | UV: 8/4; VW: 8/4 |
| (64,55) | 13 | UV: 16/−2; A: 16/−2 |
| (64,55) | 19 | UV: 16/4; A: 24/−4 |
| (73,64) | 11 | UV: 8/4; A: 16/−4 |
| (73,64) | 17 | UV: 24/−6; A: 24/−6 |
| (73,64) | 19 | UV: 24/−4; A: 16/4 |
| (73,64) | 37 | UV: 48/−10; A: 48/−10 |
| (73,64) | 41 | UV: 40/2; A: 40/2 |
| (73,64) | 43 | UV: 40/4; A: 48/−4 |
| (74,3) | 13 | UV: 16/−2; VW: 16/−2 |
| (92,13) | 11 | UW: 8/4; VW: 16/−4 |
| (92,13) | 17 | UW: 16/2; VW: 16/2 |
| (92,13) | 19 | UW: 24/−4; VW: 16/4 |
| (100,59) | 11 | UW: 16/−4; VW: 8/4 |
| (100,59) | 19 | UW: 16/4; VW: 24/−4 |

The 38 rows all pass:
- the displayed cubic discriminant is nonzero modulo \(p\);
- the point count is not divisible by \(p\);
- the trace is not divisible by \(p\) (ordinary reduction).

### Component-group denominator check

For the two-root quotient \(E_{AB}:y^2=x(x+A^2)(x+B^2)\), at odd bad primes the multiplicative indices are
\[
4v_q(A),\quad 4v_q(B),\quad 2v_q(A^2-B^2).
\]
For the two \(E_A\) rows, the odd bad primes divide one of the three pairwise root differences; no odd prime divides two such differences, so the reduction is multiplicative and the index is twice the valuation of that difference.

Across all eight rows and all quotient curves, the odd-prime multiplicative indices are only
\[
\{2,4,8\}.
\]
In particular, none is divisible by any sieve prime (all sieve primes are at least 11).

At 2, direct invariant calculations for every quotient used give
\[
v_2(c_4)=4,\qquad v_2(\Delta)\in\{12,16,32\}.
\]
If \(v_2(j)\ge0\), reduction is potentially good and the geometric component group has order at most 4. If \(v_2(j)<0\), reduction is potentially multiplicative and the possible positive minimal discriminant valuations are:
- raw valuation 16: \(16,4\);
- raw valuation 32: \(32,20,8\).

If the reduction is actually multiplicative, its component-group order divides the corresponding minimal discriminant valuation in these lists; if it is additive potentially multiplicative (type \(I_n^*\)), its component group is 2-primary of order at most 4. None of the listed integers is divisible by any sieve prime \(11,13,17,19,37,41,43\). Thus the component-correction denominators at every bad prime are p-adic units for every row.

## Consequence

The scalar bound (1) is therefore available simultaneously for all eight rank-one height/Kummer fibers and all 38 curve/prime applications in Table (14), under the standard global height normalization. It removes the need to recover or numerically evaluate the eight pairs of rank-one generators merely to prove the sufficient \(v_p(\alpha)\ge-4\) hypothesis.

The remaining normalization check is finite and explicit: confirm that the companion's \(h_p\) differs from the standard global decomposition by the documented factor (the cited Bianchi/Harvey convention is \(\pm2p\), which only improves the bound), rather than by an unrecorded negative power of \(p\). No exact scalar value is claimed.

## Reproducibility

- [scripts/check_rank1_height_scalar_integrality.py](../scripts/check_rank1_height_scalar_integrality.py) checks all 38 point-count, ordinary/good-reduction, odd-component-index, and 2-adic index assertions using exact integer arithmetic.
- [docs/68](68_p_integrality_bound_for_rank_one_height_scalar.md) gives the representative (38,29) specialization and the arithmetic factorizations.
- The source rank-one quotient/primes list is Cipollini, Table (14), lines 656–671 of the paper.


### Good reduction of the genus-five source curves

For each of the 19 fiber/prime pairs in Table (14), we also checked
\[
p\nmid UVW,\qquad U^2,V^2,W^2\text{ pairwise distinct modulo }p.
\]
Thus the three double covers defining the genus-five fiber have six distinct branch values modulo p, so the source curve has good reduction at every sieve prime used in these eight rows. This makes the finite affine quotient maps integral maps between smooth models; ramification at branch points does not spoil pullback of an integral unit. These 19 checks are included in the same script.
