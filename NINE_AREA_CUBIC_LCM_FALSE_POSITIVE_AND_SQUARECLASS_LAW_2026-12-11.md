# M-158 — the nine-area cubic-LCM analogy fails locally; the correct product law is squareclass-valued

**Date:** 2026-12-11  
**Type:** cross-theorem question, exact local answer, and literature audit.  
**Scope:** every hypothetical primitive positive perfect cuboid with integral face diagonals and integral body diagonal. No E1, Kummer-rank, or Smith-rank hypothesis is used.

## 1. The pattern noticed across the main branch

The early matching-triangle work (M-83 and its weighted refinements) encodes odd-prime information by a rigid three-edge star in the physical \(K_4\). The later nine-hypotenuse theorem M-139 exhibits a striking global continuation of that threefold structure:
\[
\sum_{K\in\mathcal H_9}v_p(K)
=3\max_{K\in\mathcal H_9}v_p(K)
\quad\text{for every prime }p,
\]
equivalently
\[
\prod_{K\in\mathcal H_9}K
=\operatorname{lcm}(\mathcal H_9)^3.
\]
Meanwhile M-142 builds a parallel nine-element family of primitive triangle areas, and M-143/M-144/M-149/M-150 develop its gcd-incidence relations with the hypotenuse network.

This suggests the natural cross-network question:

> **Does the nine-area family obey the same threefold valuation conservation law as the nine-hypotenuse family? In other words, is \(\sum_{U\in\mathcal A_9}v_p(U)=3\max_{U\in\mathcal A_9}v_p(U)\) for every prime?**

The answer is **no in general**. The failure is already forced by the exact diagonal-support valuation profile.

## 2. Exact counter-profile on a D-leading diagonal atom

Let \(p\) be an odd prime supported on the physical diagonal atom \(AD\), and put
\[
a=v_p(A)>0,\qquad d=v_p(D)>a.
\]
The physical support theorem gives \(p\nmid B C\) and \(p\) divides no other physical atom. Since \(G^2=D^2-A^2\) and \(a<d\),
\[
v_p(G)=v_p(q_A)=a.
\]

Order the nine primitive areas as in M-142:
\[
\mathcal A_9=(\mathcal F_{AB},\mathcal F_{AC},\mathcal F_{BC},
\mathcal B_A,\mathcal B_B,\mathcal B_C,
\mathcal M_A,\mathcal M_B,\mathcal M_C).
\]
Direct substitution into their exact definitions gives
\[
\boxed{
\mathbf a_p=
(a,a,0,\ 0,0,0,\ a+d,d-a,d-a).
}
\tag{1}
\]
Consequently,
\[
\boxed{
\sum_{U\in\mathcal A_9}v_p(U)=a+3d,\qquad
\max_{U\in\mathcal A_9}v_p(U)=a+d.
}
\tag{2}
\]
Thus
\[
\boxed{
\sum_{U\in\mathcal A_9}v_p(U)
=3\max_{U\in\mathcal A_9}v_p(U)-2a
<3\max_{U\in\mathcal A_9}v_p(U).
}
\tag{3}
\]
This is the precise failure of the proposed area analogue whenever a D-leading diagonal prime occurs.

For comparison, the corresponding nine-hypotenuse vector from M-139 is
\[
\mathbf h_p=(a,0,0,\ d-a,d,d,\ 0,0,0),
\]
so
\[
\sum_{K\in\mathcal H_9}v_p(K)=3d
=3\max_{K\in\mathcal H_9}v_p(K).
\]
The two networks therefore respond differently to the same physical prime: the hypotenuse network preserves the threefold law, while the area network loses exactly \(2a\) from that law.

**Logical qualification.** This is an exact conditional local theorem, not a constructed perfect cuboid. It says that if a hypothetical perfect cuboid has a D-leading prime on \(AD\), then the nine-area cubic-LCM law fails at that prime. The theorem does not prove that such a prime must occur in every hypothetical cuboid. It is therefore not a proof that the global area product can never be a cube in every possible support stratum.

The \(BD\) and \(CD\) cases follow by permutation of the edge labels.

## 3. What replaces the cubic-LCM law for areas

M-142 already gives the correct global product structure. Let
\[
\Gamma=\gcd(\mathcal A_9)
=\frac{g_ug_vg_e}{2},
\qquad
W=\frac{A^3B^3C^3D}{32P^3},
\]
with \(P=uveq_Aq_Bq_C\). Then
\[
\boxed{
\prod_{U\in\mathcal A_9}U
=2DEFG\,W^2.
}
\tag{4}
\]
Moreover, \(\Gamma^4\mid W\) and \(\Gamma\mid2DEFG\), so
\[
\boxed{
\prod_{U\in\mathcal A_9}\frac{U}{\Gamma}
=
\frac{2DEFG}{\Gamma}
\left(\frac{W}{\Gamma^4}\right)^2.
}
\tag{5}
\]
Hence the squareclass, rather than a cube-LCM law, is the natural global invariant:
\[
\boxed{
\operatorname{sf}\!\left(
\prod_{U\in\mathcal A_9}\frac{U}{\Gamma}
\right)
=
\operatorname{sf}\!\left(\frac{2DEFG}{\Gamma}\right).
}
\tag{6}
\]

