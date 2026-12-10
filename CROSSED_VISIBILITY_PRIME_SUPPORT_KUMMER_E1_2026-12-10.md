# Crossed visibility of prime support: physical atoms, genus-five Kummer edges, and E1 layers

**Date:** 2026-12-10  
**Status:** exact cross-coordinate synthesis of M-22, M-25, M-28–M-32, M-34, M-41–M-49, and M-50. The table is restricted to odd primes \(p\mid N=\operatorname{sf}(ABCD/2)\) in a hypothetical primitive perfect cuboid and, wherever torsion/Kummer data appear, the all-three-odd rank-two Kummer-\(T\) branch. It is a synthesis of proved component results, not a new global obstruction or an absolute novelty claim.

## 1. The new organizational pattern

The repository now has three prime-local observation systems that are complementary rather than redundant:

1. **Physical atom decoder (M-22/M-77):** six observations reconstruct the six parity coordinates of the six pairwise-coprime physical gcd atoms
   \[
   (u,v,e,q_A,q_B,q_C).
   \]
2. **Genus-five sparse Kummer decoder (M-28–M-31/M-46/M-78):** four elliptic quotient halves recover the six sum-edge parity bits on the second \(K_4\), because the arithmetic image has Hamming weight at most one even though the unrestricted Kummer matrix has rank five and a common-twist kernel.
3. **E1/Gaussian support decomposition (M-41–M-49/M-79):** prime support separates into an exclusive signed channel, a common-content layer, and a layer invisible to the particular Brahmagupta factorization \(f_1=RL\).

The useful new crosslink is the **crossed visibility table**: a physical stratum may be visible to the genus-five Kummer map but invisible to \(R,L\), or visible to E1 while producing zero Kummer parity. Neither matrix is a substitute for the physical support decoder.

## 2. Complete prime-stratum dictionary

Write
\[
r_X=v_p(X),\qquad
R=(am+bn)^2+(an+bm)^2,\qquad
L=(am-bn)^2+(an-bm)^2,
\]
\[
H=q_Bq_C=\gcd(R,L),\quad R_0=R/H,\quad L_0=L/H,
\]
and let the six second-\(K_4\) sum edges be ordered
\[
(BE,BG,BD,EG,ED,GD).
\]
The table below combines M-25/M-28/M-32/M-34 with M-49 and M-48. “Potential edge” means its parity bit may be zero or one; the support label alone does not force it to be one.

| Prime stratum | Master location | Unique nonunit | Exact \(|v_p(t_i)|\) | Potential odd sum edge | E1 location |
|---|---|---|---:|---|---|
| \(u_{\rm in}\subset u\) | inside \(g\) | \(t_1\) | \(r_A-r_C\) | none; zero vector | exclusive \(G_+\) or \(G_-\); \(\rho_1\) selects |
| \(u_{\rm out}\subset u\) | outside \(g\) | \(t_3\) | \(r_C-r_A\) | none; zero vector | absent from \(R,L\) |
| \(v_{\rm in}\subset v\) | inside \(g\) | \(t_1\) | \(r_A-r_B\) | \(BE\) | exclusive \(G_+\) or \(G_-\); \(\rho_1\) selects |
| \(v_{\rm out}\subset v\) | outside \(g\) | \(t_2\) | \(r_B-r_A\) | \(BE\) | absent from \(R,L\) |
| \(e=(B,C)\) | outside \(g\) | \(t_2\) if \(r_B>r_C\), else \(t_3\) | \(|r_B-r_C|\) | \(BG\) | absent from \(R,L\) |
| \(q_A=(A,D)\) | inside \(g\) | \(t_1\) | \(r_A+r_D\) | \(GD\) | exclusive \(G_+\) or \(G_-\); \(\rho_1\) selects |
| \(q_B=(B,D)\) | outside \(g\) | \(t_2\) | \(r_B+r_D\) | \(BD\) | common content \(H\); residual exponents even |
| \(q_C=(C,D)\) | outside \(g\) | \(t_3\) | \(r_C+r_D\) | \(ED\) | common content \(H\); residual exponents even |
| only \(A\) | inside \(g\) | \(t_1\) | \(r_A\) | none; zero vector | exclusive \(G_+\) or \(G_-\); \(\rho_1\) selects |
| only \(B\) | outside \(g\) | \(t_2\) | \(r_B\) | \(EG\) (exceptional bit) | absent from \(R,L\) |
| only \(C\) | outside \(g\) | \(t_3\) | \(r_C\) | none; zero vector | absent from \(R,L\) |
| only \(D\) | — | impossible in this branch | — | — | — |

