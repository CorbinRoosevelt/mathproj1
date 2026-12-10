# The signed torsion character: an exact residue formula

**Date:** 2026-12-10  
**Claim:** M-35  
**Status:** exact local valuation-sign theorem in the odd-prime all-odd rank-two Kummer-T branch. It isolates the missing sign as a product of two local orientation characters. It does not prove either sign occurs for an actual perfect cuboid, and it is not a global obstruction.

## 1. The three product-difference identities

Write
\[
(X_1,Y_1,H_1)=(EF,BC,AD),\quad (X_2,Y_2,H_2)=(EG,AC,BD),\quad (X_3,Y_3,H_3)=(FG,AB,CD).
\]
Then
\[
(X_i+Y_i)(X_i-Y_i)=H_i^2,\qquad t_i=\frac{X_i-Y_i}{H_i}.
\]
For every allowed prime-support row in M-23--M-25, when t_i is the unique nonunit, the two summands X_i,Y_i have the same p-adic valuation m_i, while alpha_i=v_p(H_i)>m_i. This is precisely the equal-valuation cancellation situation behind M-32.

Define the normalized leading-unit ratio
\[
\rho_i(p)=\overline{\frac{X_i/p^{m_i}}{Y_i/p^{m_i}}}\in\mathbb F_p^\times.
\]
Since X_i^2-Y_i^2=H_i^2 and 2 alpha_i>2 m_i, one has rho_i(p)^2=1, hence rho_i(p) is +1 or -1.

**Theorem (M-35).**
\[
v_p(t_i)=\begin{cases} +(\alpha_i-m_i),&\rho_i(p)=+1,\\ -(\alpha_i-m_i),&\rho_i(p)=-1.\end{cases}
\]
If rho_i=+1, X_i-Y_i is the high-valuation factor and X_i+Y_i has valuation m_i. The product identity gives v_p(X_i-Y_i)=2 alpha_i-m_i, hence v_p(t_i)=alpha_i-m_i. If rho_i=-1, the roles of sum and difference reverse, so v_p(X_i-Y_i)=m_i and v_p(t_i)=m_i-alpha_i.

Thus the sign is exactly the residue sign of the normalized ratio X_i/Y_i.

## 2. Factorization into two local orientation characters

The same residue splits into two square-root orientation signs. Ratios below are normalized by their common p-adic valuation before reduction.

For t_1, the relevant equal valuations are v_p(E)=v_p(B) and v_p(F)=v_p(C), and
\[
\rho_1=\underbrace{\overline{E/B}}_{\epsilon_{E,B}}\underbrace{\overline{F/C}}_{\epsilon_{F,C}}.
\]
The identities (E-B)(E+B)=A^2 and (F-C)(F+C)=A^2 show each factor is in {+1,-1}.

Cyclically,
\[
\rho_2=\overline{E/A}\,\overline{G/C},\qquad
\rho_3=\overline{F/A}\,\overline{G/B}.
\]
The corresponding square identities are (E-A)(E+A)=B^2, (G-C)(G+C)=B^2, (F-A)(F+A)=C^2, and (G-B)(G+B)=C^2. These formulas are valid on the support strata where the corresponding t_i is selected. Each normalized ratio is a sign because its squared ratio is congruent to 1 modulo p.

This refines M-32: the sign is a product of two local orientations of right-triangle hypotenuse/leg pairs, not merely an arbitrary choice between Delta_i^+ and Delta_i^-.

## 3. What the second K4 sees, and what it misses

The genus-five half-Kummer graph uses the six sums B+E, B+G, B+D, E+G, E+D, G+D. A factor such as epsilon_E,B=-1 is equivalent to p dividing E+B, while +1 is equivalent to p dividing E-B. Thus some orientation bits are visible as vanishing of a sum-K4 edge, but M-28 records only valuation parity of those six sums.

For a selected t_1 row, epsilon_E,B is visible through B+E, but epsilon_F,C belongs to the omitted pair F,C. For a selected t_2 row, both orientation pairs (E,A) and (G,C) are outside the six-edge sum K4. For a selected t_3 row, epsilon_G,B is visible through B+G, while epsilon_F,A is outside it.

Consequently the M-28/M-34 parity matrices cannot determine the torsion sign: they forget whether an even valuation is zero or positive, and they omit some relevant hypotenuse/leg pairs entirely. The rank-five Kummer matrix and its common-twist kernel do not restore this lost residue information.


## 5. Both signs in positive integer models of the product identity

