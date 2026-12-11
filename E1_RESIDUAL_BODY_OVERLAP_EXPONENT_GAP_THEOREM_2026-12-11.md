# E1 gcd channels and the residual body-diagonal exponent gap

**Date:** 2026-12-11  
**Claim:** M-120  
**Status:** exact conditional valuation theorem. This version corrects an error in the first draft: \(q_A\mid g\), so the \(q_A\) gcd channel must retain the master factor \(g\). The \(q_B,q_C\) conclusions are unchanged.

## 1. Setup and correction

Use the standard master tuple and assume both the master-square and E1-square conditions. Write
\[
S=\sqrt{f_1}=gD,\qquad
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\quad T=\frac{D}{q_Aq_Bq_C}.
\]
Here \(g=\gcd(U_1,U_2)\) is the master common gcd. The exact support relations are
\[
q_A\mid g,\qquad \gcd(g,q_Bq_C)=1,
\]
and \(q_A,q_B,q_C\) are pairwise coprime. In particular, it is **not** true that all three \(q\)-atoms are coprime to \(g\).

The exact E1 gcd laws are
\[
\gcd(S,U_1U_2)=gq_A,\qquad
\gcd(S,abmn)=q_Bq_C.
\tag{1}
\]
The body-overlap exponent is
\[
v_p(T)=v_p(D)-v_p(q_Aq_Bq_C).
\tag{2}
\]

**Correction to the earlier draft.** The earlier proof incorrectly asserted \(v_p(g)=0\) on \(q_A\)-support and concluded \(v_p(U_1U_2)=x\). Since \(q_A\mid g\), the correct conclusion is \(v_p(U_1U_2)=v_p(g)+x\). Equivalently, the normalized gcd channel \(\gcd(S,U_1U_2)/g=q_A\) has valuation \(x\). No other conclusion below is intended to preserve the erroneous unnormalized \(q_A\) exponent.

## 2. Theorem (M-120): E1 detects the absorbed endpoint exponent, not the residual gap through its gcd channels

Let \(p\) be an odd prime with \(p\mid T\), lying on one diagonal atom \(XD\), where \(X\in\{A,B,C\}\). Put
\[
d=v_p(D),\qquad x=v_p(X).
\]
Then
\[
d>x>0,\qquad v_p(q_X)=x,\qquad v_p(T)=d-x.
\]
Moreover:
- If \(X=A\), then
  \[
  \boxed{v_p(U_1U_2)=v_p(g)+x.}
  \tag{3A}
  \]
- If \(X=B\) or \(X=C\), then
  \[
  \boxed{v_p(abmn)=x.}
  \tag{3BC}
  \]

Equivalently, after removing the master common factor in the exclusive \(q_A\) channel,
\[
v_p\!\left(\frac{\gcd(S,U_1U_2)}{g}\right)=x,
\]
while in the common \(q_Bq_C\) channel,
\[
v_p(\gcd(S,abmn))=x.
\]
Thus the normalized E1 gcd fingerprints recover the smaller endpoint exponent \(x\), whereas the residual body-overlap exponent is \(d-x\). The gcd minima alone do not imply that \(d-x\) is even.

This is deliberately limited: it does **not** assert that the remaining E1 square equations, the master equation, or the other Gaussian representations leave \(d-x\) unrestricted.

## 3. Proof

Since \(p\mid T\), the prime lies on a diagonal atom \(XD\) with the body-diagonal endpoint valuation strictly larger than the physical-edge endpoint valuation. Thus \(d>x>0\), \(v_p(q_X)=x\), and (2) gives \(v_p(T)=d-x\).

First suppose \(X=A\). The signed-gcd support theorem gives \(p\mid q_A\mid g\); put \(r=v_p(g)\). Since \(S=gD\),
\[
v_p(S)=r+d.
\]
The first identity in (1) gives
\[
\min\{v_p(S),v_p(U_1U_2)\}
=v_p(gq_A)=r+x.
\]
Because \(d>x\), we have \(r+d>r+x\), so necessarily
\[
v_p(U_1U_2)=r+x=v_p(g)+x.
\]
This proves (3A).

Now suppose \(X=B\) or \(X=C\). The physical atom support theorem gives \(p\nmid g\), so \(v_p(S)=d\). Exactly one of \(q_B,q_C\) has p-valuation \(x\), and the other is a p-unit. The second identity in (1) gives
\[
\min\{d,v_p(abmn)\}=x.
\]
Since \(d>x\), it follows that \(v_p(abmn)=x\). This proves (3BC). \(\square\)

## 4. Interpretation

M-119 identifies \(p\mid T\) as triple occupancy among the three primitive body hypotenuses. The corrected M-120 statement separates the two E1 channels:
- on \(q_A\), the raw gcd \(\gcd(S,U_1U_2)\) contains the master factor \(g\); after dividing by \(g\), its p-exponent is exactly \(x\);
- on \(q_B/q_C\), the raw gcd \(\gcd(S,abmn)\) already has p-exponent \(x\);
- in both cases, the residual triple-body exponent is \(t=d-x\).

The first draft's claim \(v_p(U_1U_2)=x\) on \(q_A\)-support was false in general and is superseded by (3A). The correct normalized gcd statement still records \(x\), not \(d-x\).

M-121 further identifies this normalized E1 exponent \(x\) with the valuation of the unique associated face primitive hypotenuse; the own body hypotenuse has valuation \(d-x\). That stronger three-network correspondence is stated separately in M-122, NINE_TRIANGLE_E1_FACE_BODY_VALUATION_BRIDGE_2026-12-11.md.

## 5. Literature boundary

The closest prior art is Peschmann's master-tuple E1 framework, which establishes the master norm, the E1 square condition, and the Gaussian gcd/sign channels; these are used as inputs, not claimed as new. The exact identity \(\gcd(S,abmn)=q_Bq_C\) is recorded in the repository's E1 parameter-product gcd theorem. The present statement is the valuation-level composition of those gcd identities with the physical diagonal-atom residual exponent \(v_p(T)=v_p(D)-v_p(q_X)\).

A targeted search of the cited Peschmann paper and the related master-tuple literature did not locate this explicit residual-gap formulation. This is a narrow, provisional synthesis claim, not an absolute priority claim. The correction above is based on the repository's earlier exact \(q_A\mid g\) signed-gcd theorem.

References:
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026): https://arxiv.org/abs/2605.00573
- Korec, *Lower bounds for perfect rational cuboids* (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Repository theorem: E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md
- Repository theorem: SIX_TRIANGLE_DIAGONAL_PRIME_ISOLATION_THEOREM_2026-12-11.md
- Repository theorem: QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md

## 6. Remaining open step

M-120 does not settle whether E1 forces \(t=d-x\) even. The next exact target is to calculate, on each of the \(q_A,q_B,q_C\) strata, the valuations and leading units of both E1 square factors after dividing out their known gcd content, and compare them with the p-adic leading units of the three active body Gaussian integers. A contradiction must use those leading units or higher-order cancellation, not only the gcd valuations.