For the ordinary-edge rows the endpoint differences are positive in the indicated orientation by definition of the selected index. Their oddness follows from \(p\mid N\) and the exact-one T-branch valuation condition. For diagonal atoms the sum \(r_A+r_D\), \(r_B+r_D\), or \(r_C+r_D\) is odd. The table does not assign a sign to \(v_p(t_i)\) except where the E1/Gaussian results provide one.

The genus-five edge bits, in the stated order, are:
- \(v\): \((\epsilon_v,0,0,0,0,0)\), with \(\epsilon_v=\min(r_A,r_B)\bmod2\);
- \(e\): \((0,\epsilon_e,0,0,0,0)\), with \(\epsilon_e=\min(r_B,r_C)\bmod2\);
- \(q_A\): \((0,0,0,0,0,\epsilon_{q_A})\), with \(\epsilon_{q_A}=\min(r_A,r_D)\bmod2\);
- \(q_B\): \((0,0,\epsilon_{q_B},0,0,0)\), with \(\epsilon_{q_B}=\min(r_B,r_D)\bmod2\);
- \(q_C\): \((0,0,0,0,\epsilon_{q_C},0)\), with \(\epsilon_{q_C}=\min(r_C,r_D)\bmod2\);
- only \(B\): \((0,0,0,\eta_B,0,0)\), where \(\eta_B=v_p(E+G)\bmod2\) is not determined by the support label;
- \(u\), only \(A\), and only \(C\): zero vector.

Each nonzero edge is seen on exactly the two incident quotient faces, equivalently one edge of the dual quotient \(K_4\) (M-30/M-31). The four-quotient Kummer map recovers the admissible sparse state uniquely (M-46), but cannot recover a torsion sign.

## 3. The crossed-visibility matrix

This is the compact classification after splitting \(u,v\) into their master-internal and master-external prime parts:

| Strata | Physical decoder | Genus-five Kummer parity | E1 factorization \(R,L\) |
|---|---|---|---|
| \(u_{\rm in}\) | atom \(u\), plus \(g\)-membership | invisible (zero) | exclusive, signed |
| \(u_{\rm out}\) | atom \(u\), plus \(g\)-nonmembership | invisible (zero) | invisible |
| \(v_{\rm in}\) | atom \(v\), plus \(g\)-membership | potentially \(BE\) | exclusive, signed |
| \(v_{\rm out}\) | atom \(v\), plus \(g\)-nonmembership | potentially \(BE\) | invisible |
| \(e\) | atom \(e\) | potentially \(BG\) | invisible |
| \(q_A\) | atom \(q_A\) | potentially \(GD\) | exclusive, signed |
| \(q_B\) | atom \(q_B\) | potentially \(BD\) | common content |
| \(q_C\) | atom \(q_C\) | potentially \(ED\) | common content |
| only \(A\) | vertex support, not an atom | invisible (zero) | exclusive, signed |
| only \(B\) | vertex support, not an atom | potentially \(EG\) | invisible |
| only \(C\) | vertex support, not an atom | invisible (zero) | invisible |

Three consequences follow directly.

**(i) Kummer visibility is not E1 visibility.** The singleton-\(B\) state can produce the \(EG\) Kummer edge while being absent from both \(R,L\). Conversely, singleton \(A\) and \(u_{\rm in}\) are E1-exclusive \(t_1\)-states with zero genus-five sum parity.

