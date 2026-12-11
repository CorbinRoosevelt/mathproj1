# Three-block area/hypotenuse ratio: exact block classes and balanced-prime cancellation

**Date:** 2026-12-11  
**Type:** cross-era scan result; exact hand derivation from M-139 and M-142, with a prime-local check from M-171.  
**Status:** genuine blockwise refinement of existing aggregate identities, but not an independent M-theorem or obstruction.

## 1. Question from the area-side follow-up

The nine primitive hypotenuses split into face, body, and matching blocks with products
[
Pi_{H,F}=QZ,qquad Pi_{H,B}=D^3/Q,qquad Pi_{H,M}=Z^2,
]
where
[
Q=q_Aq_Bq_C,quad P=uveQ,quad Z=EFG/P,quad D=QT.
]
M-142 gives the corresponding area-block products:
[
Pi_{A,F}=rac{A^2B^2C^2}{8u^2v^2e^2},quad
Pi_{A,B}=rac{ABCEFG}{8Q^2},quad
Pi_{A,M}=rac{(ABCD)^3}{8P^4}.
]

This suggests the question:

> **Question.** Do the three area blocks have a parallel exact decomposition, and when each area block is compared with its matching hypotenuse block, do the three quotient squareclasses reveal a new valuation defect—or do they simply refine the known total class ([2P])?

## 2. Exact answer: the three block products

The area products above are exact, not merely squareclass formulas. Their individual squareclasses are
[
[Pi_{A,F}]=[2],
]
[
[Pi_{A,B}]=[2ABCEFG],
]
[
[Pi_{A,M}]=[2ABCD].
]
Multiplying gives
[
[Pi_A]=[2DEFG],
]
which is exactly M-142's nine-area product squareclass.

The corresponding hypotenuse-block squareclasses are
[
[Pi_{H,F}]=[QZ],qquad
[Pi_{H,B}]=[DQ],qquad
[Pi_{H,M}]=[1].
]
Thus the three blockwise area/hypotenuse quotient classes are
[
oxed{[Pi_{A,F}/Pi_{H,F}]=[2QZ],}
	ag{1}
]
[
oxed{[Pi_{A,B}/Pi_{H,B}]=[2ABCEFGDQ],}
	ag{2}
]
[
oxed{[Pi_{A,M}/Pi_{H,M}]=[2ABCD].}
	ag{3}
]
Their product is
[
oxed{
left[rac{Pi_A}{Pi_H}ight]
=[2QZ],[2ABCEFGDQ],[2ABCD]
=[2P].
}
	ag{4}
]
The last equality uses (EFG=PZ): after cancelling the even powers of (A,B,C,D,Q,Z), the product is (2PZ^2), hence has class ([2P]).

This recovers the aggregate area/hypotenuse ratio already implicit in M-159/M-160 and the eighteen-object redundancy audit. The added information here is its **three-block allocation**.

## 3. Balanced ordinary-edge prime: the apparent defect cancels blockwise

The most revealing local check is the balanced profile from M-153/M-171. Suppose
[
pmid v,quad pmid x_E,quad
c=v_p(v)>0,quad alpha=v_p(x_E)>0.
]
The cyclic (u,x_F) and (e,x_G) cases are identical after relabelling.

M-171 gives the nine area valuations, in face/body/matching order,
[
(0,c,c ; c,c,c+alpha ; 0,0,2c).
]
The corresponding nine hypotenuse valuations, grouped in the same three blocks, are
[
(0,0,alpha ; 0,0,0 ; alpha,alpha,0).
]
Therefore the three block quotient valuations (area-product valuation minus hypotenuse-product valuation) are
[
egin{array}{c|c}
	ext{Block}&v_p(Pi_{A,ullet}/Pi_{H,ullet})\ hline
	ext{Face}&2c-alpha\
	ext{Body}&3c+alpha\
	ext{Matching}&2c-2alpha
end{array}
]
and modulo two these are
[
alpha,qquad c+alpha,qquad 0.
]
The (alpha)-contribution appears in both the face and body quotient classes and cancels in their product. The total parity is exactly
[
oxed{v_p(Pi_A/Pi_H)equiv cpmod2,}
]
which is the (p)-parity of the physical atom product (P), because this balanced prime occurs in (v) and in no other physical atom.

