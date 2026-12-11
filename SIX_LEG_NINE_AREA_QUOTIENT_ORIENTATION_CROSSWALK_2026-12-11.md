# Six matching legs versus nine primitive areas: quotient orientation crosswalk

**Date:** 2026-12-11  
**Claim:** M-175  
**Status:** exact hand-proved cross-theorem squareclass identity and primewise support interpretation for every hypothetical primitive positive perfect cuboid with integral face and body diagonals. Candidate-new synthesis relative to targeted literature inspection; not an independent obstruction, E1 result, or nonexistence theorem.

## 1. Pattern and question

The early matching-triangle results and the later nine-area results provide two different prime-local views of the same physical K4 support:

- M-83 gives the three positive normalized matching-leg valuations at the unique valuation-leading vertex.
- M-161 gives the exact product of all six normalized matching legs and compares it with the nine primitive hypotenuses.
- M-142 gives the exact product of the nine primitive triangle areas.
- M-167 classifies the nine-area product valuation on every odd prime of the physical squarefree support.

The recorded M-173 quotient uses all eighteen areas and hypotenuses. The natural missing comparison is to remove only the nine-area product, leaving the matching legs against the area network:

> **Question.** What does the squareclass of the six normalized matching-leg product divided by the nine primitive triangle-area product detect? In particular, does it distinguish the two orientations of a diagonal atom (XD), according as (X) or (D) has the larger (p)-adic valuation?

**Answer:** yes. The quotient has the exact global class ([NPDZ]). On odd physical-support primes, its parity is (1) on an (X)-leading diagonal atom and (0) on a (D)-leading diagonal atom. It also has a separate, explicit balanced-prime interpretation outside (N_{\rm odd}).

## 2. Definitions and exact global identity

Let
[
P=uveq_Aq_Bq_C,qquad Z=rac{EFG}{P},qquad
N=\operatorname{sf}(ABCD/2).
]
Let
[
L_6=\prod_{L\text{ one of the six normalized matching-triangle legs}}L,
qquad
\Pi_A=\prod_{T\text{ one of the nine primitive triangle areas}}T.
]
Squareclasses are taken in (\mathbb Q_{>0}^*/\mathbb Q_{>0}^{*2}).

M-161 gives the exact integer product
[
L_6=rac{(ABCD)^3}{P^4}.
	ag{1}
]
M-142 gives
[
\Pi_A=2DEFG,W^2
	ag{2}
]
for its integer (W), and M-116 gives (EFG=PZ). Therefore
[
rac{L_6}{\Pi_A}
=rac{(ABCD)^3}{2D(EFG)P^4W^2}
=rac{(ABCD)^3}{2DP^5ZW^2}.
]
Reducing modulo rational squares,
[
egin{aligned}
left[rac{L_6}{\Pi_A}ight]
&=[2ABCD\cdot DPZ]\
&=[NPDZ].
end{aligned}
]
Thus
[
oxed{left[rac{L_6}{\Pi_A}ight]=[NPDZ].}
	ag{3}
]
This is an exact identity for every hypothetical primitive positive perfect cuboid in the stated scope. It is a direct composition of existing product formulas, not a new independent Diophantine obstruction.

## 3. Primewise orientation table on (N_{\rm odd})

Fix an odd prime (p\mid N_{\rm odd}). The six-atom support theorem gives a singleton support or one two-coordinate physical atom. Write (v_p(L_6/\Pi_A)) for the integer valuation of the positive rational quotient.

| Physical support | Local data | (v_p(L_6)\) | (v_p(\Pi_A)\) | (v_p(L_6/\Pi_A)\pmod2) |
|---|---|---:|---:|---:|
| Singleton edge \(\{X\}\) | \(t=v_p(X)\) odd | \(3t\) | \(6t\) | \(1\) |
| Singleton body diagonal \(\{D\}\) | \(d=v_p(D)\) odd | \(3d\) | \(3d\) | \(0\) |
| Ordinary edge atom \(XY\) | \(r,s>0\), \(r+s\) odd; \(M=\max(r,s),m=\min(r,s)\) | \(3M-m\) | \(6M+m\) | \(M\) |
| Diagonal atom \(XD\), edge-leading | \(x=v_p(X)>d=v_p(D)>0\) | \(3x-d\) | \(6x-2d\) | \(1\) |
| Diagonal atom \(XD\), D-leading | \(d=v_p(D)>x=v_p(X)>0\) | \(3d-x\) | \(x+3d\) | \(0\) |

