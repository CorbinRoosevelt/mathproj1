# 28. Route map: what to stop repeating, what remains open

Status: first consolidated map, Dec 8, 2026. This is a navigation index, not a theorem that classifies all possible approaches. No broad mathematical subject is declared dead here. Even an exact negative result closes only the precise implication or construction proved false; the surrounding structure remains available for a different use. The detailed derivations remain in the linked documents. A route is classified by its **mechanism and exact scope**, not by broad subject labels such as “elliptic curves,” “Gaussian integers,” or “geometry.”

## How to use this map

Before investing in a proposed route, identify the mathematical mechanism it adds. Compare that mechanism—not merely its notation—with the entries below.

- **Exact claim refuted / identity collapses:** the particular asserted implication is false or the displayed expression is proved to be a tautology. This does not close neighboring constructions.
- **No independent information in this formulation:** the proposed extra equation is equivalent to the original space-diagonal condition. The variables and parametrization may still reveal a pattern when combined with other information.
- **Uniformity gap:** the method works for a fixed curve, twist, fiber, or parameter, but no bound uniform over all parameters is currently available. A new uniformity mechanism could revive it.
- **Bounded frontier:** a finite range has been treated; the unbounded tail remains. The finite-range work can still expose patterns in the tail.
- **Open / worth preserving:** a real structure or theorem has been obtained, but a further arithmetic step is missing.
- **Not assessed:** no conclusion should be inferred from absence in this document.

A route can move between categories when a new theorem changes its hypotheses. “Do not repeat” means do not repeat the same mechanism without new input; it does not mean the entire mathematical subject is forbidden.

## A. Specific claims refuted or exact identities with no extra information

| Mechanism / proposal | Verdict and exact reason | Where the audit lives |
|---|---|---|
| Field-uniform necessary conditions derived only from the cuboid equations, Galois invariance, or local behavior | **The universal version is refuted by the comparison examples.** Euler-brick/cuboid analogues over other number fields satisfy the same field-uniform conditions. A viable revision must identify a genuinely ℚ-specific arithmetic step, not just rationality as Galois invariance. | `docs/16` F1; `docs/13`; `docs/14` |
| Near-miss obstruction statistics intended to exclude the perfect case | **Not a dead end.** The specific statistics that become tautological at d=1 add no obstruction. Other invariants, especially ones whose behavior changes nontrivially at the perfect specialization, remain open. | `docs/16` F2; `docs/14`; `docs/15` |
| Re-encoding the same rational-point surface by Galois images, Kani gluing, Bianchi forms, (\mathrm{GSp}_4), or related moduli data | **No reduction has been obtained by re-encoding alone.** When its moduli space is (B) or a twist of (B), this is a change of language, not a new constraint. | `docs/16` F4; `docs/19` |
| Direct methods requiring (q>0), a nontrivial étale fundamental group, a dominant self-map, or an Albanese on (B) | **Closed for the stated direct-on-(B) mechanisms** by the established geometry (q=0), (\pi_1=1), and general type. Auxiliary curves over individual fibers are not covered by this exclusion. | `docs/16` F5; `docs/20` |
| Special-locus arguments based on isogeny, étale correspondence, or octahedral-graph structure | **Insufficient for the global problem as used.** They control closed/special loci, not the generic point of (B). They remain valid for the loci they actually classify. | `docs/16` F6; `docs/03`, `docs/04`, `docs/10`–`docs/12` |
| Counting estimates with a positive power of the height | **Cannot prove nonexistence.** A bound growing with height does not reach zero. | `docs/16` F7; `docs/18` |
| Size, radical, height, or abc inequalities that are satisfied by generic points and do not detect the rational Kummer condition | **Size-blind in the tested form.** Such inequalities do not distinguish the Galois/squareclass condition required here. | `docs/16` F8; `docs/18` |
| Deformation arguments that treat a closed special property as open | **Invalid unless openness is proved.** The orbifold/contact example in the earlier route failed because generic deformation destroys the special contact. | `docs/16` F9; `docs/19` |
| The proposed genus-five lift by (T_2) with an incorrect multiplier / the resulting earlier quotient decomposition | **Withdrawn.** The reciprocal lift was missed. Use the corrected (T_2)-lift and current (D_8\times C_2) / five-elliptic analysis instead; do not cite the withdrawn no-lift calculation. | `docs/26` §§2.11–2.14; correction propagated to `docs/20`, `docs/27` |
| The 12-factor (j=128) product as a parity obstruction | **Tautology in this aggregate identity.** The incidence matrix has rank five over \(\mathbb F_2\), with seven dependencies; the total product cancels. | `docs/21`; `docs/22` |
| Gaussian cyclic product of the three shared-edge factors | **Tautology.** Their product is (g^6) by cancellation; no new independent square condition remains. | `docs/21`; `docs/25` |
| The six Pythagorean-scale divisibility conditions as a route to a finite prime-support bound | **Insufficient as derived so far.** They locate possible prime support and constrain hypotenuse primes, but provide no upper bound on the number or size of support primes. | `docs/23`; `docs/24` |
| Pairwise cross-products, Jacobi-symbol comparisons, and the tested edge/face cubic-root reflection | **No new support obstruction in the derived forms.** The identities reduce to existing equations, elementary residue conditions, or unit resultants. A different invariant would be needed. | `docs/22`; `docs/23`; `docs/24` |
| The proposed extra simultaneous-Pythagorean system from the E1 normalization | **Equivalent to the original cuboid system in the displayed normalization.** The gcd-normalized variables reconstruct the original edges and space diagonal exactly. Keep the normalization as a coordinate tool, not as an independent obstruction. | `docs/26` §2.34 |
| The tested local (p)-adic boundary-cancellation strategy | **Exhausted in tested form.** Cancellation can occur at the boundary, and for (p\equiv1\pmod8) the relevant local lifts persist to arbitrary order. A new local invariant would be required. | `docs/22`; `docs/23` |

