# Coupled 5-adic square-root system does not select the torsion sign

**Date:** 2026-12-10  
**Claim:** M-36  
**Status:** exact local countermodel to any sign rule derived solely from the coupled Pythagorean equations and the q_A 5-adic support/valuation data. Both signs occur on Q_5-points satisfying all four square equations and the unique-nonunit T-index condition. This is not a global integer cuboid and does not exclude additional global constraints.

## 1. A q_A local model at p=5

Fix the integer edge coordinates
\[
A=25,\qquad B=1,\qquad C=32.
\]
Then the four required squares are
\[
E^2=A^2+B^2=626,\quad F^2=A^2+C^2=1649,
\]
\[
G^2=B^2+C^2=1025=25\cdot41,\quad
D^2=A^2+B^2+C^2=1650=25\cdot66.
\]
All four right-hand sides are squares in Q_5:
- 626 and 1649 are 5-adic units with square residues 1 and 4 modulo 5;
- 41 and 66 are 5-adic units with square residue 1 modulo 5, so G=5 sqrt(41) and D=5 sqrt(66) exist in Q_5.

Thus there are simultaneous Q_5 roots E,F,G,D satisfying every coupled Pythagorean equation. Their valuations are
\[
v_5(A)=2,\quad v_5(B)=v_5(C)=0,\quad
v_5(E)=v_5(F)=0,\quad v_5(G)=v_5(D)=1.
\]
The unique physical atom containing 5 is q_A=(A,D)=(A,G) at the support level; all other five atoms are 5-adic units. This is the diagonal-atom stratum of M-25.

## 2. Both torsion signs occur on this same local support

Choose the 5-adic square-root branches with
\[
E\equiv 1\pmod5,\qquad F\equiv2\pmod5,\qquad C\equiv2\pmod5.
\]
Then
\[
\rho_1=\overline{EF/(BC)}\equiv (1\cdot2)/(1\cdot2)=+1\pmod5.
\]
Keep A,B,C,F,G,D fixed and replace E by its other valid 5-adic square root, so E\equiv-1 mod 5. Then
\[
\rho_1\equiv(-1\cdot2)/(1\cdot2)=-1\pmod5.
\]
The equations involve E only through E^2, so this branch change preserves all four coupled square equations and every valuation/support datum.

Now v_5(AD)=2+1=3 and
\[
(EF+BC)(EF-BC)=A^2D^2,\qquad v_5(A^2D^2)=6.
\]
Since EF and BC are units, exactly one of EF+BC and EF-BC is a 5-adic unit. Therefore
\[
\rho_1=+1\Rightarrow v_5(EF-BC)=6\Rightarrow v_5(t_1)=+3,
\]
\[
\rho_1=-1\Rightarrow v_5(EF+BC)=6\Rightarrow v_5(t_1)=-3.
\]
Both signs are realized by Q_5-points of the full four-square system with the same q_A support and the same endpoint valuations.

## 3. The unique-nonunit T condition also survives

Using
\[
t_1=(EF-BC)/(AD),\quad t_2=(EG-AC)/(BD),\quad t_3=(FG-AB)/(CD),
\]
we have
\[
v_5(EG)=1<2=v_5(AC),\quad v_5(FG)=1<2=v_5(AB),
\]
so
\[
v_5(t_2)=1-1=0,\qquad v_5(t_3)=1-1=0.
\]
Thus exactly t_1 is nonunit, as required by K-02. The example also has
\[
v_5(A)+v_5(G)+v_5(D)=2+1+1=4,
\]
matching the minimum 5-adic product valuation required by Plick's 5^4 theorem on the q_A triple (A,G,D). That condition therefore does not select the torsion sign either.

## 4. What this proves—and what it does not

**Proved:** no rule depending only on the q_A atom label, the endpoint valuations (2,1), the coupled equations E^2=A^2+B^2, F^2=A^2+C^2, G^2=B^2+C^2, D^2=A^2+B^2+C^2, the unique-nonunit T-index condition, or the Plick 5^4 valuation budget can force the sign of v_5(t_1). Both signs occur in the same 5-adic local fiber.

**Not proved:** that either local branch lifts to a positive integer solution of all four square equations; that both signs occur for global Euler bricks with integer D; or that both signs occur for a perfect cuboid. The real-positive integer square-root condition is a global Diophantine constraint and is not replaced by local 5-adic solvability.

The obstruction search must therefore move beyond the bare Pythagorean square equations and atom valuation data. A viable next source of information is the master-tuple/E1 parameterization or a genuinely global height/elliptic-quotient condition that correlates the chosen square-root branches.

## 5. Reproducibility

`qA_5adic_torsion_sign_local_audit.py` constructs the two 5-adic square-root branches by Hensel lifting modulo increasing powers of 5, verifies all four square equations to the requested precision, and checks the two opposite rho_1 signs and the valuations of t_1,t_2,t_3. It is a finite precision audit of the exact Hensel argument above, not a global cuboid search.

## 6. Crosslinks

- M-35 signed residue character: `TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md`
- M-25 diagonal support/index theorem: `DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md`
- M-32 exact valuation magnitudes: `EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md`
- M-14 unique 5-atom and Plick budget: `E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md`
- M-34 unified local fingerprint: `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md`

## M-37 master-parameter crosslink

The two M-36 branches are also visible directly in the local Euclid parameters: for A/B=25, x=a/b solves x²−50x−1=0, with roots 25±√626. The involution x↦−1/x preserves A/B but reverses E/B, and it preserves both master and E1 square conditions. See `MASTER_TUPLE_5ADIC_TORSION_SIGN_INVOLUTION_2026-12-10.md`. This remains local; no positive coprime integer parameter lift is asserted.
