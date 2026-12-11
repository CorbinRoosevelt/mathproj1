# Cross-theorem scan: the K3 common-twist quotient does not by itself control the cross-gcd determinant bit

**Date:** 2026-12-11  
**Scope:** main-branch scan across early M-20/M-94/M-97/M-100 and later M-123–M-126, with checks against the intervening genus-five/Kummer and physical-support families.  
**Classification:** exact algebraic comparison; apparent shared operator is a partial structural analogy, not an arithmetic identification and not a new M-number.

## Question

M-20/M-94/M-99/M-100 repeatedly use the three-coordinate pairwise-sum (equivalently pairwise-product of squareclasses) map
[
H_3(a,b,c)=(a+b,b+c,a+c)
]
over (mathbb F_2). Its kernel is the common-flip line (langle(1,1,1)angle).

Later, M-126 obtains the same cubic
[
Phi(r,s,t)=1-rs-rt-st+2rst
]
in the normalized determinants of both the face/body and matching/face cross-network gcd matrices. Is the determinant's mod-2 information a function of the earlier K3 quotient?

## Exact answer

For odd (r,s,t), write
[
r=1+2a,qquad s=1+2b,qquad t=1+2c.
]
The exact expansion already in M-126 is
[
Phi(r,s,t)=4(4abc+ab+ac+bc).
]
Consequently
[
oxed{rac{Phi(r,s,t)}4equiv ab+ac+bcpmod2.}
	ag{1}
]
This is the determinant bit after removing its universal factor 4.

But the right side is **not invariant** under the common flip:
[
(a,b,c)longmapsto(a+1,b+1,c+1).
]
Indeed, in (mathbb F_2),
[
(a+1)(b+1)+(a+1)(c+1)+(b+1)(c+1)
=ab+ac+bc+1.
]
At the same time, (H_3(a,b,c)) is unchanged by that flip. Therefore no function of the M-20 pairwise-sum output alone can recover the normalized determinant bit (1).

A minimal explicit collision is
[
(a,b,c)=(0,0,0),qquad (1,1,1).
]
Both have (H_3=(0,0,0)), but their values of (ab+ac+bc) are respectively 0 and 1. Equivalently, the pairwise-coprime odd triples ((r,s,t)=(1,1,1)) and ((3,7,11)) have the same K3 quotient output, while (Phi/4) is 0 and 83, respectively, hence has parity 0 and 1.

The missing bit is exactly a common-flip normalizer. The sum (a+b+c) changes under the common flip and, together with (H_3), determines ((a,b,c)): the stacked map
[
(a,b,c)longmapsto(a+b,b+c,a+c, a+b+c)
]
has rank three. Thus the determinant bit can be recovered from the pairwise quotient **plus** a normalizing coordinate, but not from the quotient alone.

There is a useful analogy with M-97/M-100: there, the pairwise-product map leaves a common twist and the total-product class fixes it. The analogy stops at the linear-algebra level. In M-126 the variables (a,b,c) are the half-residue bits of the three odd residual determinant coordinates ((lambda_A,lambda_B,lambda_C)) or ((epsilon_E,epsilon_F,epsilon_G)); the repository has no theorem identifying their common-flip normalizer with the legacy Gaussian total-twist class ([c_1c_2c_3]), the physical atom product, or a cuboid invariant from M-100.

## Main-branch scan and false-positive boundary

The scan checked the early six-atom/K3 quotient family (M-20–M-25), the genus-five/Kummer common-kernel crosslinks (M-26–M-30, M-88–M-99), the legacy Gaussian/quarter-character dictionary (M-95–M-103), the physical valuation-star and atom-support family (M-75–M-87, M-107–M-115), and the later gcd-matrix/determinant family (M-116–M-145), together with the newer area/hypotenuse incidence and eighteen-network families (M-139–M-174).

The repository already records that the repeated H3 kernel is not an identification of arithmetic inputs: see M-165 and K3_K4_COMMON_TWIST_CROSSWALK_2026-12-11.md. M-126 already records the common cubic and the prior art on ordinary GCD-matrix determinants. The present comparison isolates one additional precise boundary: the normalized determinant parity is a quadratic refinement that *changes* under H3's common-flip kernel.

## Literature check

The determinant side is part of the established GCD-matrix literature. The inspected sources include:

- Zhongshan Li, “The determinants of GCD matrices,” *Linear Algebra and its Applications* 134 (1990), 137–143, DOI: https://doi.org/10.1016/0024-3795(90)90012-2. This treats standard GCD matrices and their determinant formula.
- Tan et al., “Divisibility of determinants of power GCD matrices and power LCM matrices on finitely many quasi-coprime divisor chains,” *Applied Mathematics and Computation* 217 (2010), 3910–3915, DOI: https://doi.org/10.1016/j.amc.2010.09.053. This treats determinant/divisibility formulae on quasi-coprime divisor chains.
- The repository's M-126 literature section also records Altınışık–Sagan–Tuğlu on GCD matrices, posets, and nonintersecting paths.

These are relevant antecedents for determinant methods, not an identification of the cuboid mixed cross-network matrices with the M-20 K3 arithmetic quotient. Targeted searches for the exact K3/common-flip versus (Phi/4) comparison found no such cuboid-specific crosswalk. No absolute priority claim is made.

## Conclusion and research value

- **True:** both families exhibit three-coordinate pairwise-incidence algebra, and the normalized M-126 determinant bit is the quadratic form (ab+ac+bc).
- **False positive:** the determinant bit is not determined by the H3 quotient because it flips on the common-kernel vector.
- **Exact repair:** adjoining the common-sum bit resolves the ambiguity, just as a normalizer resolves the abstract common twist in M-100; however, no arithmetic theorem currently identifies the two normalizers.
- **No consequence:** this yields no new perfect-cuboid obstruction, no E1 result, and no nonexistence proof. It is recorded as a cross-theorem scan result, not assigned an M-number.

(square)