## B. Methods that are real but blocked by uniformity

These are not disproved. The failure is that the available theorem or computation is attached to data that a hypothetical cuboid may vary without bound.

| Method | What it genuinely gives | Missing global input |
|---|---|---|
| Faltings, Chabauty, Brauer–Manin, Subspace-theorem, or unit-equation arguments on a fixed twist/fiber/(S) | Per-instance finiteness or effective control under the relevant hypotheses | A uniform bound over all twist classes, supports, fibers, or groups generated by a hypothetical solution. This is the F3 obstruction. |
| Stoll–Testa covering collection and elliptic Chabauty on a fixed diagonal genus-five curve | A finite covering set and rank-(<4) tests on genus-one curves over quartic étale algebras | Uniform control of the specialized Selmer sets, all surviving covering classes, and the relevant ranks as the parameter varies. The generic function-field rank calculation does not supply this. |
| Peschmann's genus-five auxiliary curve and ordinary Chabauty | A valid genus-five curve, its symmetry/quotient structure, and an exact generic arithmetic function-field rank-zero result for the Jacobian | A uniform bound on specialized Jacobian ranks or another uniform rational-point argument. Specialization can add sections. |
| Dem'yanenko–Manin using the large endomorphism algebra of the specialized genus-five Jacobian | A per-fiber threshold (\operatorname{rk}J(\mathbb Q(i))<9), conditional on the curve/fiber | Uniform specialized rank and height control. Moreover, a cuboid point may force rank contributions on all five factors; the torsion-projection exceptions still need exact analysis. |
| Fixed-parameter elliptic fibrations, 2-descent, and Mordell–Weil calculations | Exact results on selected curves/fibers; useful diagnostics and sometimes complete fiber exclusions | A theorem controlling every admissible parameter or reducing all parameters to finitely many cases. |
| Congruent-number curves and their 2-descent | A useful encoding of cuboid data and local information | The tested valuation patterns match 2-torsion patterns and do not bound the global twist support. |
| Generic function-field Mordell–Weil rank calculations | Exact ranks over (\mathbb Q(r)) or (\mathbb Q(i)(r)), including rank zero for the current genus-five Jacobian family | No automatic upper bound on ranks at rational specializations (r=r_0); specialization may jump. |

Primary details: `docs/18`, `docs/20`, `docs/26` §§2.11–2.37, and `scripts/legendre_v4_twist_checks.py`, `scripts/case1_twist_rank_checks.py`.

## C. Bounded frontiers: do not confuse a large finite range with a global result

- Peschmann's master-tuple coverage theorem is a genuine structural theorem: every primitive Euler brick is represented. His 1,072-fiber result is unconditional on the specified fibers, not on all master tuples. The companion paper's Remark 2.3 contains a scope statement inconsistent with the coverage theorem; see `docs/26` §2.33.
- Cipollini's arXiv:2609.14526v1 claims to eliminate the remaining 968 fibers in Peschmann's (m\le100) range. Even if every fiber argument checks out, the combined result remains bounded by that parameter range; (m\ge101) is not thereby excluded. The p-adic tail estimate is now independently supported on (71,64): the local coefficient proof in Bianchi–Padurariu Prop. 3.12 extends to the two degree-eight maps because their ramification indices are only 1 or 2, and the external audit records the required ordinary/non-anomalous and height-coefficient hypotheses. This does not certify the other p-adic fibers or the full 968-fiber computation. The public companion package also has reported missing closure files for (87,40) and (99,28); see `docs/26` §2.39.
- Finite searches for integer, Gaussian-integer, or rational parameters are diagnostic only when the expected number of solutions under the relevant model is much less than one. A null search then has little evidential value.

