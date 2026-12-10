# Ordinary-edge atom to torsion-index theorem

**Date:** 2026-12-10  
**Claim:** M-24  
**Status:** exact valuation theorem for the three atoms joining pairs among A,B,C. It completes the atom-to-index map on these three strata for odd primes in N, within the all-odd rank-two Kummer-T branch. It is not a global cuboid obstruction.

## 1. Statement

Let
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2,
\]
and
\[
t_1=\frac{AD}{EF+BC},\qquad
t_2=\frac{BD}{EG+AC},\qquad
t_3=\frac{CD}{FG+AB}.
\]
Let p be an odd prime in one of the three ordinary-edge atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C).
\]
Write \(r_X=v_p(X)\) for \(X=A,B,C\). Since p divides exactly two of A,B,C, the third is a p-unit and D is a p-unit.

If p divides N=sf(ABCD/2), then the two positive valuations in its atom have opposite parity, hence are unequal. In the all-odd rank-two Kummer-T branch, where exactly one \(t_i\) is p-nonunit, the index is determined by the larger physical edge valuation:

| Atom | Compare | Unique nonunit parameter |
|---|---|---|
| \(u=(A,C)\) | \(r_A>r_C\) | \(t_1\) |
| \(u=(A,C)\) | \(r_C>r_A\) | \(t_3\) |
| \(v=(A,B)\) | \(r_A>r_B\) | \(t_1\) |
| \(v=(A,B)\) | \(r_B>r_A\) | \(t_2\) |
| \(e=(B,C)\) | \(r_B>r_C\) | \(t_2\) |
| \(e=(B,C)\) | \(r_C>r_B\) | \(t_3\) |

In words: the unique nonunit \(t_i\) is indexed by the endpoint among A,B,C having the larger p-adic valuation, using A↦1, B↦2, C↦3.

## 2. Proof for u=(A,C)

Put \(a=v_p(A)\), \(c=v_p(C)\), so \(a,c>0\), while \(B,D,E,G\) are p-units. The valuation of F is
\[
v_p(F)=\min(a,c),
\]
because \(F^2=A^2+C^2\) and the two summands have unequal valuations whenever a≠c.

If \(a>c\), then \(v_p(F)=c\). For \(t_2\), both EG and AC have valuations 0 and a+c respectively, so its denominator is a unit and \(t_2\) is a unit. For \(t_3\), FG has valuation c while AB has valuation a, so \(v_p(FG+AB)=c\), and the numerator CD has valuation c; hence \(t_3\) is a unit. For \(t_1\), both EF and BC have valuation c, so
\[
v_p(EF+BC)\ge c.
\]
Its numerator AD has valuation a, so
\[
v_p(t_1)\ge a-c>0.
\]
Thus \(t_1\) is the only nonunit. Notice that possible cancellation in EF+BC can only increase this positive valuation; it cannot change the index.

If \(c>a\), then \(v_p(F)=a\). Now EF has valuation a and BC has valuation c, so \(v_p(EF+BC)=a\), making \(t_1\) a unit. The denominator of \(t_2\) is again a unit. For \(t_3\), FG and AB both have valuation a, so \(v_p(FG+AB)\ge a\), while CD has valuation c; hence
\[
v_p(t_3)\ge c-a>0.
\]
Thus \(t_3\) is the only nonunit. Again, cancellation only strengthens the strict inequality.

This proof explicitly handles the potentially troublesome equal-valuation sums: they occur in the denominator of the parameter that is forced nonunit, and cancellation cannot move the nonunit status to another coordinate.

## 3. Cyclic cases

The cyclic permutation
\[
(A,B,C;E,F,G;t_1,t_2,t_3)
\mapsto
(B,C,A;G,E,F;t_2,t_3,t_1)
\]
preserves the defining equations and torsion formulas. Applying the proved u-case gives the v and e rows of the table. This is an exact symmetry argument, not a numerical pattern.

## 4. Connection with the six-atom parity decoder

