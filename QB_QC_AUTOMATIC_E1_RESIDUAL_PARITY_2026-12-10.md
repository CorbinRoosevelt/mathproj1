# Automatic E1 residual parity on the q_B/q_C common-content layer

**Date:** 2026-12-10  
**Status:** hand-proved local corollary of M-44, M-48, M-54 and the product-diagonal triangle gcd. This closes the q_B/q_C *parity* part of the E1 square test, but not the residual orientation itself and not E1 globally.

## 1. Statement

Use the standard primitive opposite-parity master-tuple domain and a hypothetical primitive perfect cuboid. Set
[
X=W_1W_2,qquad Y=V_1V_2,qquad R=X+Y,qquad L=X-Y,
]
[
H=gcd(R,L)=q_Bq_C,qquad R_0=R/H,quad L_0=L/H.
]
For every odd prime (pmid q_Bq_C), write (h=v_p(H)). Then
[
oxed{
{v_p(R_0),v_p(L_0)}
={0, 2(v_p(D)-h)}.
}
	ag{1}
]
In particular, **both normalized E1 factors have even p-adic valuation at every q_B- or q_C-prime**. Thus q_B/q_C primes never obstruct the two coprime-square conditions (R_0,L_0inmathbb Z^2).

More precisely:
- if (v_p(X)
e v_p(Y)), then (v_p(R_0)=v_p(L_0)=0);
- if (v_p(X)=v_p(Y)=h), exactly one of (R_0,L_0) can have positive p-valuation, and that valuation is (2(v_p(D)-h));
- in the equal-valuation case, (lambda_p=+1) selects the L-side and (lambda_p=-1) selects the R-side when (v_p(D)>h). If (v_p(D)=h), then (lambda_p
otin{pm1}) and both residual valuations vanish.

This sharpens M-48: its two q_B/q_C residual-parity requirements are automatic consequences of the physical product-diagonal Pythagorean identity.

## 2. Exact physical rescaling

The master dictionary gives
[
A=gu_0v_0,quad B=v_0V_1,quad C=u_0V_2,quad
E=v_0W_1,quad F=u_0W_2,
]
where (u_0=U_1/g, v_0=U_2/g). Therefore
[
EF=u_0v_0X,qquad BC=u_0v_0Y.
	ag{2}
]
For (pmid q_Bq_C), the six-atom support theorem gives (p
mid u_0v_0). Hence multiplication by (u_0v_0) does not change p-adic valuations:
[
v_p(R)=v_p(EF+BC),qquad
v_p(L)=v_p(EF-BC).
	ag{3}
]
Also (v_p(H)=h), and (p^hmid D). The last divisibility is the diagonal-atom trident: (q_Bmid D) and (q_Cmid D).

The physical identity from M-54 is
[
(EF)^2-(BC)^2=(AD)^2,
]
so
[
(EF-BC)(EF+BC)=(AD)^2.
	ag{4}
]
Since (p
mid A), put (d=v_p(D)=v_p(AD)ge h).

## 3. Valuation proof

First suppose (v_p(EF)
e v_p(BC)). By (2), this is (v_p(X)
e v_p(Y)). For odd p,
[
v_p(EF+BC)=v_p(EF-BC)=min(v_p(EF),v_p(BC)).
]
The minimum is exactly (h=v_p(H)), since (H=gcd(R,L)) and (3) holds. Thus both residual valuations are zero.

Now suppose (v_p(EF)=v_p(BC)=h). Because p is odd,
[
min{v_p(EF+BC),v_p(EF-BC)}=h.
	ag{5}
]
Indeed, if both valuations exceeded h, then their sum and difference would imply that both (2EF) and (2BC) have valuation greater than h, a contradiction.

Equation (4) gives
[
v_p(EF+BC)+v_p(EF-BC)=2d.
	ag{6}
]
Combining (5) and (6), the unordered pair of valuations is exactly
[
{h,2d-h}.
]
Subtracting (h=v_p(H)), and using (3), proves (1).

For the side label, M-54 gives
[
lambda_p=overline{(EF/p^h)/(BC/p^h)}.
]
If (lambda_p=+1), then (EF-BC) has extra p-adic cancellation, so L is the factor with residual valuation (2(d-h)). If (lambda_p=-1), then (EF+BC) has the extra cancellation, so R is the factor with residual valuation (2(d-h)). If (d=h), (4)–(6) show that neither factor has extra valuation, and the square-residue identity (lambda_p^2-1=delta_p^2), with (delta_p) a unit, gives (lambda_p
otin{pm1}).

This proves the theorem. (square)

## 4. Interpretation across M-48, M-51–M-54, and M-79

The q_B/q_C layer has three separate pieces of information, which should not be conflated:

1. **Common content (M-44/M-48):** q_Bq_C is exactly (gcd(R,L)). These primes are in both unnormalized Brahmagupta factors and in neither signed gcd channel (G_+,G_-).
2. **Gaussian composition (M-53):** q_B chooses the conjugate product (Z_B), while q_C chooses the direct product (Z_C). This determines which Gaussian representation absorbs the common content, not which of R or L has extra cancellation.
3. **Residual orientation and parity (M-51/M-54 plus this result):** on equal-valuation strata, both q_B and q_C read the same physical ratio (EF/BC). The product-diagonal identity forces the extra valuation, if present, to be exactly twice the excess valuation of D over the atom exponent. Hence the E1 parity test is automatic even though the side and the value of (lambda_p) are not fixed.

The M-52 13-adic example has (lambda_{13}=6) and (delta_{13}=pm3), so (lambda_{13}^2-1=9pmod{13}). In the present classification this is the (d=h) case: neither normalized E1 factor has an extra 13-adic valuation. Thus the countermodel is not merely compatible with M-54; it lies in the zero-residual branch of (1).

The result also refines the seven-triangle/product-diagonal crosswalk. The primitive product triangle has exact normalizer
[
K_A=gcd(BC,AD,EF)=uvq_Bq_C=uvH.
]
For p dividing q_B or q_C, (v_p(K_A)=h), so the extra D-valuation (d-h) is precisely the p-valuation of the primitive product-triangle leg (AD/K_A). Formula (1) can therefore be read as:
[
	ext{positive E1 residual exponent}
=2v_p(AD/K_A).
]
The residual parity is automatic because it is twice a primitive product-triangle leg valuation.


## 4A. Rank-two T-branch refinement on primes dividing N

Assume additionally the all-odd rank-two Kummer-T branch and p|N. If p|q_B, M-25 says t_2 is the unique nonunit. Put d=v_p(D) and h=v_p(q_B). Since p|q_B implies p|B,D and p∤A,C,E,G, we have v_p(AD)=d and d\ge h. If v_p(EF)\ne v_p(BC), then v_p(EF+BC)=h, so v_p(t_1)=d-h. If the two valuations are equal, M-54 and the product identity give
\[
\{v_p(EF+BC),v_p(EF-BC)\}=\{h,2d-h\},
\]
so v_p(t_1) is either d-h or h-d. In either case d>h would make t_1 nonunit, contradicting the fact that t_2 is the unique nonunit. Hence d=h. The q_C case is cyclic: M-25 makes t_3 the unique nonunit, and d>h would again make t_1 nonunit, so d=h.

Therefore, for every odd p|N supported on q_B or q_C,
\[
\boxed{v_p(D)=v_p(q_i)=h,\qquad v_p(R_0)=v_p(L_0)=0.}
\]
Here q_i is q_B or q_C according to the support stratum. Thus every q_B/q_C prime that actually appears in N has *zero* E1 residual valuation, not merely even residual valuation. Positive q_B/q_C residual exponents can occur only at primes outside N; by (1) they are still even. This is a direct interface between the M-25 unique torsion-index theorem and the M-82 E1 common-content valuation formula. Moreover, since p|N means v_p(ABCD/2) is odd and p∤A, a q_B prime has v_p(B)+h odd, hence v_p(B/q_B)=v_p(B)-h is odd; a q_C prime similarly has v_p(C/q_C) odd. In the primitive product triangle (BC/K_A,AD/K_A,EF/K_A), with K_A=uvq_Bq_C, such a p therefore occurs in the BC leg and not in the AD leg (nor the hypotenuse). So the T-branch support of N on q_B/q_C is geometrically carried by the first leg of this congruent-number triangle, while its E1 residual valuations vanish. This is an explicit M-76/M-78/M-79 crosslink.


## 4B. Full torsion-index map onto the primitive product-triangle legs

There is a second cross-family consequence. Let
\[
K_A=uvq_Bq_C=\gcd(AD,BC,EF),\qquad
P=AD/K_A,\quad Q=BC/K_A,\quad H_0=EF/K_A.
\]
Then (P,Q,H_0) is the primitive product-diagonal Pythagorean triangle. For every odd p|N in the all-odd rank-two T branch, exactly one of P,Q is divisible by p, and
\[
\boxed{p\mid P\iff t_1\text{ is the unique nonunit};\qquad
p\mid Q\iff t_2\text{ or }t_3\text{ is the unique nonunit}.}
\]
In particular p never divides H_0.

Here is the complete support check. Write a=v_p(A), b=v_p(B), c=v_p(C), d=v_p(D); omitted valuations are zero in each row. The exponent pair shown is (v_p(P),v_p(Q)):