Sources and scope checks:
- Peschmann: https://arxiv.org/abs/2604.28072
- Cipollini: https://arxiv.org/abs/2609.14526
- Gaussian search and expected-hit calculation: `docs/16` addendum; `scripts/experiments/gaussian_cuboid.c`

## D. Preserve these structures; do not tape off the whole subject

7. **Quarter triangles and Kummer conditions.** The single-triangle quarter condition has explicit Pythagorean parametrization and nontrivial examples; the shared-cuboid system remains open. See `docs/29_quarter_triangle_external_audit.md`.
8. **Correlated p-adic height/Kummer sieves.** Do not discard this method because one all-order bound or one fibre is hard to audit. The local-analytic coefficient lemma is uniform across the genus-five master fibres; under good ordinary reduction and (v_p(\alpha_{UV}),v_p(\alpha_A)\ge-4), it implies the paper's tail bound. For (71,64), an external audit also reconstructs the same-point height/Kummer join. The other fibres still need their own rank, height-valuation, local-image, and chart hypotheses checked. See `docs/26` §§2.39–2.41.

1. **Master-Hit parametrization and gcd identities.** Coverage is proved; E1 itself is equivalent to the space-diagonal condition, but a new theorem about the normalized variables could still help. `docs/26` §§2.33–2.34; `docs/24`.
2. **Gaussian-integer arithmetic.** Several proposed products and valuation arguments collapse, but Gaussian factorization remains central to the twist dictionary. A new argument must produce information not already encoded by the norm and the original squareclasses. `docs/21`, `docs/25`.
3. **Auxiliary curves and genus-five geometry.** The direct-on-(B) F5 obstruction does not apply to auxiliary curves. The current symmetry and five-elliptic decomposition are valid; the unresolved issue is arithmetic uniformity, not the existence of the decomposition. `docs/26` §§2.11–2.37.
4. **Stoll's method.** The covering-collection framework is established mathematics and structurally applies per fiber. The rank and Selmer conditions must be checked on the whole Weil restriction/étale algebra, not one factor. `docs/26` §§2.28–2.32.
5. **The conditional Lang / Q7.5 route.** This is a real conditional finiteness route and a finite side problem, but it does not decide existence and depends on unproved hypotheses. `docs/20`; `docs/03`.
6. **Prime-support (SC) target.** It remains the main unconditional obstruction identified by the current survey, but SC is a reformulation of finiteness, not a proved necessary condition for every conceivable future method. `docs/18`; `docs/20`.
7. **Quarter-triangle / Kummer compatibility branch.** The quarter-triangle condition has a genuine infinite parametrization. Its coupling to the rank-one Kummer relations yields explicit cross-triangle squareclasses, edge-reconstruction conditions, and an exact 2-adic filter; the remaining intersection with the space-diagonal equation is open. Do not classify this branch as exhausted. `docs/29`; `docs/17` R21.

## E. The short preflight

Before doing substantial work, ask:

1. **What new mathematical input is being proposed?** Name the lemma, invariant, map, or theorem—not just the subject area.
2. **Is it independent?** Does it add information beyond the cuboid equations, a norm identity, or a reparameterization?
3. **Does it reach the generic point and all parameters?** If not, what is the uniformity mechanism?
4. **Does it use a genuinely new arithmetic feature of (ℚ)?** Rationality/Galois invariance alone is not enough.
5. **What exact test could falsify it cheaply?** Include exceptional primes, boundary cases, singular fibers, nonprimitive inputs, and possible rank jumps.
6. **What result would reopen a closed route?** State the changed hypothesis or genuinely new mechanism.

Do not require every exploratory idea to pass all six questions before a small test. This preflight is for choosing expensive work, not suppressing exploration.

## Current navigation verdict

The map records several repeated mechanisms that have not yet produced the needed conclusion; only exact false claims and tautological identities are genuinely closed. It does not rule out the surrounding mathematical subjects or hidden combinations of these structures. The global problem is still open. The strongest current bottleneck identified by the methods surveyed remains the lack of a uniform arithmetic restriction on rational points / twist-prime support; the auxiliary genus-five route has substantial valid generic structure but no uniform specialization theorem. The most useful next work is to look for new combinations and invariants that the current route map does not anticipate, while using the map only to avoid repeating exact calculations without new input.

9. **Elliptic quotient rank facts.** Preserve the explicit non-torsion section on E_A and the universal C2 x C4 torsion calculation on E_UV. Any nondegenerate point on the master curve forces E_UV to have positive rank. These are useful uniform inputs, not a global rank bound. See docs/26 §2.42.

10. **The E_UV rank-jump surface.** The plus-plus quotient E_UV is generically rank zero over Q(t), by a twist-character calculation from Naskrecki's geometric Mordell–Weil generators; any nondegenerate master-curve point forces a specialization of rank at least one. This is a live specialization problem, not a dead end: generic rank zero gives no uniform upper bound on rational fibers. See docs/26 §§2.42–2.43.
