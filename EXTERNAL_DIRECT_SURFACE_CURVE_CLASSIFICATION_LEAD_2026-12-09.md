# External direct-surface curve-classification lead: critical status note

Date checked: 2026-12-09  
Working branch: `research/internet-update-2026-12-09`

## Why this matters

A web search surfaced Shuma Sato, *Curves of Genus at Most One on the Perfect Cuboid Surface*, PDF filename `2612.00964v1` (not an arXiv identifier):

- PDF: https://hexagonmath.org/pdf/2612.00964v1
- Source repository named by the manuscript: https://github.com/aomussi/perfect-cuboid-curves/tree/v1.0.0
- Repository tag commit: `7270ef1` (tag object resolves to commit metadata; see repository tag).

**Date warning:** the manuscript itself is dated **December 10, 2026**, one day after the current project date (December 9, 2026). It is therefore recorded here as a newly surfaced, future-dated external lead, not as an established result available as of the project date. The main theorem has not been independently verified in this project.

## Claimed theorem

The manuscript studies the original seven-coordinate cuboid surface
[
ar Ssubsetmathbb P^6,
]
with edge coordinates (a_1,a_2,a_3), face-diagonal coordinates (b_1,b_2,b_3), and space-diagonal coordinate (c), satisfying
[
a_2^2+a_3^2=b_1^2,quad
a_1^2+a_3^2=b_2^2,quad
a_1^2+a_2^2=b_3^2,quad
a_1^2+a_2^2+a_3^2=c^2.
]
It claims a complete classification over (mathbb C) of all irreducible curves of geometric genus at most one on (ar S): exactly 92 curves:
- 32 known conics in (a_1a_2a_3c=0);
- 12 genus-one degree-four curves in (b_k=0);
- 48 genus-one degree-four curves in (a_j=pm a_k) or (a_j=pm ic).

The proof architecture is a Picard-ball quotient uniformization of the minimal resolution, a Gauss–Bonnet inequality excluding rational curves outside the boundary, and a classification of totally geodesic genus-one curves by their images in the seven-line plane quotient. The manuscript gives a detailed argument in §§2–6 and computational appendices. See the abstract and Theorem 2, especially PDF lines 6–8 and 44–53; Proposition 4.1 and Proposition 5.3; and the proof of Corollary 3 at lines 1035–1038.

## Exact conditional consequence if the claimed theorem is correct

The manuscript's Corollary 3 argues that Bombieri–Lang for the minimal resolution (S) implies finitely many nondegenerate (K)-points whenever (sqrt2
otin K) and (i
otin K). For (K=mathbb Q), its exclusion of the 140 curves on (S) is:
- exceptional curves map to nodes;
- the 32 conics have one of (a_1,a_2,a_3,c) zero;
- the 12 curves (b_k=0) have a face diagonal zero;
- on (a_j=pm a_l) for edge coordinates, a nondegenerate point forces (b_m^2=2a_j^2), hence (sqrt2in K);
- on (a_j=pm ic), a nondegenerate point forces (iin K).

The remaining logic is: Bombieri–Lang makes the rational points non-Zariski-dense; if infinitely many remained, a curve component of their Zariski closure would be defined over (K), have infinitely many (K)-points, and hence have geometric genus at most one by Faltings. The claimed curve classification then excludes every such nondegenerate (K)-curve. Therefore the set is finite.

The user's standing authorization to assume the full standard Vojta conjecture would, in its usual general-type consequence, supply the Bombieri–Lang non-density input. Thus, **if Sato's curve-classification theorem is correct**, it would upgrade the current conditional non-density reduction to **conditional finiteness of perfect cuboids up to scaling over (mathbb Q)**.

It would still **not prove nonexistence**. Finiteness does not rule out a finite nonempty set.

## Distinction from the project's K3 model

