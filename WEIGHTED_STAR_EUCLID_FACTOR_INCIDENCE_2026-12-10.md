# Weighted K4 star to matching-triangle Euclid-factor incidence

**Date:** 2026-12-10  
**Claim:** M-86  
**Status:** exact local incidence theorem for odd p|N in the all-odd rank-two Kummer-T branch. It completes the leg-level step left open by M-85: the weighted K4 star identifies the p-divisible leg in each matching triangle, and the torsion sign or unit residue identifies which of its two coprime Euclid factors contains p. This is a local compatibility dictionary, not a global obstruction.

## 1. Three matching triangles

Use the primitive matching-derived triangles
\[
T_1=(AD/K_A,\ BC/K_A,\ EF/K_A),\quad
T_2=(BD/K_B,\ AC/K_B,\ EG/K_B),\quad
T_3=(CD/K_C,\ AB/K_C,\ FG/K_C).
\]
Choose Euclid parameters (m_i,n_i) with m_i>n_i>0, gcd(m_i,n_i)=1, m_i+n_i odd. Relabel so the numerator leg of T_3 is even. Then
\[
t_1=(m_1-n_1)/(m_1+n_1),\quad
t_2=(m_2-n_2)/(m_2+n_2),\quad
t_3=n_3/m_3.
\]
In each triangle the odd leg is m_i²-n_i²=(m_i-n_i)(m_i+n_i), the even leg is 2m_in_i, and the hypotenuse is m_i²+n_i².

For odd p|N, M-83 says the three matching triangles each have exactly one p-divisible leg and p-unit hypotenuse: the unique valuation-leading K4 vertex contributes exactly one incident edge to each perfect matching. M-25 identifies a unique index i for which t_i is nonunit. In T_i, the p-divisible leg is the numerator leg defining t_i; in each of the other two triangles, the p-divisible leg is the other leg.

## 2. Exact Euclid-factor table

The two legs factor into the four pairwise-coprime pieces
\[
2m_in_i,\qquad (m_i-n_i)(m_i+n_i).
\]
The distinguished factor
\[
C_i=m_i(m_i+n_i)
\]
takes one factor from each leg: m_i from the even leg and m_i+n_i from the odd leg. The complementary factors are n_i and m_i-n_i.

The exact local incidence table is:

| Triangle state | p-divisible leg | Exact p-factor | C_i contains p? |
|---|---|---|---|
| i=1,2 selected, v_p(t_i)>0 | odd numerator leg | m_i-n_i | no |
| i=1,2 selected, v_p(t_i)<0 | odd numerator leg | m_i+n_i | yes |
| i=1,2 unit, t_i=+1 mod p | even other leg | n_i | no |
| i=1,2 unit, t_i=-1 mod p | even other leg | m_i | yes |
| i=3 selected, v_p(t_3)>0 | even numerator leg | n_3 | no |
| i=3 selected, v_p(t_3)<0 | even numerator leg | m_3 | yes |
| i=3 unit, t_3=+1 mod p | odd other leg | m_3-n_3 | no |
| i=3 unit, t_3=-1 mod p | odd other leg | m_3+n_3 | yes |

**Proof.** For selected i=1,2, the sign of v_p((m_i-n_i)/(m_i+n_i)) says whether p divides m_i-n_i or m_i+n_i. For selected i=3, the sign of v_p(n_3/m_3) says whether p divides n_3 or m_3. For a unit triangle j=1,2, the curve equation gives t_j=±1 mod p. The identities
\[
1+t_j=2m_j/(m_j+n_j),\qquad
1-t_j=2n_j/(m_j+n_j)
\]
show that t_j=-1 selects m_j and t_j=+1 selects n_j. For j=3,
\[
1+t_3=(m_3+n_3)/m_3,\qquad
1-t_3=(m_3-n_3)/m_3,
\]
so the signs select m_3+n_3 or m_3-n_3 respectively. Since p is odd and gcd(m_i,n_i)=1, the listed factor is unique in each case. This proves the table.

The table also proves the M-85 factor identity directly:
\[
v_p(C_i)=\max(0,-v_p(t_i))
\]
on the selected triangle, while on each unit triangle C_j contains p to positive odd valuation exactly when t_j=-1 mod p.

## 3. How the table composes with the weighted K4 star

M-83 identifies which physical edge in each matching is p-divisible and gives its exact valuation. M-25 identifies which matching triangle is selected by the unique nonunit t_i. M-86 now resolves the remaining factor choice on every p-divisible leg:

- the weighted star gives the *leg*;
- the sign of the selected t_i, or the residue sign of a unit t_j, gives the *half-leg factor*;
- C_j=m_j(m_j+n_j) records whether the prime lands in the distinguished half-leg factor.

Thus the prime-local data now form a complete two-stage incidence map
\[
\text{physical K4 support and weights}
\longrightarrow
\text{one p-divisible leg in each matching}
\longrightarrow
\text{one of }m_i,n_i,m_i-n_i,m_i+n_i.
\]
The map is complete for odd p|N in the all-odd rank-two T branch. It is not a statement that these local choices can be realized simultaneously by a global integer cuboid.

## 4. Gaussian and E1 crosslinks

- On q_A, M-42 says p|G_+ exactly when t_1 has negative valuation. M-86 therefore says that this Gaussian channel occurs exactly when p lands in m_1+n_1 on the selected T_1 leg and in the distinguished factor C_j of exactly one of T_2,T_3. Equivalently, 1_{p|G_+}=v_p(C_2C_3) mod 2, as in M-85.
- On q_B and q_C, M-53 selects the conjugate and direct Gaussian compositions Z_B and Z_C respectively. M-86 gives the accompanying leg-factor placement for the unique indices t_2 and t_3, but does not identify the composition bit with the sign of t_i.
- The q_B/q_C E1 common-content residual parity is automatic by M-82. M-86 locates the physical p-divisible legs, but does not determine the residual leading-unit selector lambda_p.

## 5. Scope and open global problem

This completes the local leg-to-factor incidence target posed in M-85. The remaining global task is no longer to identify which Euclid factor a prime occupies in each matching triangle. It is to impose compatibility of these prime-by-prime factor choices across all primes simultaneously, with:
1. the six Gaussian exponent generator and shared-side coordinate equations;
2. the two coprime E1 square conditions R/(q_Bq_C) and L/(q_Bq_C);
3. the master Gaussian-square condition;
4. the global positivity and coprimality of the three Euclid pairs.

No contradiction is claimed. The local table is necessary, and the global simultaneous realization problem remains open.

## 6. Crosslinks

- WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md — M-83 physical star and exact valuations.
- DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md — M-25 selected matching-triangle index.
- CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md — M-85 global parity code.
- GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md — M-42 q_A signed channel.
- E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md — M-53 q_B/q_C composition.
- QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md — M-82 common-content residual parity.


## M-87 q_A common-twist crosslink

On q_A primes, M-87 shows that the two body Gaussian orientation signs determine the two unit half-angle residues up to a common local twist tau_p. M-86 then converts those residues to the exact factors m_2 or n_2 and m_3+n_3 or m_3-n_3. The common twist is the remaining local degree of freedom. See QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md.
