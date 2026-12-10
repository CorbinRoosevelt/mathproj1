# Master-tuple involution preserves the square conditions and reverses the 5-adic torsion sign

**Date:** 2026-12-10  
**Claim:** M-37  
**Status:** exact local theorem on the (\mathbb Q_5)-master-parameter fiber above the M-36 (q_A) support point. The two signs survive the master-square and E1 square conditions. This does not prove that either branch has a positive coprime integer Euclid-parameter lift.

## 1. Physical-to-master ratios

Use the standard master-tuple coordinates
\[
A=U_1U_2/g,\quad B=V_1U_2/g,\quad C=U_1V_2/g,
\]
\[
E=W_1U_2/g,\quad F=U_1W_2/g,
\]
where
\[
U_1=a^2-b^2,\ V_1=2ab,\ W_1=a^2+b^2,
\qquad
U_2=m^2-n^2,\ V_2=2mn,\ W_2=m^2+n^2.
\]
The relevant ratios, independent of the common scale, are
\[
\frac AB=\frac{U_1}{V_1},\quad
\frac AC=\frac{U_2}{V_2},\quad
\frac EB=\frac{W_1}{V_1},\quad
\frac FC=\frac{W_2}{V_2}.
\]
In particular the M-35 residue character is
\[
\boxed{\rho_1=
\overline{\frac{W_1}{V_1}}\,
\overline{\frac{W_2}{V_2}}}
\]
on the (q_A), (p=5) stratum, where (B,C,E,F) are 5-adic units.

## 2. The Euclid-parameter involution

Put (x=a/b\). Then
\[
\frac{U_1}{V_1}=\frac{x^2-1}{2x},\qquad
\frac{W_1}{V_1}=\frac{x^2+1}{2x}.
\]
The involution
\[
\boxed{x\longmapsto -1/x}
\]
has the exact effects
\[
\frac{(-1/x)^2-1}{2(-1/x)}
=\frac{x^2-1}{2x},\qquad
\frac{(-1/x)^2+1}{2(-1/x)}
=-\frac{x^2+1}{2x}.
\]
Thus it preserves the first face-ratio (A/B), reverses the normalized hypotenuse orientation (E/B), and leaves its square unchanged. The same involution (y=m/n\mapsto-1/y) preserves (U_2/V_2=A/C) and reverses (W_2/V_2=F/C).

These are genuine involutions on the local projective Euclid-parameter lines over (\mathbb Q_5). They need not preserve the positive-real or positive-integer Euclid domain; that is an essential global caveat.

## 3. Explicit (q_A) local fiber

For M-36, the physical ratios are
\[
A/B=25,\qquad A/C=25/32.
\]
The first Euclid ratio is obtained from
\[
\frac{x^2-1}{2x}=25,
\quad x_\pm=25\pm\sqrt{626},
\]
and
\[
\frac{x_\pm^2+1}{2x_\pm}=\pm\sqrt{626}.
\]
For the second pair,
\[
\frac{y^2-1}{2y}=25/32,
\quad y_\pm=\frac{25\pm\sqrt{1649}}{32},
\]
and
\[
\frac{y_\pm^2+1}{2y_\pm}
=\pm\frac{\sqrt{1649}}{32}.
\]
Choose the 5-adic roots with
\[
\sqrt{626}\equiv1\pmod5,\qquad
\sqrt{1649}\equiv2\pmod5.
\]
Then (x_+\equiv1\), (x_-\equiv-1\), and (y_+\equiv1\pmod5). Hence
\[
\overline{E/B}=\pm1,\qquad
\overline{F/C}=+1,
\]
so the two first-pair branches give (\rho_1=\pm1). This is exactly the M-36 pair (E\equiv\pm1,F\equiv2,C\equiv2,B\equiv1\pmod5).

The four square equations are retained: (E^2=A^2+B^2) and (F^2=A^2+C^2) are the two Euclid identities; the master condition is
\[
M=(V_1U_2)^2+(U_1V_2)^2=g^2(B^2+C^2),
\]
and the E1/space-diagonal condition is
\[
f_1=(W_1U_2)^2+(U_1V_2)^2=g^2(E^2+C^2)
=g^2(A^2+B^2+C^2).
\]
For the M-36 ratios, (B:C=1:32), so these last two square conditions are precisely the already verified (G^2=1025) and (D^2=1650) conditions, up to common square scaling. The involution changes only the sign of (W_1/V_1); both (M) and (f_1) are unchanged because they involve the corresponding quantities quadratically. The (F)-equation is also unchanged.

