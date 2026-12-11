# Exact torsion-valuation magnitudes from the six physical support strata

**Date:** 2026-12-10  
**Claim:** M-32  
**Status:** exact local valuation theorem in the all-odd rank-two Kummer-T branch. It synthesizes M-23–M-25 with the product-difference identities. It is not a global cuboid obstruction.

## 1. The theorem

Let p be an odd prime dividing N = sf(ABCD/2), and assume the all-odd rank-two Kummer-T branch. Write r_X = v_p(X) for X in {A,B,C,D}. Let

```
t1 = AD/(EF+BC),  t2 = BD/(EG+AC),  t3 = CD/(FG+AB).
```

Then the unique nonunit parameter has the following exact valuation magnitude:

| Physical support of p | Unique nonunit | Exact magnitude |
|---|---|---|
| u=(A,C) | t1 if r_A>r_C; t3 if r_C>r_A | abs(v_p(t_i)) = abs(r_A-r_C) |
| v=(A,B) | t1 if r_A>r_B; t2 if r_B>r_A | abs(v_p(t_i)) = abs(r_A-r_B) |
| e=(B,C) | t2 if r_B>r_C; t3 if r_C>r_B | abs(v_p(t_i)) = abs(r_B-r_C) |
| q_A=(A,D) | t1 | abs(v_p(t1)) = r_A+r_D |
| q_B=(B,D) | t2 | abs(v_p(t2)) = r_B+r_D |
| q_C=(C,D) | t3 | abs(v_p(t3)) = r_C+r_D |
| only A | t1 | abs(v_p(t1)) = r_A |
| only B | t2 | abs(v_p(t2)) = r_B |
| only C | t3 | abs(v_p(t3)) = r_C |
| only D | impossible in this branch | — |

In every allowed row, the displayed magnitude is odd: p divides N, and the exact-one Kummer-T theorem says the unique nonzero valuation is odd. The sign is not determined by the support stratum. It is positive or negative according to which member of the relevant sum/difference pair has the larger valuation.

This strengthens M-24/M-25 by recovering the exact magnitude and corrects the positivity assertion in the original M-24 proof. The torsion-index classification itself is unchanged.

## 2. The valuation-pair lemma

For odd p, if X,Y are integers with

```
v_p(X)=v_p(Y)=m,
v_p((X+Y)(X-Y))=2r>2m,
```

then

```
{v_p(X+Y), v_p(X-Y)} = {m, 2r-m}.
```

Indeed, (X+Y)+(X-Y)=2X and (X+Y)-(X-Y)=2Y, so the two valuations cannot both exceed m; their sum is 2r and neither is below m. If v_p(X) != v_p(Y), both X+Y and X-Y have valuation min(v_p(X),v_p(Y)).

## 3. Proof on ordinary-edge atoms

Consider u=(A,C), with a=r_A>0, c=r_C>0, and B,D,E,G p-adic units. Since p divides N, M-18 gives a+c odd, so a != c.

Suppose a>c. Then v_p(F)=c, so v_p(EF)=v_p(BC)=c. The identity

```
(EF+BC)(EF-BC)=A^2 D^2
```

has valuation 2a. The valuation-pair lemma gives

```
{v_p(EF+BC), v_p(EF-BC)} = {c, 2a-c}.
```

Since v_p(AD)=a,

```
v_p(t1) = a-v_p(EF+BC) is either a-c or c-a,
|v_p(t1)| = a-c.
```

The other parameters are units: EG is a unit while AC is divisible by p; and FG has valuation c<a=v_p(AB), so v_p(FG+AB)=c=v_p(CD).

If c>a, the same calculation with v_p(F)=a gives

```
{v_p(EF+BC), v_p(EF-BC)} = {a, 2c-a},
|v_p(t3)| = c-a,
```

while t1,t2 are units. Cyclic symmetry gives the v=(A,B) and e=(B,C) cases.

The correction to M-24 is important: cancellation in the selected denominator does not merely increase a positive valuation. It can make that denominator have valuation 2a-c, in which case the selected torsion valuation is negative, with the same exact magnitude a-c.

## 4. Proof on diagonal atoms

For q_A=(A,D), put a=r_A>0 and d=r_D>0. Then