**Proof of the table.** M-83 gives the three positive matching-leg valuations ((t,t,t)) on singleton support and ((M+m,M-m,M-m)) on a two-coordinate atom. Their sums give the displayed (L_6) valuations. M-167 gives the displayed nine-area valuations. On an ordinary edge atom,
[
(3M-m)-(6M+m)=-3M-2m\equiv M\pmod2.
]
On a diagonal atom, (x+d) is odd by the physical support-parity theorem. If (x>d), then
[
(3x-d)-(6x-2d)=d-3x\equiv d+x\equiv1\pmod2.
]
If (d>x), then
[
(3d-x)-(x+3d)=-2x\equiv0\pmod2.
]
The singleton cases are immediate. This proves the table. (square)

The diagonal-atom rows give a clean orientation detector: among odd primes in (N_{\rm odd}), the quotient is odd precisely on the edge-leading orientation (v_p(X)>v_p(D)), and even on the D-leading orientation. This differs from M-173, where the eighteen-object denominator yields the parity of the larger endpoint valuation on both orientations.

## 4. Balanced ordinary-edge primes outside (N_{\rm odd})

There is a second useful check, because balanced ordinary-edge primes are not in the domain of the preceding table. Suppose (p\mid v,x_E), with
[
c=v_p(v)=v_p(A)=v_p(B)>0,qquad
\alpha=v_p(x_E)>0.
]
The cases (p\mid u,x_F) and (p\mid e,x_G) are cyclic.

M-164 gives the six normalized matching-leg valuation vector
[
(0,0,0,0,0,2c),
]
so (v_p(L_6)=2c). M-171 gives the nine-area vector
[
(0,c,c,c,c,c+\alpha,0,0,2c),
]
whose sum is (7c+\alpha). Hence
[
oxed{
v_p(L_6/\Pi_A)=2c-(7c+\alpha)
\equiv c+\alpha\pmod2.
}
	ag{4}
]
This agrees exactly with the global class (3): such a balanced prime is absent from (N) and (D), while (v_p(P)=c) and (v_p(Z)=\alpha). Thus the quotient detects the combined atom/hypotenuse parity (c+\alpha) even outside (N_{\rm odd}).

This balanced-prime formula is distinct from M-173's eighteen-object quotient. Since M-172 gives (v_p(\Pi_{18})=7c+4\alpha), the M-173 quotient (L_6/\Pi_{18}) has parity (c), whereas (L_6/\Pi_A) has parity (c+\alpha). The extra (alpha) is exactly the three-hypotenuse contribution removed when the denominator changes from all eighteen objects to areas alone.

## 5. Literature check

The targeted search asked for the exact quotient of the product of the six normalized matching-triangle legs by the product of the nine primitive triangle areas, or for a published prime-local rule distinguishing the two orientations of a body-diagonal atom through that quotient.

No equivalent statement was located in the inspected sources:

- John Leech, *A Remark on Rational Cuboids* (1981), treats simultaneous quadratic conditions and derived-cuboid transformations, but not this normalized six-leg/nine-area quotient. https://doi.org/10.4153/CMB-1981-058-1
- Tim S. Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), develops divisibility and prime restrictions on the seven physical segment lengths, not this derived-triangle product quotient. https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Thomas A. Plick, *A New Constraint on Perfect Cuboids* (2017), gives modular divisibility constraints among the seven segment lengths, not this nine-area cross-network ratio. https://math.colgate.edu/~integers/r3/r3.pdf
- W. J. A. Colman, *A Perfect Cuboid in Gaussian Integers* (1992), gives Gaussian-integer cuboid parametrizations, but the inspected paper does not state this normalized area/matching-leg quotient. https://www.fq.math.ca/Scanned/32-3/colman.pdf
- The AMRAL 2026 common-hypotenuse programme studies body-diagonal prime support and bounded searches; the inspected summary does not state this product quotient. https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

The search is targeted, not exhaustive across MathSciNet/zbMATH, dissertations, or multilingual literature. The broad ingredients—Pythagorean parametrization, gcd normalization, and squareclass arithmetic—are standard. The candidate contribution is the exact composition and its diagonal-orientation interpretation.

## 6. Finding and scope

The pattern is **real**, not a false positive:

1. The global quotient is exactly ([NPDZ]).
2. On (N_{\rm odd}), its local parity distinguishes edge-leading from D-leading diagonal atoms.
3. On a balanced ordinary-edge prime outside (N_{\rm odd}), its parity is (c+\alpha), matching the global squareclass and differing from the eighteen-object quotient by the normalized-face-hypotenuse contribution.
4. The literature search found adjacent ingredients but no equivalent statement.

This is a necessary identity for a hypothetical primitive perfect cuboid. It does not force the quotient to be a square or nonsquare globally, does not prove E1, and does not prove perfect-cuboid nonexistence. Its value is as a cross-network orientation character that can be compared with M-173's leader-parity character and M-171's balanced cross-gcd correction.

**Dependencies:** M-75, M-83, M-116, M-139, M-142, M-161, M-164, M-167, M-171, M-172, M-173.