| Physical support | Selected parameter | (v_p(P),v_p(Q)) |
|---|---|---:|
| u=(A,C), a>c | t_1 | (a-c,0) |
| u=(A,C), c>a | t_3 | (0,c-a) |
| v=(A,B), a>b | t_1 | (a-b,0) |
| v=(A,B), b>a | t_2 | (0,b-a) |
| e=(B,C) | t_2 if b>c; t_3 if c>b | (0,b+c) |
| q_A=(A,D) | t_1 | (a+d,0) |
| q_B=(B,D) | t_2 | (0,b-h), h=v_p(q_B)=d |
| q_C=(C,D) | t_3 | (0,c-h), h=v_p(q_C)=d |
| singleton A | t_1 | (a,0) |
| singleton B | t_2 | (0,b) |
| singleton C | t_3 | (0,c) |
| singleton D | impossible in this branch | — |

For u,v,e, the strict valuation inequalities follow from p|N, which makes the sum of the two positive endpoint valuations odd. For q_B/q_C, the equality d=h is the M-82/M-25 refinement above; p|N then forces b>h or c>h, respectively. The q_A and singleton rows are immediate from K_A's support. These are exactly the M-23–M-25 support strata.

This identifies the selected torsion index with the leg of the primitive product triangle carrying p. The area of that primitive triangle is
\[
\frac{PQ}{2}=\frac{ABCD}{2K_A^2},
\]
so its squarefree area is N. Thus the congruent-number invariant is represented by a primitive Pythagorean triangle whose p-support is split between its two legs according to the torsion index: t_1 corresponds to AD/K_A, while t_2,t_3 correspond to BC/K_A (the physical atom/valuation leader distinguishes t_2 from t_3). This is a support-level crosswalk, not an extra rank or Selmer obstruction.

## 5. What this closes—and what remains open

**Closed:** every odd q_B/q_C prime automatically satisfies the local square-parity conditions on both (R_0) and (L_0). The q_B/q_C common-content layer cannot contain an odd-exponent E1 blocker.

**Not closed:**
- the residual side ((R_0) versus (L_0)) is still selected by an undetermined (lambda_p);
- E1 may still fail at primes outside H, including primes in the exclusive master-gcd layer and generic factors of R or L;
- the simultaneous conditions (R_0=X_0^2), (L_0=Y_0^2) have not been shown insoluble on the Master-Hit quartic;
- nothing here extends to primes where the stated physical support or primitive-cuboid hypotheses fail.

The strategic implication is important: do not spend further effort trying to obtain a q_B/q_C *odd residual valuation* obstruction. That avenue is closed by (4). The remaining E1 obstruction search should focus on primes outside H, while retaining q_B/q_C only for the Gaussian-composition and side-orientation data.

No absolute novelty claim is made and no perfect-cuboid nonexistence result follows.

## 6. Crosslinks

- `BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md` (M-44): (H=gcd(R,L)=q_Bq_C), E1 as two coprime squares.
- `SUPPORT_STRATIFIED_E1_COMMON_CONTENT_AND_SIGNED_CHANNELS_2026-12-10.md` (M-48): q_B/q_C common-content support and residual-parity test.
- `QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md` (M-51): torsion/body/master factorization of (lambda_p).
- `QB_LOCAL_13ADIC_ORIENTATION_COUNTERMODEL_2026-12-10.md` (M-52): local non-rigidity control.
- `E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md` (M-53): conjugate/direct Gaussian composition.
- `E1_RESIDUAL_SELECTOR_PRODUCT_DIAGONAL_IDENTITY_2026-12-10.md` (M-54): common physical ratio and square-residue law.
- `PRODUCT_DIAGONAL_PRIMITIVE_TRIANGLE_GCD_2026-12-10.md`: exact normalizer (uvH).
- `FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md` (M-49): exclusive/common/invisible support layers.
- `M_THEOREM_CONSOLIDATION_2026-12-10.md` (M-79): overarching Gaussian/E1 family.

## 7. Finite regression audit

The companion `qb_qc_residual_parity_audit.py` enumerates primitive Euclid triples with parameters up to 79, scales 1 through 29, and odd primes 3 through 31. It checks the generic valuation identity for 33,332 scaled-triangle/prime incidences. This is a finite regression check of the Pythagorean valuation mechanism, not a proof of the cuboid gcd identifications or of M-82's universal statement.


## Three-matching completion

M-82's primitive product triangle is the first member \(T_A=(AD,BC,EF)\) of the three perfect-matching derived-triangle system. Its normalizer \(K_A=uvq_Bq_C=uvH\) is the complementary four-cycle to the leg matching \((e,q_A)\). The two cyclic companions have normalizers \(K_B=veq_Aq_C\) and \(K_C=ueq_Aq_B\); all three normalizers have square product and rank-two parity matrix. This does not extend M-82's E1 residual valuation formula to the other two triangles, because the E1 factorization \(R,L\) is specifically attached to \(K_A\). See THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md.


## Three-matching star-code crosslink

The q_B/q_C equality d=h proved here is exactly the extra input needed to extend the first-triangle leg/index relation to all three matching triangles. Under that equality, q_B primes give the B-star and q_C primes give the C-star in `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md`. This is a geometric consequence of M-82, not an additional residual-parity condition.