**(ii) The atom \(v\) is split across two arithmetic layers.** Its \(g\)-internal primes are \(t_1\)-primes and enter one signed E1 side; its \(g\)-external primes are \(t_2\)-primes and are invisible to \(R,L\). The genus-five parity map sees the same potential edge \(BE\) for both. Thus Kummer edge data alone cannot distinguish the E1 role of a \(v\)-prime; the master \(g\)-membership bit is essential.

**(iii) The two six-dimensional decoders solve different problems.** M-22 reconstructs physical atom parities from physical/product-only/opposite-pair observations. M-46 reconstructs the second-\(K_4\) sum parity from four elliptic quotient observations, using sparsity to remove its common-twist ambiguity. Their six coordinates are not canonically identified, and composing them requires the arithmetic support dictionary above.

## 4. The E1 layer in exact local form

The E1 requirements differ in the three layers:

- **Exclusive layer:** for \(p\mid g\), the prime lies in exactly one of \(G_+,G_-\). On the all-odd T branch its torsion index is \(t_1\), and the normalized orientation character \(\rho_1\) selects the side:
  \[
  \rho_1=-1\Rightarrow p\mid G_+,\ p\mid R_0,\ p\nmid L_0;
  \qquad
  \rho_1=+1\Rightarrow p\mid G_-,\ p\mid L_0,\ p\nmid R_0.
  \]
  E1 requires the residual exponent after removing \(2v_p(G_+)\) or \(2v_p(G_-)\) to be even. This is M-47/M-49.
- **Common layer:** for \(p\mid q_Bq_C=H\), neither \(G_+\) nor \(G_-\) contains \(p\). E1 requires
  \[
  v_p(R)-v_p(H)\equiv v_p(L)-v_p(H)\equiv0\pmod2.
  \]
  The prime-power Gaussian composition lemma puts \(q_B\) and \(q_C\) into opposite conjugate/direct products, respectively (M-53), but this does not choose the residual \(R\)-versus-\(L\) side. On equal-valuation strata, both M-51 formulas reduce to the same normalized physical ratio \(EF/BC\) (M-54); its Pythagorean identity gives a quadratic-residue constraint but no fixed sign.
- **Invisible layer:** \(e\), \(u_{\rm out}\), \(v_{\rm out}\), singleton \(B\), and singleton \(C\) divide neither \(R\) nor \(L\). This is a limitation of this particular E1 factorization, not evidence that they are unconstrained by the master square, the other two Gaussian representations, or the congruent-curve/Kummer conditions.

The three roles are not symmetric. \(q_A\) is the exclusive signed channel; \(q_B,q_C\) form the common content; the ordinary atoms and singleton supports split between the exclusive and invisible layers.

## 5. The six-triangle Gaussian network explains the asymmetry

M-50 identifies each physical atom as the exact normalizer of one of the six primitive Pythagorean triangles:
\[
(A,B,E),\ (A,C,F),\ (B,C,G),\ (G,A,D),\ (F,B,D),\ (E,C,D).
\]
The three body-diagonal Gaussian integers have the same norm \(g^2D^2=f_1=RL\), but their coordinate gcds are respectively \(gq_A,gq_B,gq_C\). Therefore the \(q_A,q_B,q_C\) asymmetry in \(R,L\) is not a claim that the three body triangles have different norms. It records how the same norm is represented with three different physical coordinate normalizers. The E1 Brahmagupta split is one chosen orientation of this shared norm; \(q_B,q_C\) appear as its common content, while \(q_A\) appears in its exclusive Gaussian gcd channels.

This suggests the next genuine arithmetic question: can simultaneous factorization of the same norm in all three primitive Gaussian representations force a compatibility relation between (a) the \(G_+/G_-\) choice for \(g\)-primes, (b) the conjugate/direct composition choice for \(q_B/q_C\), and (c) the residual \(R/L\) cancellation ratio \(EF/BC\)? M-52 shows that the residual ratio is not forced to be \(\pm1\) locally, so any successful argument must use the simultaneous three-representation structure, not a single local orientation identity.

## 6. Research questions generated by the crosswalk