This is the answer to the seeming-defect question: the normalized face-hypotenuse exponent (alpha) is visible in individual blocks, but it is not an extra global squareclass coordinate. It cancels between the face and body blocks. The matching block contributes an even valuation. This agrees with (4) and with M-160's six-atom quotient class.

## 4. Proof audit

The area-block products follow by multiplying the three area formulas in M-142:
[
egin{aligned}
Pi_{A,F}
&=rac{AB}{2v^2}rac{AC}{2u^2}rac{BC}{2e^2}
=rac{A^2B^2C^2}{8u^2v^2e^2},\
Pi_{A,B}
&=rac{AG}{2q_A^2}rac{BF}{2q_B^2}rac{CE}{2q_C^2}
=rac{ABCEFG}{8Q^2},\
Pi_{A,M}
&=rac{ABCD}{2K_A^2}
  rac{ABCD}{2K_B^2}
  rac{ABCD}{2K_C^2}
=rac{(ABCD)^3}{8P^4},
end{aligned}
]
using (K_AK_BK_C=P^2).

The hypotenuse block products follow from their definitions:
[
Pi_{H,F}=(G/e)(F/u)(E/v)=EFG/(uve)=QZ,
]
[
Pi_{H,B}=(D/q_A)(D/q_B)(D/q_C)=D^3/Q,
]
[
Pi_{H,M}=(x_Ex_F)(x_Ex_G)(x_Fx_G)=Z^2.
]
Equations (1)–(4) follow by taking squareclasses and using (EFG=PZ).

For the balanced local profile, M-171 supplies the area vector. The hypotenuse vector follows from the same normalized coordinates: the face hypotenuse (E/(vq_C)=x_E) and the matching hypotenuses (h_A=x_Ex_F), (h_B=x_Ex_G) have valuation (alpha); all other entries are (p)-units. Subtracting the block sums gives the displayed three quotient valuations. No computational evidence is used.

## 5. Literature check and novelty boundary

A targeted web search for a perfect-cuboid three-block product of primitive triangle areas, and for a blockwise area/hypotenuse quotient, returned adjacent work rather than this decomposition:

- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), gives Gaussian-integer cuboid parametrizations, but the inspected paper does not state the nine primitive area block products or the three quotient classes: https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Dragan, *Notes on a Particular Class of Perfect Cuboids* (2014), studies Euclid-generated face triangles in a restricted class and explicitly does not require coprime generating pairs, so its triangles need not be primitive: https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf
- The standard primitive Pythagorean-triangle area formula is classical; the present calculation uses it only through the nine explicit cuboid triangles.

No exact match was located in these inspected sources. The result is not claimed as a standalone novelty: the block products are direct multiplications of M-142's definitions, and the aggregate class ([2P]) is already recorded in M-159/M-160 and the eighteen-product ratio audit. The contribution is the explicit allocation of that known class among the face, body, and matching blocks, including the balanced-prime cancellation. The search was targeted, not exhaustive.

## 6. Disposition

**Real pattern, but no new global obstruction.** The area network has an exact three-block decomposition. Its blockwise quotient classes are nontrivial and differently supported, but their product is the already-known ([2P]). At a balanced ordinary-edge prime, the apparent extra (x_E)-valuation is split between the face and body blocks and cancels in the total; it is not a new free parity bit.

No new M-number is assigned. This is a crosswalk/false-positive audit to prevent treating the block-local (alpha) as an independent global invariant. It proves no E1 statement and no perfect-cuboid nonexistence result.