```
v_p((EF+BC)(EF-BC)) = 2(a+d).
```

Here EF and BC are p-adic units. Since p is odd, exactly one of EF+BC and EF-BC is a unit and the other has valuation 2(a+d). Consequently

```
v_p(t1) is either +(a+d) or -(a+d),
|v_p(t1)| = a+d.
```

K-02 makes t1 the unique nonunit. The q_B,q_C cases follow cyclically.

If p divides D but not ABC, the same argument applies to all three product-difference identities: each t_i has valuation +r_D or -r_D. All three would be nonunits, contradicting K-02. This recovers the D-only exclusion in M-25.

## 5. Proof on singleton supports

Suppose p divides A and not BCD, and put a=r_A>0. Then EF and BC are units, while

```
v_p((EF+BC)(EF-BC)) = 2a.
```

Exactly one of the two factors is a unit and the other has valuation 2a. Since v_p(AD)=a, v_p(t1) is +a or -a, so |v_p(t1)|=a. The other two parameters are units because their denominators are a unit plus a term divisible by p, and their numerators are units. Cyclic symmetry handles singleton B and singleton C.

## 6. Composition with the matrix and dual-K4 programme

M-22 reconstructs the six atom parities from six observations. M-23–M-25 identify the unique torsion index from the physical support stratum (and the valuation leader for u,v,e). M-32 adds the exact magnitude of that index valuation.

Separately, M-28–M-31 map the same physical support strata to either zero or one edge of the dual genus-five quotient K4, then to the two incident elliptic-half Kummer vectors. These are complementary data:
- the original physical K4 support plus endpoint valuations determines i(p) and |v_p(t_i)|;
- the second/sum K4 determines the local half-Kummer support pattern;
- the sign of v_p(t_i), equivalently which sum/difference factor carries the high valuation, is still missing.

For ordinary atoms the exact magnitude is the endpoint valuation gap; for diagonal atoms it is the sum of the endpoint valuations. These must not be conflated with the atom exponent min(r_X,r_Y) when translating to master-tuple coordinates.

## 7. Scope and open questions

- M-32 is restricted to odd p dividing N in the all-odd rank-two Kummer-T branch.
- It does not determine the sign of the selected torsion valuation or the signed factor Delta_i^±.
- It does not identify a local Selmer obstruction on the four genus-five elliptic quotients.
- It gives no height bound and no global perfect-cuboid obstruction.
- The next arithmetic target is to express the sign choice in master-tuple or sum-K4 coordinates, then compare the resulting simultaneous four-quotient local Kummer classes.

## 8. Crosslinks

- M-22: MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md
- M-23: TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md
- M-24: ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md
- M-25: DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md
- M-28–M-31: GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md, GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md, and PHYSICAL_SUPPORT_TO_DUAL_GENUS_FIVE_K4_2026-12-10.md
- M-27/M-29: GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md and GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md

## M-34 combined prime fingerprint
The exact magnitude table here is now combined with the M-28 sum-edge parity table and M-30/M-31 quotient-face support in `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md`. This makes the distinction explicit: the torsion valuation can be nonzero and completely weighted even when the genus-five half-Kummer parity image is zero (notably on `u`, singleton `A`, and singleton `C`). The sign remains the missing variable.



## M-35 signed residue-character refinement
The sign is now expressed by the normalized leading-unit ratio of the equal-valuation factors in the selected product-difference identity. Its two possible values give the two signs of v_p(t_i) exactly; each ratio factors into two local orientation signs. See TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md. The physical support and M-34 parity data do not yet determine these signs.


## Three-triangle star-code crosslink

M-32 supplies the endpoint gaps/sums that feed the three matching normalizers. Composing those weights with M-76/M-78/M-82 yields the exact star code in `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md`: the selected torsion index determines one p-divisible normalized leg in each matching triangle, and the three legs share a physical vertex. This geometric encoding does not determine the sign of v_p(t_i), which remains the Gaussian-channel coordinate.

## Weighted three-triangle star crosslink (M-83)

M-32's torsion magnitudes now have a direct geometric companion across all three matching triangles. The unique sum-leg and repeated gap recover the endpoint valuations on every atom support. M-32 then distinguishes ordinary and diagonal supports by whether the selected torsion magnitude is the gap or the sum. See WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md.