Do not identify the two plane quotients:
- Sato's quotient is the sign-change quotient of the original seven-coordinate surface, with plane coordinates ((a_1^2:a_2^2:a_3^2)) and seven branch lines (x=0,y=0,z=0,x+y+z=0,y+z=0,x+z=0,x+y=0).
- The project's K3 model (\kappa^2=(x^2+y^2)(x^2-z^2)(y^2-z^2)) uses the product-only variables (x=E-B,y=F-C,z=D-G) and a different six-line arrangement.

The external theorem is potentially more direct for the original rational cuboid points. It does not retroactively prove the project's separate K3 branch calculations.

## Audit priorities before relying on it

1. Independently verify the uniformization ((S\setminus E,\frac12L)\cong\mathbb B^2/\Lambda), including the precise congruence subgroup and cusp compactification.
2. Audit the area identity in Lemma 3.7 and all four local contributions in Proposition 4.1; this is the crucial genus lower bound.
3. Independently verify the classification of stabilizers/mirrors and the arithmetic fact that the normal vector of every genus-one geodesic is defined over \(\mathbb Q(i)\).
4. Re-derive the plane-image degree and intersection count in Proposition 5.3, including the exclusion of conics.
5. Reproduce every appendix computation from the exact tagged repository, not merely the reported output. The paper says `run_all.sh` reproduces the checks in about 24 minutes.

Until these audits are completed and the date/status issue is resolved, treat the result as a promising external claim, not as a theorem adopted into the project's proven-results ledger.


## Provenance correction and independent local audit (2026-12-09)

A second search pass found an identifier collision that must be recorded explicitly. The string `2612.00964` is a real arXiv identifier, but arXiv:2612.00964 is **Nathan Vander Werf, “Generators and relations for \\(O_n^\\circ(V)\\)”**, in quantum algebra—not Shuma Sato's cuboid paper. Therefore the cuboid PDF's filename `2612.00964v1` must not be represented as an arXiv identifier or cited as an arXiv preprint. Searches for the exact cuboid title and author returned the Hexagon-hosted PDF, but no independent arXiv record or other independent publication record was located in this pass. The PDF itself says “Shuma Sato” and “December 10, 2026”. Status remains **unverified, future-dated relative to the project date**. The GitHub repository named in the manuscript is a separate source artifact, not proof of authorship or publication.

Primary provenance references:
- Cuboid PDF: https://hexagonmath.org/pdf/2612.00964v1
- The actual unrelated arXiv identifier: https://arxiv.org/abs/2612.00964
- Tagged computational repository: https://github.com/aomussi/perfect-cuboid-curves/tree/v1.0.0

### Independent audit: Proposition 4.1 local inequality

I re-derived the bookkeeping in Proposition 4.1 from the displayed local models. The global chain is internally consistent:

1. Lemma 3.7 gives
   \\(\\frac{1}{2\\pi}\\int\\nu^*\\omega=(K_S+E+\\tfrac12L)\\cdot C=3K_S\\cdot C=3N.\\)
   Since the induced curve metric is (h=\\tfrac23\\nu^*\\omega), its area is (4\\pi N), so \\(\\frac1{2\\pi}\\int h=2N\\).
2. The Gauss equation gives (K(h)\\leq-1), and the punctured-surface Gauss–Bonnet formula yields (2N\\leq2g-2+\\sum_q\\rho_q).
3. At an interior ramification point, \\(\\rho_q=-k\\leq0\\). At (L\\setminus E), the orbifold coordinate (s^2=v) gives \\(\\rho_q=\\max(1-m,1-b_q/2)\\leq b_q/2\\), with equality only for (b_q=1). At (E\\setminus L), the cusp asymptotic gives \\(\\rho_q=1\\leq a_q\\), with equality only for (a_q=1). At (E\\cap L), the same cusp estimate gives \\(\\rho_q=1\\leq a_q+b_q/2\\), and this is strict because both local intersection multiplicities are positive.
4. Summing the local upper bounds gives \\(\\sum_q\\rho_q\\leq(E+L/2)\\cdot C=2N\\), hence (g\\geq1). Equality for (g=1) forces all local bounds to be equalities, excludes (E\\cap L), forces transverse smooth branches at (E) and (L), and forces the second fundamental form to vanish away from the boundary.

