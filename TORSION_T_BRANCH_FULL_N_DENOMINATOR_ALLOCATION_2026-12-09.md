# Full prime allocation in the all-odd Kummer-T branch

**Date:** 2026-12-09  
**Branch:** research/internet-update-2026-12-09  
**Status:** proved local strengthening and denominator bound; not a cuboid nonexistence result.

## 1. Hypotheses

Let N be positive squarefree and suppose
\[
N\eta_i^2=t_i(1-t_i^2),\qquad 0<t_i<1,
\]
\[
t_1t_2+t_1t_3+t_2t_3=1.
\]
Assume the all-odd rank-two Kummer relation has target T=(N,0). In the positive coordinates, the Kummer map is
\[
\kappa(P_i)=
([N(1-t_i^2)],[2Nt_i(1-t_i)],[2N(1-t_i)]).
\]
For the 2-torsion point T, the second component uses the standard root-point convention in the full 2-descent map: at the root X=N it is represented by (N-0)(N-(-N))=2N^2, whose squareclass is [2]. It is not obtained by substituting X=N into the non-torsion formula [X-N].

Multiplying the three coordinates and setting the result equal to
\(\kappa(T)=([N],[2],[2N])\) gives
\[
[AB]=1,\qquad [qB]=[N],\qquad [B]=1,
\]
where
\[
q=t_1t_2t_3,\qquad
A=\prod_i(1+t_i),\qquad B=\prod_i(1-t_i).
\]
Consequently
\[
[q]=[N],\qquad A,B\in\mathbb Q^{*2}.
\]
Positivity of A and B means they are positive rational squares. Only A being a square and q/N being a square are needed for the prime-allocation theorem below.

## 2. Strengthened local allocation theorem

**Theorem.** For every prime p dividing N, exactly one of
\[
v_p(t_1),\quad v_p(t_2),\quad v_p(t_3)
\]
is nonzero. That nonzero valuation is odd. The other two coordinates are p-adic units.

This strengthens the earlier denominator-allocation result, which obtained the exactly-one conclusion only for p=2 or p congruent to 3 modulo 4, by using the additional square condition A in the all-odd Kummer-T branch.

**Proof.** Fix p dividing N, and write e_i=v_p(t_i). Since v_p(N)=1, the individual curve equations imply
\[
e_i+v_p(1-t_i^2)-1\equiv0\pmod2.
\]
If e_i>0, then v_p(1-t_i^2)=0, so e_i is odd. If e_i<0, then v_p(1-t_i^2)=2e_i, so 3e_i-1 is even and e_i is odd. If e_i=0, no parity assertion about e_i is needed.

The condition q/N in Q-squares gives
\[
e_1+e_2+e_3\equiv1\pmod2. \tag{1}
\]
Thus the number of nonzero e_i is odd: it is either one or three.

We show that all three cannot be nonzero. There are four sign patterns.

- If all three e_i>0, all three terms t_it_j have positive valuation, contradicting their sum being 1.
- If exactly two valuations are negative, say e_1,e_2<0<e_3, then e_1+e_2 is strictly smaller than both e_1+e_3 and e_2+e_3. Thus t_1t_2 is the unique term of least valuation in the compatibility sum, impossible.
- If exactly one valuation is negative, say e_1<0<e_2,e_3, then v_p(1+t_1)=e_1, while 1+t_2 and 1+t_3 are units. Hence v_p(A)=e_1, which is odd, contradicting that A is a square.
- If all three valuations are negative, then v_p(A)=e_1+e_2+e_3, a sum of three odd integers and therefore odd. This again contradicts that A is a square.

So at least one e_i is zero. In view of (1), the number of nonzero valuations is odd and cannot be three; it must be exactly one. Its valuation is odd by the individual curve equation. (square)

## 3. Sign allocation and a denominator product bound for the full N

Write each parameter in lowest terms:
\[
t_i=\frac{a_i}{b_i},\qquad 0<a_i<b_i,\qquad \gcd(a_i,b_i)=1.
\]
For {i,j,k}={1,2,3}, define
\[
D_i=b_jb_k-a_ja_k,\qquad
S_i=b_jb_k+a_ja_k.
\]
Then D_i,S_i are positive integers and
\[
D_iS_i=(b_jb_k)^2-(a_ja_k)^2<(b_jb_k)^2.
\]

The local allocation theorem immediately gives a stronger denominator-height bound than the D_iS_i divisibility alone.

**Theorem.**
\[
\boxed{N\mid\prod_{i=1}^3a_ib_i
=H a_1a_2a_3=qH^2.}
\]
In fact the squareclass condition \(q/N\in\mathbb Q^{*2}\) upgrades this divisibility to an exact square identity. If \(q/N=c^2\) with c positive rational, then
\[
\frac{qH^2}{N}=(cH)^2\in\mathbb Z.
\]
A rational number whose square is an integer is an integer, so \(\ell:=cH\in\mathbb Z_{>0}\), and
\[
\boxed{H a_1a_2a_3=qH^2=N\ell^2.}
\]
Thus the square root of \(qH^2/N\) is not merely rational: it is integral.

Moreover, the compatibility equation implies
\[
\boxed{H^2>3\sqrt3\,N.}
\]