1. **Prime-by-prime simultaneous Gaussian gluing.** For each odd \(p\mid N\), compare its valuations in all three coordinate pairs
   \[
   (W_1U_2,U_1V_2),\quad(W_2U_1,U_2V_1),\quad(T,U_1U_2)
   \]
   after removing \(gq_C,gq_B,gq_A\), respectively. Are the three normalized valuation vectors related by the same \(\rho_i\) that controls the torsion signs?
2. **Recovering the master-internal bit.** Can the genus-five sparse Kummer edge, combined with one face-triangle Gaussian character, distinguish \(v_{\rm in}\) from \(v_{\rm out}\) without directly testing \(p\mid g\)?
3. **The zero-Kummer sector.** The states \(u_{\rm in},u_{\rm out},A,C\) all map to zero in the sum-Kummer parity layer. Do the three other half-angle signs or the opposite-edge quotient resolve these collisions?
4. **The \(q_B/q_C\) residual selector.** M-53 fixes conjugate/direct composition, while M-54 reduces both residual formulas to \(EF/BC\). Does the all-three-body-triangle gluing force a relation between this residue and \(\rho_2,\rho_3\)?
5. **Exceptional primes.** For \(p=5\), the unique-atom theorem selects one physical atom, so this table gives a unique combined Kummer/E1/torsion signature. Determine whether the 5-adic Plick alternative and the six Gaussian-square representations force a forbidden configuration. For \(p=3\), diagonal atoms are excluded in the T branch; compare the remaining \(u,v,e\) strata with the unequal defect orders of the two unit torsion coordinates.
6. **Beyond rank two.** The support/E1 layer has broader primitive Euler-brick scope, but the torsion/Kummer rows do not. Find a replacement local image theorem for rank-three and O-target branches before extending this table.

## 7. Proof boundary and prior-art discipline

- The physical atom support, master \(g\)-split, torsion index/magnitude, genus-five sparse Kummer image, Gaussian channel identities, E1 common-content theorem, and six-triangle network are imported from the cited in-repository proofs M-22–M-54 and M-75–M-79.
- The table is a finite case-by-case composition of those results. Its correctness depends on retaining every hypothesis in the first paragraph; in particular, it is not a theorem for arbitrary Euler bricks without a hypothetical integral body diagonal, nor for rank-three Kummer configurations.
- The genus-five curve and four elliptic quotients are Cipollini's prior art; the master tuple and E1 factorization/Gaussian gcds are Peschmann's prior art; Gaussian composition is Wongpradit–Sangwisut's prior art. The repository contribution claimed here is only the explicit crossed-visibility organization and the derived follow-up questions.
- No local state is asserted to be globally realized by a perfect cuboid. No E1 contradiction, height bound, or perfect-cuboid nonexistence result follows.

## 8. Crosslinks

- M_THEOREM_CONSOLIDATION_2026-12-10.md — active families M-75–M-81 and legacy component map.
- MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md — M-22/M-77 physical atom decoder.
- DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md and EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md — M-25/M-32.
- GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md, PHYSICAL_SUPPORT_TO_DUAL_GENUS_FIVE_K4_2026-12-10.md, and LOCAL_KUMMER_SPARSE_IMAGE_COMMON_TWIST_RECOVERY_2026-12-10.md — M-28–M-31/M-46.
- FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md, SIGNED_LOCAL_TO_GLOBAL_FINGERPRINT_KUMMER_GAUSSIAN_E1_2026-12-10.md, and SUPPORT_STRATIFIED_E1_COMMON_CONTENT_AND_SIGNED_CHANNELS_2026-12-10.md — M-47–M-49.
- SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md and E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md — M-50/M-53.
- E1_RESIDUAL_SELECTOR_PRODUCT_DIAGONAL_IDENTITY_2026-12-10.md — M-54.


## 5. q_B/q_C parity synchronization across all three coordinate systems

