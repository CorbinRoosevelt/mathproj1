# E1 gcd channels and the residual body-diagonal exponent gap

**Date:** 2026-12-11  
**Claim:** M-120  
**Status:** exact conditional valuation theorem. It sharpens the interpretation of the E1 gcd identities on diagonal-atom primes that survive in the triple body overlap. It does not show that the full E1 square conditions are blind to the gap, and it gives no parity restriction on that gap.

## 1. Setup

Use the standard master tuple and assume both the master-square and E1-square conditions. Write
[
S=sqrt{f_1}=gD,
quad q_A=gcd(A,G),quad q_B=gcd(B,F),quad q_C=gcd(C,E),
quad T=rac{D}{q_Aq_Bq_C}.
]
Here (g) is the common master gcd from M-39/M-40; the physical atoms (q_A,q_B,q_C) are pairwise coprime to one another and to (g).

The exact E1 gcd laws are
[
gcd(S,U_1U_2)=gq_A,
qquad
gcd(S,abmn)=q_Bq_C.
	ag{1}
]
The body-overlap exponent is
[
v_p(T)=v_p(D)-v_p(q_Aq_Bq_C).
	ag{2}
]

## 2. Theorem (M-120): E1 detects the absorbed endpoint exponent, not the residual gap through its gcd channels

Let (p) be an odd prime with (pmid T), and suppose (p) lies on one of the diagonal atoms (XD), (Xin{A,B,C}). Put
[
d=v_p(D),qquad x=v_p(X).
]
Then (d>x>0), (v_p(q_X)=x), and (v_p(T)=d-x). Moreover:

- If (X=A) (the (q_A) stratum), then
  [
  oxed{v_p(U_1U_2)=x.}
  	ag{3A}
  ]
- If (X=B) or (X=C) (the (q_B) or (q_C) stratum), then
  [
  oxed{v_p(abmn)=x.}
  	ag{3BC}
  ]

Thus the two E1 gcd channels recover exactly the smaller endpoint valuation (x), while the excess diagonal valuation
[
t:=v_p(T)=d-x
]
is not specified by either gcd equality. In particular, these gcd equalities alone do not imply that (t) is even.

This last statement is deliberately limited: it does **not** assert that the remaining E1 square equations, the master equation, or the other four Gaussian representations leave (t) unrestricted.

## 3. Proof

Since (pmid T), the prime divides (D) to a strictly larger exponent than it divides the unique diagonal atom (X); hence (d>x>0), (v_p(q_X)=x), and (2) gives (v_p(T)=d-x).

The master/E1 norm identity gives (S=gD). Pairwise coprimality of the physical atoms with (g) implies (v_p(g)=0), so
[
v_p(S)=d.
]
If (X=A), then (pmid q_A), and pairwise coprimality gives (p
mid q_Bq_C). Taking valuations in the first identity of (1),
[
min{v_p(S),v_p(U_1U_2)}=v_p(gq_A)=x.
]
Since (v_p(S)=d>x), necessarily (v_p(U_1U_2)=x), proving (3A).

If (X=B) or (C), then (pmid q_Bq_C) with valuation (x), and the other factor is a p-adic unit. The second identity of (1) gives
[
min{v_p(S),v_p(abmn)}=x.
]
Again (v_p(S)=d>x), so (v_p(abmn)=x). This proves (3BC). (square)

## 4. What this says about the attempted E1 obstruction

M-119 identifies (pmid T) as triple occupancy among the three primitive body hypotenuses. M-120 refines the diagonal-atom part of that layer:

- the body diagonal has exponent (d=x+t);
- the relevant physical diagonal atom has exponent exactly (x);
- the E1 gcd channel records that exponent (x) exactly;
- the remaining common body-overlap exponent (t) is the difference.

This explains why the gcd fingerprint alone has not yielded a square/nonsquare conclusion for (T). To force (tequiv0pmod2), one must use information beyond the gcd minima—most plausibly the normalized square conditions (R/(q_Bq_C)), (L/(q_Bq_C)), the q_A signed Gaussian factors, and simultaneous orientation compatibility of the three body Gaussian representations.

A proposed proof that simply compares (gcd(S,abmn)) or (gcd(S,U_1U_2)) with (D) and concludes that (v_p(T)) is even would be invalid: those gcds determine (x), not (d-x).

## 5. Literature boundary

The closest prior art is Peschmann's master-tuple E1 framework, which establishes the master norm, the E1 square condition, and the Gaussian gcd/sign channels; these are used as inputs, not claimed as new. The exact identity (gcd(S,abmn)=q_Bq_C) is recorded in this repository's parameter-product gcd theorem. The present statement is the valuation-level composition of that identity with the physical diagonal-atom residual exponent (v_p(T)=v_p(D)-v_p(q_X)).

A targeted search of the cited Peschmann paper and the related master-tuple literature did not locate this explicit residual-gap formulation. This is a narrow, provisional synthesis claim, not an absolute priority claim. The result is elementary once the component gcd theorems are established.

References:
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026): https://arxiv.org/abs/2605.00573
- Korec, *Lower bounds for perfect rational cuboids* (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Repository theorem: `E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md`
- Repository theorem: `SIX_TRIANGLE_DIAGONAL_PRIME_ISOLATION_THEOREM_2026-12-11.md`

## 6. Remaining open step

M-120 does not settle whether E1 forces (t) even. The next exact target is to calculate, on each of the (q_A,q_B,q_C) strata, the valuations and leading units of both E1 square factors after dividing out their known gcd content, and compare them with the p-adic leading units of the three active body Gaussian integers. A contradiction must use those leading units or higher-order cancellation, not only the gcd valuations.
