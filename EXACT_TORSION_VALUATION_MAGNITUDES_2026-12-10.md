# Exact torsion-valuation magnitudes from the six physical support strata

**Date:** 2026-12-10  
**Claim:** M-32  
**Status:** exact local valuation theorem in the all-odd rank-two Kummer-`T` branch. It synthesizes M-23–M-25 with the product-difference identities. It is not a global cuboid obstruction.

## 1. The theorem

Let (p) be an odd prime dividing (N=\operatorname{sf}(ABCD/2)), and assume the all-odd rank-two Kummer-(T) branch. Write
[
r_X=v_p(X),\qquad X\in\{A,B,C,D\}.
]
Let (t_1=AD/(EF+BC)), (t_2=BD/(EG+AC)), and (t_3=CD/(FG+AB)). Then the unique nonunit parameter has the following **exact valuation magnitude**:

| Physical support of (p) | Unique nonunit | Exact magnitude |
|---|---|---|
| (u=(A,C)) | (t_1) if (r_A>r_C); (t_3) if (r_C>r_A) | (|v_p(t_i)|=|r_A-r_C|) |
| (v=(A,B)) | (t_1) if (r_A>r_B); (t_2) if (r_B>r_A) | (|v_p(t_i)|=|r_A-r_B|) |
| (e=(B,C)) | (t_2) if (r_B>r_C); (t_3) if (r_C>r_B) | (|v_p(t_i)|=|r_B-r_C|) |
| (q_A=(A,D)) | (t_1) | (|v_p(t_1)|=r_A+r_D) |
| (q_B=(B,D)) | (t_2) | (|v_p(t_2)|=r_B+r_D) |
| (q_C=(C,D)) | (t_3) | (|v_p(t_3)|=r_C+r_D) |
| only (A) | (t_1) | (|v_p(t_1)|=r_A) |
| only (B) | (t_2) | (|v_p(t_2)|=r_B) |
| only (C) | (t_3) | (|v_p(t_3)|=r_C) |
| only (D) | impossible in this branch | — |

In every allowed row, the displayed magnitude is odd, because the prime is in (N) and the exact-one Kummer-(T) theorem says the unique nonzero valuation is odd. **The sign is not determined by the support stratum:** it is positive or negative according to which member of the relevant sum/difference pair has the larger valuation.

This theorem strengthens M-24/M-25 by recovering the exact magnitude, while correcting the positivity assertion in the original M-24 proof. The torsion index classification itself is unchanged.

## 2. The valuation-pair lemma

For odd (p), if (X,Y\in\mathbb Z) satisfy
[
v_p(X)=v_p(Y)=m,qquad v_p((X+Y)(X-Y))=2r>2m,
]
then
[
\{v_p(X+Y),v_p(X-Y)\}=\{m,2r-m\}.
]
Indeed, ( (X+Y)+(X-Y)=2X) and ( (X+Y)-(X-Y)=2Y), so the two valuations cannot both exceed (m); their sum is (2r), and neither can be below (m). This is the exact cancellation dichotomy needed below.

If (v_p(X)\ne v_p(Y)), then both (X+Y) and (X-Y) have valuation (min(v_p(X),v_p(Y))).

## 3. Proof on ordinary-edge atoms

Consider (u=(A,C)), with (a=r_A>0), (c=r_C>0), and (B,D,E,G) units. Since (p\mid N), M-18 gives (a+c\) odd, so (a\ne c).

Suppose (a>c). Then (v_p(F)=c), so (v_p(EF)=v_p(BC)=c). The product identity
[
(EF+BC)(EF-BC)=A^2D^2
]
has valuation (2a). The valuation-pair lemma therefore gives
[
\{v_p(EF+BC),v_p(EF-BC)\}=\{c,2a-c\}.
]
Since (v_p(AD)=a),
[
v_p(t_1)=a-v_p(EF+BC)\in\{a-c,c-a\},
]
hence (|v_p(t_1)|=a-c). The other two parameters are units: (EG) is a unit while (AC) is divisible by (p), and (FG) has valuation (c<a=v_p(AB)), so (v_p(FG+AB)=c=v_p(CD)).

