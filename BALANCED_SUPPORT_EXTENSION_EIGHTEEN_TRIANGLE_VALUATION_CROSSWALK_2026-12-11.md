# Balanced ordinary-atom correction to the eighteen-triangle valuation law

**Date:** 2026-12-11  
**Type:** cross-theorem scan and exact prime-local extension.  
**Status:** hand-proved consequence of M-139/M-142/M-153/M-171. This is a real omitted stratum in the *domain* of M-172, not a contradiction to M-172 and not a new cuboid obstruction.

## 1. Question found by scanning the theorem sequence

The early physical-support theorems (M-75, M-83, M-107) organize odd primes by singleton or two-coordinate support and valuation leader. The later nine-network results (M-139, M-142, M-163, M-167, M-172) combine all nine primitive triangle areas and all nine primitive triangle hypotenuses. M-172 obtains the compact law
\[
v_p(\Pi_{18})=6\max(r,s)+\min(r,s)
\]
on every *two-coordinate atom prime in* \(N_{\rm odd}\).

But M-153/M-171 separately identify balanced ordinary-edge primes: a prime can divide an ordinary atom, have equal valuations on its two edge endpoints, and also divide the corresponding normalized face hypotenuse \(x_E,x_F,\) or \(x_G\). Such a prime is not in \(N_{\rm odd}\), because the sum of its two endpoint valuations is even.

This suggests the question:

> Does M-172's \(6\max+\min\) formula extend unchanged to all odd primes on two-coordinate physical atoms, including balanced primes, or is there an additional term when the atom prime also divides its normalized face hypotenuse?

**Answer:** it does not extend unchanged. There is an exact correction, and it is precisely the balanced-overlap contribution isolated by M-171.

## 2. Notation and exact result

Let \(\Pi_A\) be the product of the nine primitive triangle areas, \(\Pi_H\) the product of the nine primitive triangle hypotenuses, and \(\Pi_{18}=\Pi_A\Pi_H\).

Take an odd prime \(p\) on the ordinary atom \(v=\gcd(A,B)\), with the cyclic cases \((u,x_F)\) and \((e,x_G)\) understood. Suppose it is balanced:
\[
v_p(A)=v_p(B)=c>0.
\]
There are two cases.

1. If \(p\nmid x_E\), then \(p\) divides no primitive hypotenuse, and M-142's nine-area valuation profile gives
\[
\boxed{v_p(\Pi_{18})=v_p(\Pi_A)=7c.}
\]
This agrees with the formal endpoint expression \(6\max(c,c)+\min(c,c)=7c\).

2. If \(p\mid x_E\), put \(\alpha=v_p(x_E)>0\). M-171 proves the nine-area valuation vector, in its fixed ordering, is
\[
(0,c,c,c,c,c+\alpha,0,0,2c),
\]
whose entries sum to \(7c+\alpha\). Exactly three primitive hypotenuses are divisible by \(p\), namely \(F_C,h_A,h_B\), each to exponent \(\alpha\). Hence
\[
v_p(\Pi_H)=3\alpha
\]
and therefore
\[
\boxed{v_p(\Pi_{18})=7c+4\alpha.}
\]
Equivalently, relative to the naive \(6\max+\min=7c\) extension, the exact defect is
\[
\boxed{4v_p(x_E).}
\]
The same formula holds cyclically for \(p\mid u,x_F\) or \(p\mid e,x_G\).

Thus the uniform extension to balanced ordinary-atom primes is
\[
v_p(\Pi_{18})=7c+4\alpha,
\]
where \(\alpha=0\) in the no-overlap case. The proposed uncorrected extension is a **false positive** exactly when one forgets the possible atom/normalized-hypotenuse overlap.

## 3. Proof and relation to M-172

For \(p\mid v,x_E\), M-171 proves that the nine area valuations are
\[
(0,c,c,c,c,c+\alpha,0,0,2c),
\]
and that the only nonzero hypotenuse valuations are those of \(F_C,h_A,h_B\), all equal to \(\alpha\). Summing the area vector gives \(7c+\alpha\); summing the hypotenuse vector gives \(3\alpha\). Their sum is \(7c+4\alpha\). This is an exact valuation calculation, not a search observation.

Why does this not contradict M-172? Its local assertion is explicitly restricted to \(p\mid N_{\rm odd}\). On a balanced ordinary atom, the two endpoint valuations are \(c,c\), so the prime has valuation \(2c\) in the product \(ABCD\), and is absent from \(N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2))\). M-172 makes no claim about this prime. M-153 and M-154 show that the overlap is possible for Euler bricks and is locally transparent to the two square conditions; they do not show it occurs in a perfect cuboid.

This is also consistent with M-171's correction factor \(\mathcal B\): its exponent at this prime is
\[
12\min(c,\alpha)+3\min(2c,\alpha).
\]
That is the correction to the *81-entry cross-gcd energy*, not the correction to \(\Pi_{18}\). The latter is the simpler \(4\alpha\) because it is just the sum of the nine-area and nine-hypotenuse valuations. Keeping these two corrections distinct is important.

## 4. Concrete Euler-brick check (not a perfect cuboid)

M-153 supplies the primitive Euler brick
\[
(A,B,C)=(85,720,132),\qquad (E,F,G)=(725,157,732).
\]
Here \(v=\gcd(85,720)=5\), \(q_C=1\), and \(x_E=E/(vq_C)=145\). Thus for \(p=5\),
\[
c=v_5(v)=1,\qquad \alpha=v_5(x_E)=1.
\]
The formula predicts
\[
v_5(\Pi_{18})=7+4=11.
\]
The naive endpoint formula predicts only 7. This brick has non-square space diagonal, so it verifies the Euler-brick local profile only; it is not a counterexample to a perfect-cuboid theorem.

## 5. Literature check

The targeted search looked for the exact nine-triangle area/hypotenuse aggregate valuation and for a balanced ordinary-atom/normalized-face-hypotenuse correction. The inspected literature provides adjacent constraints, not this 18-object valuation formula:

- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), treats divisibility and prime factors of the seven physical lengths, but not the normalized nine-triangle area/hypotenuse product: https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026), studies the master-tuple norm and its prime blockers, with extensive factorization data, but does not state this balanced-overlap correction to the 18-object product: https://arxiv.org/abs/2605.00573
- Leech, *A Remark on Rational Cuboids* (1981), develops common Pythagorean and rational-cuboid constructions, not the present normalized area/hypotenuse valuation aggregate: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/26C1C29173FCB3E94C343C4ED8669FB3/S0008439500063608a.pdf/div-class-title-a-remark-on-rational-cuboids-div.pdf

No exact external statement was located in this targeted search. This is a negative result relative to the inspected sources, not an exhaustive priority search. The local valuation calculation itself is elementary and is not claimed as a new standalone number-theoretic principle.

## 6. Finding and scope

- **Real pattern:** the 18-object product has an exact balanced-prime extension, with the overlap defect \(4\alpha\).
- **False positive rejected:** the M-172 formula cannot be promoted unchanged from \(N_{\rm odd}\) to all ordinary-atom primes.
- **No conflict:** M-172 is correct on its stated odd-squarefree-support domain.
- **No global conclusion:** M-153/M-154's Euler-brick/local results do not establish global realizability in a perfect cuboid or exclude the balanced stratum under the integral space-diagonal condition.
- **No E1 or nonexistence result** follows.

The useful cross-network lesson is that M-172's clean valuation law is supported by an odd-support parity hypothesis; once that hypothesis is dropped, M-171's balanced-overlap channel must be carried explicitly.