The product-difference identity by itself does not force one sign, even if X and Y are required to be positive. For q=p^k, set u=1 and choose v=1+q for the positive-sign model or v=q-1 for the negative-sign model. Put X=u^2+v^2, Y=2uv, H=|u^2-v^2|. Then X>Y>0 and X^2-Y^2=H^2. In the first model, X/Y is 1 modulo p and v_p((X-Y)/H)=+k; in the second, X/Y is -1 modulo p and v_p((X-Y)/H)=-k. Multiplying X,Y,H by p^m gives arbitrary common valuation m and alpha=m+k. The companion audit checks 120 such exact integer cases for p=3,5,7,11,13.

This is a sharp demonstration that positivity plus the single product-difference identity does not settle the sign. It is **not** a perfect-cuboid example: it does not impose the additional factorization X=EF, Y=BC together with all six Pythagorean equations. Those coupled constraints are precisely where a further sign rule, if one exists, would have to come from.

## 6. Weighted extension suggested by the formula

The next matrix should not be another binary incidence matrix. For each prime and selected index i, record the support atom and i(p), m_i and alpha_i, the two orientation signs in rho_i, and the valuations of both members of each corresponding sum/difference pair.

For t_1, the omitted pair is (F-C,F+C); for t_2, the pairs are (E-A,E+A) and (G-C,G+C); for t_3, the omitted pair is (F-A,F+A). This augmented data can be compared with the E1 signed gcd channels and with the four elliptic-half local coordinates.

## 7. Scope and proof boundary

- M-35 is an exact local consequence of the three product-difference identities, valid for odd p in the all-odd rank-two Kummer-T branch whenever t_i is the unique nonunit.
- It recovers the sign from a residue character, but does not determine that character from the physical atom alone.
- The formula does not show both signs are realized by global perfect-cuboid candidates. It proves that the existing support, magnitude, and F2 parity data do not include the residue character.
- No Selmer contradiction, height bound, or unrestricted nonexistence theorem follows.

## 8. Crosslinks

- M-24/M-25: ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md and DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md
- M-32: EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md
- M-28--M-31: GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md and GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md
- M-34: UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md
- E1 signed channels: MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md

## M-36 coupled 5-adic sign test
The sign is not selected even after imposing all four coupled Pythagorean square equations in the q_A stratum at p=5. The local example A=25,B=1,C=32 has E²=626,F²=1649,G²=1025,D²=1650, all square in Q_5; the two E-root branches reverse rho_1 and v_5(t_1)=±3 while t_2,t_3 remain units. See `Q_A_5ADIC_TORSION_SIGN_LOCAL_FIBER_2026-12-10.md` (M-36). This does not establish a global integer lift.


## M-37 master-tuple realization crosslink

The residue character factors in master coordinates as rho_1=overline(W_1/V_1)·overline(W_2/V_2). The local involution a/b↦−b/a preserves U_1/V_1 and flips W_1/V_1, showing that the master and E1 square equations do not select the sign on the Q_5 q_A fiber. See `MASTER_TUPLE_5ADIC_TORSION_SIGN_INVOLUTION_2026-12-10.md`.


## M-41 Gaussian signed-channel crosslink (2026-12-10)

The q_A torsion sign rho_1 is now identified with Peschmann's Gaussian gcd bundle: rho_1=+1 iff p divides G_-=gcd(am-bn,an-bm)=d_{++}d_{--}, and rho_1=-1 iff p divides G_+=gcd(am+bn,an+bm)=d_{+-}d_{-+}. Peschmann 2604.28072 Theorem 2.1 already gives the disjoint product g_+g_-=g; M-41 resolves the four signed subchannels and links them to M-38. Since G_±²|f1, q_A primes have f1 valuation at least two and cannot be generic exponent-one blockers. See GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md.


## M-42 Gaussian-channel completion

The q_A sign bit rho_1=-1 is exactly the indicator that p divides Peschmann's G_+=d_{+-}d_{-+}; rho_1=+1 is detected by G_-=d_{++}d_{--}. M-42 composes this with the local involution and proves that the complete M-28/M-34 half-Kummer parity data can stay fixed while rho_1 changes. See GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md.


## M-49 master-gcd extension

For every odd p|g=gcd(U_1,U_2), the physical support table forces t_1 to be the unique nonunit, including the g-internal parts of the ordinary atoms u and v. The residue ρ_1=(E/B)(F/C) then equals (W_1/V_1)(W_2/V_2), and the four signed d-channels show that it is exactly the G_-/G_+ channel bit. This extends the q_A-only E1 crosswalk of M-41/M-42 to all g-primes. See FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md.