I found **no arithmetic or sign error** in this local-term summation on this pass. This is an internal derivation audit, not an independent proof of Lemma 3.7's global analytic extension, the ball-quotient uniformization, or the stabilizer hypotheses. In particular, the cusp metric asymptotics and the use of the toroidal compactification still depend on Theorem 1 and Lemma 3.7.

The tagged repository README says `run_all.sh` reproduces finite-group, cusp, mirror, and geodesic consistency computations, and explicitly says the Appendix A.5 sweeps are consistency checks not used in the proofs. The repository has no `prop41/` computation directory; Proposition 4.1 is an analytic proof, not something certified by those scripts. The full `run_all.sh` suite has **not** been run in this audit.

### Current verdict

- The local Gauss–Bonnet inequality appears coherent after direct checking of its four local cases.
- The main remaining proof risks are the global area identity/toroidal analysis, the explicit lattice uniformization, and the arithmetic/stabilizer classification used in Section 5.
- The exact plane-arrangement counting in Proposition 5.3 remains internally consistent on the algebraic arithmetic already checked, but is downstream of those unverified geometric inputs.
- Do not upgrade the theorem's status based on this audit. Even if the theorem is correct, its Vojta/Bombieri–Lang consequence is conditional finiteness, not nonexistence.


## §74. Further normalization audit of Lemma 3.7 (2026-12-09)

A closer dimensional/coordinate check found a **harmless but real normalization inconsistency** in the displayed cusp formulas of Lemma 3.7. The paper defines
`u=exp(2 pi x_e/sigma)`, while the Siegel coordinate is `rho=-2 Re(x_e)-|x_g|^2`. These definitions imply
[
|dx_e|=rac{sigma}{2pi}|u|^{-1}|du|,
qquad
ho=-rac{sigma}{pi}log|u|-|v|^{2/m}.
]
The displayed equations instead give `|dx_e|=(2/pi)|u|^{-1}|du|` and `rho=-(pi/2)log|u|-|v|^{2/m}`. Those constants are not mutually compatible with the stated general `sigma`; in particular, the first would require `sigma=4`, while the second would require `sigma=pi^2/2`. The cusp center generator `N(0,i sigma)` varies with the finite-index subgroup, so these cannot both be universal normalizations as written.

This does **not** presently invalidate Lemma 3.7's conclusion: replacing the coefficient of `-log|u|` by any positive constant leaves the needed asymptotic `rho ~ c |log r|`, hence `r partial_r(-3 log rho)=O(1/|log r|)`, unchanged. The boundary term in Stokes still tends to zero. It is a correction needed for a rigorous presentation, not a counterexample to the area formula.

The more important global dependency remains the asserted existence and smoothness of the toroidal compactification with the specified cusp charts, plus the explicit lattice identification. No fatal gap has been established in Lemma 3.7 or Proposition 4.1 in this pass. The audit must not be described as a complete independent proof.

### Consequence for the cuboid problem

Even granting Theorems 1 and 2, and granting the user's Vojta hypothesis in a form implying Bombieri–Lang non-density, the logical output is only:
[
#{	ext{nondegenerate rational points on }ar S}<infty.
]
The argument leaves a finite set of isolated rational points untouched. A rational perfect cuboid would be one such point. Neither ordinary abc nor the qualitative non-density conclusion of Vojta supplies an effective height bound or proves that this finite set is empty. To finish nonexistence one needs a genuinely new input: e.g. an effective height bound plus a certified finite check, or an arithmetic argument ruling out isolated nondegenerate rational points. This is the present obstruction, not a missing large search.