If (c>a), the same calculation with (F) of valuation (a) gives
[
\{v_p(EF+BC),v_p(EF-BC)\}=\{a,2c-a\},
quad |v_p(t_3)|=c-a,
]
while (t_1,t_2) are units. Cyclic symmetry gives the (v=(A,B)) and (e=(B,C)) cases.

The important correction is that cancellation in the selected denominator does **not** merely increase a positive valuation. It can make that denominator have valuation (2a-c), in which case the selected (t_i)-valuation is negative, of magnitude (a-c).

## 4. Proof on diagonal atoms

For (q_A=(A,D)), put (a=r_A>0), (d=r_D>0). The product identity gives
[
v_p((EF+BC)(EF-BC))=2(a+d).
]
Here (EF) and (BC) are both (p)-units. Since (p) is odd, exactly one of (EF+BC,EF-BC) is a unit and the other has valuation (2(a+d)). Using (t_1=(EF-BC)/(AD)), or its original form, gives
[
v_p(t_1)\in\{-(a+d),a+d\}.
]
Thus (|v_p(t_1)|=a+d); K-02 makes it the unique nonunit. The (q_B,q_C) cases follow cyclically.

If (p\mid D) but (p\nmid ABC), the same argument applies to all three product-difference identities: each (t_i) has valuation (+r_D) or (-r_D). All three would be nonunits, contradicting K-02. This recovers the D-only exclusion in M-25.

## 5. Proof on singleton supports

Suppose (p\mid A) and (p\nmid BCD), and put (a=r_A>0). Then (EF) and (BC) are units, while
[
v_p((EF+BC)(EF-BC))=2a.
]
Exactly one of the two factors is a unit and the other has valuation (2a). Since (v_p(AD)=a), it follows that (v_p(t_1)=\pm a), so (|v_p(t_1)|=a). The other two parameters are units because their denominators are a unit plus a term divisible by (p), and their numerators are units. Cyclic symmetry handles singleton (B) and singleton (C).

## 6. Consequences for the matrix and dual-(K_4) programme

M-22 reconstructs the six atom parities from six observations. M-23–M-25 then identify the unique torsion index from the physical support stratum (and the valuation leader for (u,v,e)). M-32 adds the exact odd magnitude of that index valuation.

Separately, M-28–M-31 map the same physical support strata to either zero or one edge of the dual genus-five quotient (K_4), then to the two incident elliptic-half Kummer vectors. These are complementary data:
- the original physical (K_4) support plus endpoint valuations determines (i(p)) and (|v_p(t_i)|);
- the second/sum (K_4) determines the local half-Kummer support pattern;
- the sign of (v_p(t_i)), equivalently which sum/difference factor carries the high valuation, is still missing.

In particular, for ordinary atoms the exact magnitude is the valuation gap, while for diagonal atoms it is the sum of the endpoint valuations. This distinction should be retained when translating to master-tuple coordinates; replacing both by the atom exponent (v_p(\gcd(L_r,L_s))) would be incorrect.

## 7. Scope and open questions

- M-32 is restricted to odd (p\mid N) in the all-odd rank-two Kummer-(T) branch.
- It does not determine the sign of the selected torsion valuation or the signed factor (Delta_i^\pm).
- It does not identify a local Selmer obstruction on the four genus-five elliptic quotients.
- It gives no height bound and no global perfect-cuboid obstruction.
- The next arithmetic target is to express the sign choice in master-tuple or sum-(K_4) coordinates, then compare the resulting simultaneous four-quotient local Kummer classes.

## 8. Crosslinks

- M-22: `MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md`
- M-23: `TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md`
- M-24: `ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md`
- M-25: `DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md`
- M-28–M-31: `GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md`, `GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md`, and `PHYSICAL_SUPPORT_TO_DUAL_GENUS_FIVE_K4_2026-12-10.md`
- M-27/M-29: `GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md` and `GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md`