The q_B and q_C rows admit a sharper statement than the support labels alone. For p|q_B, M-28's BD sum-edge bit is
[
s_{BD}(p)=v_p(q_B)pmod2=v_p(H)pmod2,
]
and for p|q_C, M-28's ED bit is
[
s_{ED}(p)=v_p(q_C)pmod2=v_p(H)pmod2.
]
Here H=q_Bq_C and the physical atoms q_B,q_C are coprime. The M-48 E1 square condition says v_p(R/H) and v_p(L/H) are both even. Hence, conditional on that square condition,
[
s_{BD}(p)equiv v_p(R)equiv v_p(L)pmod2quad(p|q_B),
]
[
s_{ED}(p)equiv v_p(R)equiv v_p(L)pmod2quad(p|q_C).
]
Without the square condition, the two residual parities v_p(R/H),v_p(L/H) are exactly the defects from this synchronized baseline. M-53 adds the third label: q_B selects the conjugate product Z_B, q_C the direct product Z_C. Thus q_B/q_C are simultaneously a Gaussian-composition selector, a single-edge Kummer support label, and the parity of the common E1 content. This is a cross-family corollary, not an obstruction; full proof and hypotheses are in `KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md`.

### Diagonal-atom asymmetry: q_A versus q_B/q_C

The three diagonal atoms all occupy one possible sum-(K_4) edge, but their E1 roles are not symmetric. q_A maps to GD and lies in the exclusive master-g layer; its torsion sign selects one signed Gaussian channel (G_+) or (G_-) and hence one E1 side. q_B maps to BD and q_C to ED; both lie in the common content H, and their Gaussian composition labels are respectively conjugate (Z_B) and direct (Z_C). Only q_B/q_C have the common-content parity synchronization above. For q_A, the independent Kummer edge bit is (v_p(q_A)mod2), while the independent sign (ho_1) selects the exclusive side; the Kummer bit does not determine the sign. See Section 6 of `KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md`.


## Product-diagonal normalization crosslink

The E1 common-content layer H=q_Bq_C is the diagonal part of the exact product-diagonal triangle normalizer: gcd(BC,AD,EF)=uvH. Thus u_in/u_out and v_in/v_out are invisible to R,L but still contribute to the primitive normalization of (BC,AD,EF); q_B/q_C contribute to both. This gives a further bridge between the crossed visibility table and M-54's residual selector. See PRODUCT_DIAGONAL_PRIMITIVE_TRIANGLE_GCD_2026-12-10.md.


## Three-matching normalizer crosslink

The Kummer/E1 support table can be read against the three physical perfect matchings \((e,q_A)\), \((u,q_B)\), \((v,q_C)\). The complementary triangle normalizers are \(K_A=uvq_Bq_C\), \(K_B=veq_Aq_C\), \(K_C=ueq_Aq_B\); their parity rows are redundant combinations of physical A/B/C incidence. Under the dual Kummer K4, the three matching pairs map to \(\{BG,GD\}\), \(\{0,BD\}\), \(\{BE,ED\}\). See THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md.

## Three-triangle torsion star-code crosslink

The prime-stratum table in this note can now be read geometrically across all three matching triangles. `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md` proves that each odd p|N in the all-odd rank-two T branch occupies exactly one normalized leg in each primitive triangle, and those three legs form the star centered at B for t2, at C for t3, or at A/D for t1. This adds a second/third-triangle discriminator to the M-82 first-triangle map; it does not determine torsion sign or E1 residual orientation.


## Geometric star-code crosslink

The physical support/valuation data in this table also determine a branch-independent six-bit code across the three matching derived triangles: the p-divisible normalized legs are the three edges incident to the unique largest-valuation vertex of the physical K4. In the all-odd rank-two T branch, this center maps to the unique nonunit torsion index. This is a different six-bit space from the sum-K4 Kummer parity vector and should be kept as a separate coordinate layer. See `VALUATION_LEADER_STAR_THEOREM_2026-12-10.md`.

## Weighted-star augmentation (M-83)

The crossed atom/Kummer/E1 table can now be augmented by a valuation-level physical support decoder: the three normalized legs incident to the valuation leader have one sum-weight on the supporting atom and two equal gap-weights. This recovers the physical atom and endpoint valuations, but does not by itself recover the E1 side or Gaussian torsion sign. See WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md.