Therefore both signs occur on the same (\mathbb Q_5)-local master-parameter fiber while retaining the master square and the E1 square condition. Since the physical ratios and all four squared lengths are unchanged, the M-36 valuation pattern (v_5(A)=2), (v_5(G)=v_5(D)=1), and (B,C,E,F\in\mathbb Z_5^\times) is unchanged; so are (v_5(t_1)=\pm3) and (v_5(t_2)=v_5(t_3)=0).


## 4. Positive Euclid pairs do not select the orientation by themselves

The local involution need not preserve the positive-real domain, but even positivity, coprimality, opposite parity, and the valuation condition on one Euclid pair do not determine its orientation residue. Two elementary examples are
\[
(a,b)=(26,1):\quad (U_1,V_1,W_1)=(675,52,677),
\]
\[
(a,b)=(24,1):\quad (U_1,V_1,W_1)=(575,48,577).
\]
Both pairs are positive, coprime, and of opposite parity; in both, \(v_5(U_1)=2\) and \(v_5(V_1)=0\). Yet
\[
\overline{W_1/V_1}=+1\quad\text{for }(26,1),\qquad
\overline{W_1/V_1}=-1\quad\text{for }(24,1).
\]
This is only a one-pair witness. It does not show that either pair can be completed by a second positive Euclid pair satisfying both the master and E1 square conditions, nor that the exact integer gcd normalization agrees with M-36. It does show that the sign is not excluded by the positivity/coprimality/valuation conditions on the first Euclid pair alone.

## 5. E1 gcd data: what is and is not settled

The master/E1 square *equations* do not distinguish the two branches. This is stronger than the M-36 observation that changing the local square root (E\mapsto-E) preserves the four square equations: M-37 identifies that sign change with the explicit local Euclid-parameter involution (a/b\mapsto-b/a).

However, a (\mathbb Q_5)-parameter pair does not carry the global conditions (a,b,m,n\in\mathbb Z_{>0}), (gcd(a,b)=gcd(m,n)=1), opposite parity, or the exact integer identity (g=\gcd(U_1,U_2)). Nor does the local argument compute all global signed gcd channels or the full 29-expression blocker data from Peschmann's E1 paper. Those conditions could still distinguish or exclude a branch after rational/integer descent.

**Conclusion:** no sign rule follows from the local master parametrization, the master square, and the E1 square alone. The unresolved question is whether the positive rational/integer Euclid domain plus its coprimality and exact gcd normalization can eliminate one of the local branches. No global perfect-cuboid obstruction or counterexample is obtained.

## 6. Reproducibility and links

This is an exact algebraic involution; the radical residues are checked by (626\equiv1\) and (1649\equiv4\pmod5), both nonzero squares in (\mathbb F_5), with the selected roots (1) and (2). It composes with the M-36 Hensel audit.

- M-36: `Q_A_5ADIC_TORSION_SIGN_LOCAL_FIBER_2026-12-10.md`
- M-35: `TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md`
- Master/E1 gcd split: `MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md`
- Peschmann's standard master-tuple reduction is reported in arXiv:2604.28072; the E1 norm and its unresolved universal blocker are described in arXiv:2605.00573. The latter's universal blocker remains conjectural, not an input to this local proof.


## M-38 integer-point comparison

The local involution in M-37 does not by itself produce two rational parameter lifts above one fixed ratio point. However, M-38 finds two different positive integer Master-Hits with the same q_A 5-adic E1-gcd signature and opposite torsion signs, carried by d_{++} and d_{+-}. Both satisfy the observed 29-expression exponent-one blocker condition; neither has f_1 square. This isolates the additional f_1=□ condition as the remaining possible global discriminator.
See `QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md`.


## M-42 Gaussian-channel interpretation

The involution's sign flip is not merely a change in an abstract residue: M-41 identifies it exactly with switching between Peschmann's disjoint Gaussian gcd bundles G_- and G_+. M-42 shows that the half-Kummer parity matrices remain blind to this switch, so the Gaussian channel is the missing signed coordinate. See GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md.
