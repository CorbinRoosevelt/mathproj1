# Cross-triangle Euclid-factor compensation law in the all-odd Kummer-T branch

**Date:** 2026-12-10  
**Claim:** M-85  
**Status:** exact prime-by-prime theorem for odd p|N in the all-odd rank-two Kummer-T branch. It converts the global diagonal-sum square into a signed cross-triangle factor rule and, on q_A, identifies the Gaussian G+/G- channel with a parity pattern in the other two matching triangles. It is a necessary compatibility condition, not a global obstruction.

## 1. Three Euclid pairs and the global square

Use the three matching-derived primitive right triangles and their Euclid parameters (m_i,n_i), with m_i>n_i>0, gcd(m_i,n_i)=1, and m_i+n_i odd. Exactly one numerator leg is even. Relabel it as triangle 3. The all-odd T-branch half-angle coordinates then have the form
\[
t_1=(m_1-n_1)/(m_1+n_1),\quad
t_2=(m_2-n_2)/(m_2+n_2),\quad
t_3=n_3/m_3.
\]
Put C_i=m_i(m_i+n_i). The diagonal-sum identity M-15 is
\[
\boxed{C_1C_2C_3=W^2}
\tag{1}
\]
for an integer W>0. This is the Euclid-parameter form of the all-odd T-target square product(1+t_i) in Q*².

For every odd p|N, the full-N allocation theorem K-02 says there is a unique index i for which e_i=v_p(t_i) is nonzero; e_i is odd, and e_j=e_k=0 for the other two indices.

## 2. Exact valuation of the selected factor

**Lemma.** For the unique nonunit index i,
\[
\boxed{v_p(C_i)=\max(0,-e_i).}
\tag{2}
\]

For i=1 or 2, t_i=(m_i-n_i)/(m_i+n_i). If e_i>0, p divides m_i-n_i; since p is odd and gcd(m_i,n_i)=1, both m_i and m_i+n_i are p-units, so v_p(C_i)=0. If e_i<0, p divides m_i+n_i, m_i is a p-unit, and v_p(C_i)=v_p(m_i+n_i)=-e_i.

For i=3, t_3=n_3/m_3. If e_3>0, p divides n_3 and both m_3,m_3+n_3 are units. If e_3<0, p divides m_3, m_3+n_3 is a unit, and v_p(C_3)=v_p(m_3)=-e_3. This proves (2).

## 3. Exact valuation of the two unit-triangle factors

For j not equal to i, the curve equation N eta_j²=t_j(1-t_j²), together with e_j=0, implies that v_p(1-t_j²) is a positive odd integer. Since p is odd, t_j is congruent to +1 or -1 modulo p.

**Lemma.** For either unit index j,
\[
\boxed{
v_p(C_j)=
\begin{cases}
v_p(1+t_j),&t_j\equiv-1\pmod p,\\
0,&t_j\equiv+1\pmod p.
\end{cases}}
\tag{3}
\]
The first value is positive and odd.

For j=1,2, if t_j is -1 modulo p then p divides m_j, m_j+n_j is a unit, and 1+t_j=2m_j/(m_j+n_j); hence v_p(C_j)=v_p(1+t_j). If t_j is +1 modulo p then p divides n_j and C_j is a unit. For j=3, t_3=n_3/m_3. If t_3 is -1 modulo p then p divides m_3+n_3, m_3 is a unit, and 1+t_3=(m_3+n_3)/m_3. If t_3 is +1 modulo p then m_3,m_3+n_3 are units. This proves (3).

## 4. The cross-triangle compensation theorem

Write chi_j(p)=v_p(C_j) mod 2 in F2. Since C_1C_2C_3 is a square, chi_1+chi_2+chi_3=0. Combining (2) and (3) gives
\[
\boxed{
\chi_i=1_{\{e_i<0\}},\qquad
\chi_j+\chi_k=1_{\{e_i<0\}}.
}
\tag{4}
\]
Equivalently,
\[
\boxed{
1_{\{e_i<0\}}=
1_{\{t_j\equiv-1\pmod p\}}+
1_{\{t_k\equiv-1\pmod p\}}
\pmod2.
}
\tag{5}
\]

Each unit-triangle C_j has valuation either zero or positive odd. Therefore:
- If e_i<0, exactly one of the other two C-factors is divisible by p; C_i is also divisible by p. Exactly two of C_1,C_2,C_3 have odd p-valuation.
- If e_i>0, p does not divide C_i, and either neither of C_j,C_k is divisible by p or both are. The total number of C-factors with odd p-valuation is zero or two.

