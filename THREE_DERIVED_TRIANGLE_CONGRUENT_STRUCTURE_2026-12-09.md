# Three derived triangles: gcd product, congruent-number square class, and the residual T-branch

**Date:** 2026-12-09  
**Status:** synthesis of hand-proved identities and cited external parametrizations; no cuboid nonexistence result.  
**Scope:** hypothetical primitive positive perfect cuboid with odd edge \(A\), even edges \(B,C\).

## 1. The three right triangles share one area

Let the face diagonals be \(E,F,G\), and the space diagonal \(D\):
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,\quad
D^2=A^2+B^2+C^2.
\]
The three derived right triangles are
\[
\mathcal T_A=(AD,BC,EF),\quad
\mathcal T_B=(BD,AC,EG),\quad
\mathcal T_C=(CD,AB,FG).
\]
Each has the same area:
\[
\frac{AD\cdot BC}{2}
=\frac{BD\cdot AC}{2}
=\frac{CD\cdot AB}{2}
=\frac{ABCD}{2}.
\]
Thus the same squarefree congruent-number invariant
\[
N=\operatorname{sf}(ABCD/2)
\]
is attached to all three triangles.

For a right triangle \((U,V,H)\), Asiryan's half-angle coordinate is
\[
t=\frac{U}{H+V}.
\]
Consequently the three parameters are
\[
t_1=\frac{AD}{EF+BC},\quad
t_2=\frac{BD}{EG+AC},\quad
t_3=\frac{CD}{FG+AB}.
\]
They satisfy
\[
N\eta_i^2=t_i(1-t_i^2),\qquad
t_1t_2+t_1t_3+t_2t_3=1.
\]
The coordinate definitions and compatibility surface are prior work (Paulsen–West; Asiryan, arXiv:2609.38650, §2). The cross-triangle identities below are the repository synthesis.

## 2. The exact leg-gcd product is a square

Set
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
The six atoms \(u,v,e,q_A,q_B,q_C\) are pairwise coprime. The exact gcds of the leg pairs in the three derived triangles are
\[
K_A=\gcd(AD,BC)=uvq_Bq_C,
\]
\[
K_B=\gcd(BD,AC)=veq_Aq_C,
\]
\[
K_C=\gcd(CD,AB)=ueq_Aq_B.
\]
Hence, with
\[
K_0=uveq_Aq_Bq_C,
\]
we have
\[
\boxed{K_AK_BK_C=K_0^2.}
\]
Moreover \(K_0\mid ABC\), by the six-atom incidence pattern. The exact gcd identities are proved prime-by-prime in DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md; they are not merely squareclass statements.

## 3. Product square class of the three half-angle parameters

For a primitive Pythagorean triple, write its legs as \(m^2-n^2\) and \(2mn\), with hypotenuse \(m^2+n^2\), \(\gcd(m,n)=1\), and opposite parity. If the numerator leg \(U\) in \(t=U/(H+V)\) is odd, then \(H+V\) is a square; if \(U\) is even, then \(H+V\) is twice a square. Thus
\[
[t]=[U]\quad(U\text{ odd}),\qquad
[t]=[U/2]\quad(U\text{ even}).
\]

The numerator \(AD/K_A\) is odd. The established strict 2-adic gap
\[
v_2(B)\ne v_2(C)
\]
implies that exactly one of \(BD/K_B\) and \(CD/K_C\) is even. Therefore exactly one factor of \(2\) is removed in the product of the three squareclasses:
\[
[t_1t_2t_3]
=\left[\frac{(AD)(BD)(CD)}{2K_AK_BK_C}\right]
=\left[\frac{ABCD^3}{2K_0^2}\right]
=\boxed{[ABCD/2]=[N]}.
\]
The strict 2-adic gap is M-03; the gcd product is M-12. This is M-13. The identity is an elementary synthesis of prior ingredients, not a new elliptic-curve theorem.

Every subset-product Kummer condition can now be transferred to its complement:
\[
\left[\prod_{i\in I}t_i\right]=1
\iff
\left[\prod_{j\notin I}t_j\right]=[N],
\]
and conversely with \(1\) and \([N]\) interchanged.

## 4. Rank-two consequences, without overcounting

For a primitive rank-two relation, the all-three-odd Kummer alternatives have targets \(O\) or \(T=(N,0)\).

- **Target \(O\):** it requires \([t_1t_2t_3]=1\). M-13 forces \(N=1\). But \(E_1:y^2=x^3-x\) has rank zero, contradicting the rank-at-least-two theorem for the three cuboid points. This branch is excluded.
- **Target \(T\):** it requires \([t_1t_2t_3]=[N]\), which M-13 shows is automatic. The remaining Kummer condition is \(\prod_i(1-t_i)\) square. No contradiction is known.

The product identity does not settle one-odd or two-odd patterns, and the primitive-relation Kummer method does not cover generated rank three. Do not count the automatic product condition as a second independent descent obstruction.

## 5. Physical diagonal-sum form of the residual T condition

For any right triangle \(U^2+V^2=H^2\),
\[
1-\frac{U}{H+V}=\frac{2V}{H+U+V}.
\]
Applying this to the three derived triangles gives
\[
\prod_i(1-t_i)=
\frac{8A^2B^2C^2}{P},
\]
where
\[
P=(EF+AD+BC)(EG+BD+AC)(FG+CD+AB).
\]
Therefore the all-three-odd T-target condition is equivalent to
\[
\boxed{P=2s^2,\quad s\in\mathbb Z.}
\]
Each factor in \(P\) is even, so \(P/2\) is an integer; a rational square which is an integer is an integer square.