M-18 says that for p in an atom joining lengths \(L_r,L_s\),
\[
p\mid N\iff |v_p(L_r)-v_p(L_s)|\equiv1\pmod2.
\]
Consequently, in u,v,e, every p|N has unequal endpoint valuations, so M-24 applies. M-22 reconstructs the six atom parity coordinates from six binary observations; M-24 then adds a weighted layer unavailable to the F2 decoder: the sign of the endpoint valuation difference selects the torsion index.

For p in u,v,e, the pipeline is now:
\[
\text{atom label}+\operatorname{sgn}(r_X-r_Y)
\longrightarrow \text{unique }t_i
\longrightarrow \operatorname{sgn}v_p(t_i)=+
\]
where the last sign is positive because the estimates in the proof show a positive valuation. In the all-odd T branch, the existing exact-one theorem additionally says this positive valuation is odd.

This is compatible with M-23: the ordinary-edge atoms each force one of the three t-indices to be a unit by the endpoint-pair support restriction. M-24 identifies which of the two remaining indices is nonunit.

## 5. What remains open

- For q_A=(A,D), q_B=(B,D), q_C=(C,D), all three torsion numerators contain D, so the simple endpoint-support lemma does not distinguish the index. The valuations of the sums \(EF+BC\), \(EG+AC\), \(FG+AB\) must be studied together with the Pythagorean relation among A,G,D (and cyclic analogues).
- A prime in no atom may divide only one of A,B,C,D. M-23 restricts the possible indices, but a full weighted classification of the D-only case remains open.
- M-24 does not determine the exact value of \(v_p(t_i)\), only its strict positivity. It does not identify the selected signed \(\Delta_i^\pm\) without the remaining valuation data.
- The theorem does not apply to O-target branches, rank three, or arbitrary triples of rational parameters; the unique-index conclusion is branch-specific.
- It does not prove that any of the formal atom/exponent patterns is globally realizable by a perfect cuboid, and it gives no nonexistence result.

## 6. Research consequence

The six physical atoms split naturally into two classes for torsion-index recovery. The three ordinary-edge atoms u,v,e are now solved at the level of the index: the valuation leader chooses the index. The three diagonal atoms q_A,q_B,q_C are the genuinely difficult strata. This suggests concentrating the next local analysis on q-atoms and on the D-only case, rather than continuing to search blindly for a six-by-six atom-to-index lookup table.


## Diagonal-atom/index completion (M-25, 2026-12-10)

For odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, a prime in \(q_A=(A,D)\), \(q_B=(B,D)\), or \(q_C=(C,D)\) forces respectively \(t_1,t_2,t_3\) to be nonunit: the relevant product-difference identity has valuation \(2(v_p(L)+v_p(D))\), and oddness of \(p\) makes one sum/difference factor a unit and the other have that full valuation. A prime supported only on \(D\) would force all three \(t_i\) nonunit and is therefore impossible by K-02. Combined with M-23 and M-24, this completes the unique T-index classification for all six atom types and singleton \(A,B,C\) supports. The sign of the selected valuation still depends on which sum/difference factor carries \(p\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md (M-25).


## Diagonal-atom/index completion (M-25, 2026-12-10)

For odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, a prime in \(q_A=(A,D)\), \(q_B=(B,D)\), or \(q_C=(C,D)\) forces respectively \(t_1,t_2,t_3\) to be nonunit: the relevant product-difference identity has valuation \(2(v_p(L)+v_p(D))\), and oddness of \(p\) makes one sum/difference factor a unit and the other have that full valuation. A prime supported only on \(D\) would force all three \(t_i\) nonunit and is therefore impossible by K-02. Combined with M-23 and M-24, this completes the unique T-index classification for all six atom types and singleton \(A,B,C\) supports. The sign of the selected valuation still depends on which sum/difference factor carries \(p\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md (M-25).


## M-28 crosslink — valuation fingerprints on the second K4

M-24 supplies the unequal endpoint valuations that control the `BE` and `BG` sum parities for ordinary-edge atoms `v` and `e`. M-28 extends this to all six physical atom strata and maps the resulting six sum bits into the three genus-five half-point Kummer vectors. See `GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md`.