The allowed parity vectors (chi_1,chi_2,chi_3) are
\[
\begin{array}{c|c|c}
\text{selected index}&e_i>0&e_i<0\\ \hline
i=1&000\text{ or }011&101\text{ or }110\\
i=2&000\text{ or }101&011\text{ or }110\\
i=3&000\text{ or }110&011\text{ or }101
\end{array}
\tag{6}
\]
This is the cross-triangle compensation code: it records which other matching triangle carries the odd Euclid factor when the selected t_i has negative valuation.

## 5. Gaussian-channel consequence on q_A

For odd p|q_A in the all-odd rank-two T branch, M-25 selects i=1. M-42 gives
\[
e_1>0\iff \rho_1=+1\iff p\mid G_-,
\qquad
e_1<0\iff \rho_1=-1\iff p\mid G_+.
\]
Thus
\[
\boxed{
1_{\{p\mid G_+\}}=v_p(C_2C_3)\pmod2,\qquad p\mid q_A\cap N.
}
\tag{7}
\]
Equivalently:
- a q_A-prime in G+ divides C_1 and exactly one of C_2,C_3 to odd valuation;
- a q_A-prime in G- does not divide C_1, and C_2,C_3 have matching parity (both units or both divisible to odd valuation).

This connects the signed Gaussian gcd channel to Euclid factors of the other two matching triangles. It does not determine the torsion sign anew: M-42 already supplies that sign. The new content is the explicit global factor location forced by it.

For q_B and q_C, M-25 selects i=2 and i=3 respectively, so (4) gives the analogous Euclid-factor compensation law. M-53's conjugate/direct composition bit remains distinct: q_B selects Z_B, q_C selects Z_C, whereas (4) records which C_j factors carry p. No identification of these two bits is asserted.

## 6. Relation to the six-triangle Gaussian generator and remaining gap

The coupled Gaussian generator (G) records the six pi/bar-pi exponent choices, while the shared-side equations (S) retain coordinate-unit and cancellation data. The present theorem supplies one global parity condition on the three matching-triangle Euclid factors for every odd p|N. On q_A it is linked to Gaussian orientation through G+/G-; on q_B/q_C it sits alongside the known conjugate/direct composition choice.

The theorem does not constrain the six Gaussian orientation bits individually, and it does not determine the M-53 composition bit from the torsion sign. The leg-to-factor identification has now been completed in M-86: the weighted K4 star determines the p-divisible leg in each matching triangle, and the sign/residue of t_j determines whether p lands in m_j, n_j, m_j-n_j, or m_j+n_j. The remaining target is global simultaneous compatibility of these prime-by-prime choices with the six Gaussian coordinate gluing equations and the two E1 coprime-square conditions. See WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md.

## 7. Scope and non-results

- Applies to odd p|N in the all-odd rank-two Kummer-T branch, with the standard three matching-triangle Euclid parametrization and its unique even-numerator triangle.
- Does not cover rank three, other Kummer targets, or p=2.
- Does not prove that any parity vector in (6) is globally realizable by a perfect cuboid.
- It is a necessary compatibility law; no global obstruction or perfect-cuboid nonexistence result is claimed.
- The square identity (1) and exact-one allocation are prior repository results. The contribution here is their factor-by-factor synthesis with the sign of the selected t_i, and the q_A Gaussian-channel translation (7).

## 8. Crosslinks

- TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md — exact Euclid parametrization, complementary-factor identity, and atom-to-index map.
- TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md — K-02 exact-one prime allocation and denominator square identities.
- DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md — M-25 support-to-index theorem.
- GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md — M-42 q_A signed Gaussian channel.
- E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md — M-53 q_B/q_C composition bit.
- WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md — M-83 weighted matching-triangle leg support.
- COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md — six-triangle Gaussian exponent generator and nonlinear gluing equations.


## M-86 crosslink: completed weighted-star factor incidence

M-86 resolves the local factor choice left open by M-85: each p-divisible matching-triangle leg from M-83 is assigned to its exact Euclid factor using the selected t_i valuation sign or unit-coordinate residue sign. The full eight-case table is in WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md.


## M-87: q_A common twist

For q_A primes, the Gaussian orientation pair (epsilon_EB,epsilon_FC) and the two unit half-angle residues (t_2,t_3) have the same product rho_1. The unique common twist tau_p therefore lifts the product sign to both residues. This determines which Euclid factors in matching triangles 2 and 3 contain p, via M-86, but does not yet give a cross-prime law for tau_p. See QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md.


## M-107 scalar product-parity corollary

Summing the three positive weighted-star leg valuations gives an odd integer at every odd p|N: 3r for singleton support, or 3r-s when the leader valuation is r and the other endpoint valuation is s. Therefore the product of all six normalized matching-triangle legs has odd p-adic valuation at every p|N, and its gcd with N_odd is exactly N_odd. This is a scalar consequence of the weighted profile, not a stronger local classification. See ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md and odd_six_leg_product_parity_audit.py.