There is a sharper link to the existing hyperbola form of the all-odd T branch. In ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md, put
\[
v_i=\frac{1+t_i}{1-t_i},\qquad
\mathcal W^2=\prod_i v_i,\qquad
\mathcal Z^2=1+\mathcal W^2.
\]
The compatibility equation gives
\[
\prod_i(1-t_i)=\frac{4}{\mathcal Z^2}.
\]
Consequently
\[
\boxed{P=2(ABC\,\mathcal Z)^2.}
\]
Since \(P/2\) is an integer, this forces
\[
\boxed{ABC\,\mathcal Z\in\mathbb Z.}
\]
Equivalently, the reduced denominator of the rational hyperbola coordinate \(\mathcal Z\) divides \(ABC\). This is an arithmetic denominator restriction on the already-known hyperbola \(\mathcal Z^2-\mathcal W^2=1\), not an additional independent Kummer condition.

## 6. Exact Euclid-parameter form

Let \((m_i,n_i)\) be the primitive Euclid parameters for \(\mathcal T_i/K_i\), ordered so the legs are \(m_i^2-n_i^2\) and \(2m_in_i\). In either orientation,
\[
H_i+U_i+V_i=2K_i m_i(m_i+n_i).
\]
Hence
\[
P=8K_0^2\prod_{i=1}^3m_i(m_i+n_i).
\]
Combining this with \(P=2(ABC\mathcal Z)^2\) yields the exact identity
\[
\boxed{
\prod_{i=1}^3m_i(m_i+n_i)
=\left(\frac{ABC\,\mathcal Z}{2K_0}\right)^2.
}
\]
The left side is an integer, so the rational square root is an integer:
\[
\boxed{2K_0\mid ABC\,\mathcal Z.}
\]

This also gives a prime-by-prime cross-triangle parity law. Put
\[
e_i(p)=v_p(m_i)+v_p(m_i+n_i).
\]
The square identity forces
\[
e_1(p)+e_2(p)+e_3(p)\equiv0\pmod2.
\]
Thus the parity vector \((e_1,e_2,e_3)\bmod2\) is one of
\[
(0,0,0),\quad(1,1,0),\quad(1,0,1),\quad(0,1,1).
\]
Since \(\gcd(m_i,m_i+n_i)=1\), a prime can divide at most one of the two Euclid factors within each individual triangle. In particular, an odd valuation contribution from one triangle must be matched by an odd contribution from exactly one of the other two triangles. For \(p=2\), every \(m_i+n_i\) is odd, so the condition specializes to
\[
v_2(m_1)+v_2(m_2)+v_2(m_3)\equiv0\pmod2.
\]
This is the precise parity content currently available; it does not assert cross-triangle coprimality.
This refines the bare assertion that the six Euclid factors have square product: it gives the square root explicitly in terms of the physical edges, the rational hyperbola coordinate, and the six gcd atoms.

Within each triangle, \(\gcd(m_i,m_i+n_i)=1\). No pairwise-coprimality claim between different triangles is known. The next arithmetic target is to determine the cross-triangle prime support of the six factors and compare it with the six atoms \(u,v,e,q_A,q_B,q_C\).

## 7. What is genuinely new, and what is not

- The half-angle parameters, common area, congruent-number curve, and compatibility surface are prior work (Paulsen–West; Asiryan).
- The six gcd atoms, exact \(K_i\) formulas, and 2-adic gap are earlier repository results; the external yachi Lean files contain related Gaussian/quarter-character ingredients and were source-inspected, not rebuilt locally.
- The product squareclass \([t_1t_2t_3]=[N]\), the complementary-subset Kummer bookkeeping, and the explicit denominator/divisibility crosswalk are hand-derived syntheses not found in the inspected sources. Novelty is only claimed relative to that inspected corpus.
- The physical equation \(P=2s^2\), the Euclid-factor square, and the hyperbola denominator condition are equivalent presentations of the same remaining T-target condition. They must not be entered as independent obstructions.
- No part of this synthesis proves nonexistence. Rank three, the other Kummer parity patterns, and the all-odd T residual arithmetic remain open.

## 8. Literature references

- Paulsen–West, “On perfect cuboids and CN-elliptic curves,” Houston Journal of Mathematics 48 (2022), 227–240.
- Valery Asiryan, “Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids,” arXiv:2609.38650, especially §2, equations (10)–(14): https://arxiv.org/abs/2609.38650
- Valery Asiryan, “On the Rank Condition for Perfect Cuboids,” arXiv:2610.10643: https://arxiv.org/abs/2610.10643
- yachi/lean-playground, QuarterCharacters.lean, BeauvilleCharacters.lean, and CongruentCharacters.lean (external source inspected; not locally rebuilt).


## K4 perfect-matching crosslink

The leg pairs \((AD,BC)\), \((BD,AC)\), \((CD,AB)\) are the three perfect matchings of the physical K4; each \(K_i\) is the complementary four-cycle product. The pairwise gcds of the normalizers are the omitted matchings, and the three F2 normalizer rows are pairwise sums of the physical edge-incidence rows. See THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md.


## Torsion-index star code across all three matching triangles

See `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md`: the three primitive matching triangles jointly encode each odd T-branch prime as one of four vertex-stars, with t2/t3 giving B/C and t1 giving A/D according to the q_A valuation leader. This refines the first-triangle area/index dictionary without adding a fourth congruent-number curve.