**Proof.** For each prime p dividing N, exactly one valuation v_p(t_i) is nonzero. If it is positive, p divides the reduced numerator a_i; if it is negative, p divides the reduced denominator b_i. Thus every prime dividing the squarefree integer N divides the integer product \(\prod_i a_ib_i\), proving the divisibility.

Since \(H=b_1b_2b_3\) and \(q=t_1t_2t_3\), this product is \(H a_1a_2a_3=qH^2\). Put \(u=t_1t_2\), \(v=t_1t_3\), and \(w=t_2t_3\). Then u+v+w=1 and uvw=q^2. AM-GM gives
\[
q^2=uvw\le\frac1{27}.
\]
Equality would force u=v=w=1/3 and hence t_1=t_2=t_3=1/\sqrt3, impossible for rational t_i. Therefore \(q<1/(3\sqrt3)\). As N is a positive divisor of qH^2, we have
\[
N\le qH^2<\frac{H^2}{3\sqrt3},
\]
which is equivalent to \(H^2>3\sqrt3 N\). \(\square\)

**Theorem.** In the all-odd Kummer-T branch,
\[
N\mid\prod_{i=1}^3D_iS_i
=\prod_{i=1}^3\bigl((b_jb_k)^2-(a_ja_k)^2\bigr).
\]
Consequently, with H=b_1b_2b_3,
\[
N<H^4,\qquad H>N^{1/4}.
\]

**Proof.** Fix p dividing N, and let i be the unique index with e_i=v_p(t_i) nonzero. The other two coordinates t_j,t_k are p-adic units. Their individual curve equations give
\[
v_p(1-t_j^2)>0,\qquad v_p(1-t_k^2)>0.
\]
For odd p, this means t_j,t_k are congruent to plus or minus 1 modulo p. For p=2, their reduced numerators and denominators are all odd.

If e_i>0, compatibility gives
\[
t_jt_k+t_i(t_j+t_k)=1,
\]
hence t_jt_k is congruent to 1 modulo p. Therefore a_ja_k is congruent to b_jb_k modulo p, so p divides D_i. This argument also works at p=2, where both products are odd and their difference is even.

If e_i<0 and p is odd, use
\[
t_i(t_j+t_k)=1-t_jt_k.
\]
The left side has negative valuation unless t_j+t_k is divisible by p. Since the right side is p-integral, it follows that t_j+t_k is congruent to zero modulo p. As t_j,t_k are each congruent to plus or minus 1, they have opposite signs, so t_jt_k is congruent to -1 modulo p. Thus p divides S_i. At p=2, both a_ja_k and b_jb_k are odd, so their sum is even and again 2 divides S_i.

Every prime divisor of the squarefree integer N therefore divides at least one factor D_iS_i. This proves the divisibility. Finally,
\[
\prod_iD_iS_i<\prod_i(b_jb_k)^2=(b_1b_2b_3)^4=H^4,
\]
so N<H^4. (square)

## 4. What changed and what did not

The earlier note TORSION_T_BRANCH_LOCAL_DENOMINATOR_ALLOCATION_2026-12-09.md gave
\[
N_{\rm ns}\mid\prod_iD_iS_i,\qquad
N_{\rm ns}=\prod_{\substack{p\mid N\\p=2\text{ or }p\equiv3\pmod4}}p.
\]
The new argument uses the square condition A=product(1+t_i) to rule out the remaining three-nonzero-valuation pattern at primes p congruent to 1 modulo 4 as well. Thus exactly-one allocation holds for every p dividing N, and the sign-sensitive divisibility N divides the full product of the D_iS_i.

A sharper denominator-height consequence is
\[
H^2>3\sqrt3\,N.
\]
It follows from N dividing qH^2, the squareclass q/N, and the AM-GM bound q<1/(3\sqrt3) forced by compatibility. The coarser H>N^{1/4} bound obtained from the D_iS_i product is retained only as an auxiliary consequence of that second divisibility.

This is still not a global obstruction: the reduced denominators b_i may grow. It does not eliminate the all-odd Kummer-T branch, the other rank-two parity patterns, or the rank-three case.

The public yachi/lean-playground files PrimeSupport.lean, CongruentCharacters.lean, and BeauvilleCharacters.lean were also checked. They contain prime-support classifications for physical cuboid lengths and several congruent-number squareclass obstructions, but no exact match for this valuation allocation in the positive t_i coordinates was found in those files. This is only a limited source comparison, not a novelty or priority claim.

No novelty or priority claim is made. The result is a direct valuation refinement of the existing Kummer-T and positive-coordinate identities.


## Cross-program links (second-generation)

Cross-program links: CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md identifies the total product class with [N] and the Euclid-factor square; ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md gives the valuation-sign rules; TORSION_T_BRANCH_3_ADIC_ASYMMETRY_2026-12-09.md specializes at 3; TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md records the open atom-to-signed-Delta incidence.


## Atom-to-index completion crosslink (M-25)

The full exact-one allocation theorem K-02 is now combined with the physical atom decomposition: M-24 resolves \(u,v,e\) by the larger endpoint valuation; M-25 resolves \(q_A,q_B,q_C\) by the shared endpoint \(A,B,C\), respectively, and excludes the D-only support. Consequently every odd prime \(p\mid N\) divides at least one of \(A,B,C\), i.e. \(N_{\rm odd}\mid\operatorname{rad}(ABC)\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md.