This is structurally different from M-139:
- hypotenuses: the full product is the cube of their LCM;
- areas: after removing common content, the product is a specified squareclass times an explicit square.

M-149 refines the area side for the ordered product-only branch by giving the divisor-level nine-area gcd energy. Its D-leading diagonal contribution has exponent \(3k+2\min(k,d-a)\), which is consistent with (1) and is not a hidden threefold law.

## 4. Literature check

A targeted search was made for a perfect-cuboid theorem asserting a nine-area LCM/product law, or an equivalent primewise threefold area-valuation conservation law. No equivalent statement was located in the inspected sources.

Relevant literature establishes adjacent, but different, facts:

- The standard perfect-cuboid formulation consists of the three face-square equations and the space-diagonal square equation; the problem remains open. See [Wolfram MathWorld, “Perfect Cuboid”](https://mathworld.wolfram.com/PerfectCuboid.html).
- Plick's *A New Constraint on Perfect Cuboids*, *Integers* 17 (2017), proves modular divisibility constraints on the seven physical segment lengths, including a strengthened divisibility-by-5 condition. It does not state a nine-primitive-area product law. [Paper](https://math.colgate.edu/~integers/r3/r3.pdf).
- Leech's *A Remark on Rational Cuboids*, *Canadian Mathematical Bulletin* 24 (1981), studies rational cuboid constructions and simultaneous quadratic conditions, not the nine-area incidence family. [Paper](https://doi.org/10.4153/CMB-1981-058-1).
- Standard Pythagorean-triangle area theory gives the area as half the product of the legs and the usual Euclid-parameter formula; it does not supply the cross-network nine-area law above. See [Pythagorean Triangles and Triples](https://r-knott.surrey.ac.uk/Pythag/pythag1.html).

**Literature conclusion:** the cubic-LCM law for the nine hypotenuses is recorded in the repository's M-139 synthesis. The area-side squareclass law is M-142. I found no published theorem identifying the exact contrast between these two nine-element networks or the D-leading defect \(2v_p(A)\) in (3). This is a candidate-new cross-theorem observation relative to the inspected literature, not an absolute priority claim. The component facts about primitive Pythagorean triangles and cuboid equations are classical.

## 5. Main-branch crosswalk and status

This observation was found by scanning the theorem families across the main branch, not only the newest numbered results:

- **M-01–M-55:** master-tuple, derived-triangle, Gaussian, K4 support, and E1 square-factor results establish the physical atom and matching-triangle valuation framework.
- **M-67–M-83:** the six-atom support and valuation-leader star give the early three-coordinate incidence pattern.
- **M-116–M-139:** matching/body hypotenuse products and the nine-hypotenuse trichotomy culminate in the cubic-LCM law.
- **M-140–M-145:** higher gcd energies, area/hypotenuse cross-gcd matrices, and root-resolved incidence expose the parallel nine-area network.
- **M-146–M-157:** product-only content energies, E1-root allocation, balanced-prime audits, and the weighted-star decoder refine the two networks without identifying their global product laws.

The apparent symmetry between the two nine-element families is therefore a **false positive at the cubic-LCM level**, but it points to a real distinction: the hypotenuse family has a universal threefold valuation conservation law, whereas the area family carries common content and a residual squareclass controlled by \(2DEFG/\Gamma\).

No E1 proof, support-stratum elimination, or perfect-cuboid nonexistence result follows.

## 6. Reproducible algebraic check

The diagonal area vector (1) follows directly from
\[
\mathcal F_{AB}=\frac{AB}{2v^2},\quad
\mathcal F_{AC}=\frac{AC}{2u^2},\quad
\mathcal B_A=\frac{AG}{2q_A^2},
\]
\[
\mathcal M_A=\frac{ABCD}{2(uvq_Bq_C)^2},\quad
\mathcal M_B=\frac{ABCD}{2(veq_Aq_C)^2},\quad
\mathcal M_C=\frac{ABCD}{2(ueq_Aq_B)^2},
\]
using \(v_p(q_A)=a\) and \(v_p(u)=v_p(v)=v_p(e)=v_p(q_B)=v_p(q_C)=0\). The nine-hypotenuse vector is the M-139 D-side profile. No numerical cuboid search is involved.
