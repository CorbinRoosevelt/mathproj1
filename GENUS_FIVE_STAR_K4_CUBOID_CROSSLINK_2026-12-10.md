# The genus-five master-fiber curve is the B-star cover of the physical K4

**Date:** 2026-12-10  
**Classification:** exact cross-branch structural crosswalk; algebraic identities and F2 maps. This is not a new global obstruction, and it does not identify Cipollini's undefined full-five descent algorithm.

## 1. Exact identification: three physical triangles at one K4 vertex

Use the standard master-tuple notation
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U=m^2-n^2,\quad V=2mn,\quad W=m^2+n^2,\quad g=\gcd(U_1,U).
\]
The physical edges and diagonals are
\[
A=U_1U/g,\quad B=V_1U/g,\quad C=U_1V/g,
\]
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2.
\]
On the perfect-cuboid specialization, \(D^2=B^2+F^2\) as well.

Cipollini's genus-five coordinates, in the notation of the genus-five crosswalk, are
\[
\tau=UB/A,\qquad y_U=UE/A,\qquad
y_V=UG/A,\qquad y_W=UD/A.
\]
The identities \(C/A=V/U\) and \(F/A=W/U\), together with the physical Pythagorean equations, give
\[
\begin{aligned}
y_U^2-\tau^2
 &= (U/A)^2(E^2-B^2)=U^2,\\
y_V^2-\tau^2
 &= (U/A)^2(G^2-B^2)=(UC/A)^2=V^2,\\
y_W^2-\tau^2
 &= (U/A)^2(D^2-B^2)=(UF/A)^2=W^2.
\end{aligned}
\]
Hence the genus-five curve
\[
y_U^2=\tau^2+U^2,\quad
y_V^2=\tau^2+V^2,\quad
y_W^2=\tau^2+W^2
\]
is not merely analogous to the cuboid's triangle system. Its rational point is exactly the common scaling \(U/A\) of the three right triangles
\[
(A,B,E),\qquad (B,C,G),\qquad (B,F,D).
\]
All three triangles have the physical edge \(B\) as a common leg. This is the **B-star** of the physical cuboid K4.

The implication is one-way in the proof application: a positive perfect-cuboid specialization gives a rational point on this curve. No converse from an arbitrary rational point is asserted.

## 2. The star is visible in the six physical gcd atoms

The six physical atoms are the six edges of the K4 on square-coordinate labels \(\{A,B,C,D\}\):
\[
v=(A,B),\quad u=(A,C),\quad e=(B,C),\quad
q_A=(A,D),\quad q_B=(B,D),\quad q_C=(C,D).
\]
The three B-star triangles have leg gcds
\[
\gcd(A,B)=v,\qquad \gcd(B,C)=e,\qquad \gcd(B,F)=q_B.
\]
Thus the three Gaussian integers belonging to the B-star are exactly
\[
\alpha_v=(A+iB)/v,\quad
\alpha_e=(B+iC)/e,\quad
\alpha_{q_B}=(F+iB)/q_B.
\]
Their hypotenuse quotients are \(E/v,G/e,D/q_B\). In particular,
\[
(y_U,y_V,y_W)=\frac UA\,(vH_v,\ eH_e,\ q_BH_B),
\]
where \(H_v=E/v,\ H_e=G/e,\ H_B=D/q_B\).

This is the precise interface between the genus-five square roots and the six-row Gaussian prime generator: the B-star uses the \(v,e,q_B\) rows, together with their atom normalizers. At a split prime \(p\), the Gaussian orientation/exponent matrix controls the prime exponents in these three normalized hypotenuses; the common scalar \(U/A\) and the atom valuations must still be included when passing to the unnormalized curve coordinates.

The four formal K4 star supports are
\[
A:\{v,u,q_A\},\quad
B:\{v,e,q_B\},\quad
C:\{u,e,q_C\},\quad
D:\{q_A,q_B,q_C\}.
\]
The D-star is the three body-diagonal triangles sharing hypotenuse \(D\), rather than a positive common-leg star of the displayed \(\tau^2+d_i^2\) form. It is included in the K4 incidence table, but must not be silently treated as another positive copy of the B-star curve.

## 3. The star-incidence matrix and M-22

With columns ordered \((v,u,e,q_A,q_B,q_C)\), the four K4 star-incidence rows are
\[
S=
\begin{pmatrix}
1&1&0&1&0&0\\
1&0&1&0&1&0\\
0&1&1&0&0&1\\
0&0&0&1&1&1
\end{pmatrix}.
\]
Over \(\mathbb F_2\), \(S\) has rank \(3\), and the sum of its four rows is zero. Its first three rows are exactly the three star observations \((a,b,c)\) in M-22; the D-star row is \(a+b+c\). The last three M-22 observations are selector coordinates that complete this dependent star-incidence channel to an invertible six-coordinate decoder.

This explains why the M-22 atom decoder and the genus-five curve meet at the B-star without being the same map:
- M-22 reconstructs the six atom parities from three dependent K4-star observations plus three selectors.
- The genus-five curve uses one star's three triangles as a simultaneous \((\mathbb Z/2)^3\)-cover.
- The six-Gaussian generator records split-prime exponents in all six atom-normalized triangles.
- M-83 adds valuation weights to the K4 star and identifies the valuation-leading vertex/edge behavior.

The shared K4 is an exact incidence structure, not a claim that these four coordinate systems are interchangeable.

## 4. The second K4: the four elliptic quotients' Kummer functions

The genus-five curve has three pairwise elliptic quotients indexed by \(UV,UW,VW\), plus the triple-product quotient \(E_\Sigma\). For the explicit halves, define
\[
L_U=\tau+y_U,\quad L_V=\tau+y_V,\quad L_W=\tau+y_W,
\]
\[
S_{UV}=y_U+y_V,\quad S_{UW}=y_U+y_W,\quad S_{VW}=y_V+y_W.
\]
The physical coordinate map gives
\[
(L_U,L_V,L_W,S_{UV},S_{UW},S_{VW})
=\frac UA(B+E,B+G,B+D,E+G,E+D,G+D).
\]
These six linear forms are the six edges of a **second K4**, now on labels \(\{B,E,G,D\}\). The three pairwise elliptic halves see three triangular faces; the fourth quotient sees the remaining face. The four Kummer maps are therefore a face-by-face observation system on this second K4.

For each pair quotient, the Kummer map on its explicit half is the pairwise-product map on three linear forms. In additive \(\mathbb F_2\) notation its matrix is
\[
H_3=
\begin{pmatrix}
0&1&1\\
1&0&1\\
1&1&0
\end{pmatrix}.
\]
This matrix has rank \(2\), kernel \(\langle(1,1,1)\rangle\), and image the even-weight subspace. The fourth quotient adds no rank to the full six-sum Kummer map; the full map has rank \(5\) and common all-six twist kernel, as recorded in M-29.

## 5. A repeated three-bit operator: Kummer pair-products and torsion orientations

The O2 matrix is a row permutation of the Kummer pairwise-sum matrix; both have rank two, common-flip kernel, and even-weight image. In the O2 row order used by the coupled six-Gaussian generator, write it as H3. There, with \(s_A,s_B,s_C\) the body-triangle orientation bits and \(r_i=1_{\{\rho_i=-1\}}\), the stacked formula is
\[
(r_1,r_2,r_3)^T
=H_3(s_A,s_B,s_C)^T+(1,1,1)^T.
\]
Thus:
- the genus-five half-Kummer pair-product map is the pairwise-sum operator in Kummer output order (xy,xz,yz);
- the torsion-orientation map is its affine translate by \((1,1,1)\);
- both have the same common-flip kernel.

The matrices differ only by an output-row permutation; this is an equality of the underlying pairwise-sum operator, not an identification of their inputs or arithmetic meanings. In particular, the three rows of O2 refer to the mutually exclusive \(q_A,q_B,q_C\) support strata; they are not three simultaneous torsion signs at one fixed prime. The shared kernel is a common-twist ambiguity in the abstract three-factor pairwise map, not a new prime-local relation among \(\rho_1,\rho_2,\rho_3\).

## 6. What this adds to the cross-branch research map

The exact combined diagram is
\[
\text{physical K4 atoms}
\longrightarrow
\text{B-star }(v,e,q_B)
\longrightarrow
\text{genus-five }(\mathbb Z/2)^3\text{ cover}
\longrightarrow
\text{six-sum K4}
\longrightarrow
\text{four elliptic-half Kummer maps}.
\]
In parallel, the six-Gaussian generator supplies the six normalized triangle prime exponents, M-83 supplies the weighted-star valuation data, and the torsion-orientation matrix supplies the affine \(H_3\) character map.

This is the most concrete bridge between the master-tuple/Kummer stream and the 968-fiber genus-five stream found in this refresh. It gives a natural way to organize the local data needed in a future full-five descent audit: first identify the star support and atom normalizers, then retain the six sum-form valuations/units, then impose the correlated elliptic Kummer images. It does **not** reconstruct Cipollini's full-five descent or certify its 968 rows.

## 7. The five-factor Jacobian issue remains separate

The 968-fiber branch independently reconstructs
\[
\operatorname{Jac}(C)\sim E_{UV}\times E_{UW}\times E_{VW}\times E_A\times E_B.
\]
The first three factors are the pairwise character quotients of the B-star \((\mathbb Z/2)^3\)-cover; the triple-product character first gives a genus-two quotient, whose Jacobian splits into \(E_A\times E_B\). This is a geometric isogeny decomposition.

Do not infer that the paper's phrase full-five 2-descent means five independent elliptic 2-descents. The companion package must still specify the actual descent object, isogeny kernel, gluing conditions, local conditions, and per-fiber completeness. The five-factor geometry is a useful coordinate system for that audit, not a substitute for it.

## 8. Prior-art and scope labels

- **Imported / already in the repository:** the physical-coordinate map to the genus-five curve (GENUS_FIVE_KUMMER_ATOM_CROSSWALK, M-26); the six-atom K4 and M-22 decoder; the six Gaussian triangle network (M-50); the 12-coordinate generator and O2 (coupled six-Gaussian matrix); the four elliptic-half Kummer maps (M-27/M-29); the five-factor Jacobian reconstruction and the full-five audit warning (968-fiber docs/61).
- **New crosslink in this note:** the explicit interpretation of that genus-five curve as the B-star \((v,e,q_B)\) cover; the expression of its three square roots in terms of the corresponding normalized Gaussian hypotenuses and atom normalizers; and the repeated rank-two pairwise-sum operator (up to output-row permutation) linking Kummer products to the affine torsion-orientation map.
- **Not established:** a map identifying Kummer inputs with Gaussian orientation inputs; a Hensel/global realization of local orientation patterns; a new Selmer obstruction; a reconstruction of Cipollini's full-five algorithm; or unrestricted perfect-cuboid nonexistence.

## 9. Crosslinks

Within the master-tuple branch:
- GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md (M-26)
- GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md (M-27)
- GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md (M-28)
- GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md (M-29)
- MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md (M-22)
- S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md (M-84)
- SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md (M-50)
- COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md
- WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md (M-83)
- QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md (M-87)

Cross-branch bounded-fiber audit:
- 968-fibers-(Cipollini)/docs/61_common_full_five_descent_global_gate.md
- 968-fibers-(Cipollini)/docs/64_rank_one_eight_fiber_first_pass.md
- ccr-92cf07cd-v02ct4/RESEARCH_HANDOFF.md
- main/README.md and main/RESEARCH_HANDOFF_2026-12-09.md

## 10. Next research task

Construct the B-star local divisor/valuation map on an integral model of \(C_{U,V,W}\): pull back the divisors of \(A,B,C,E,F,G,D\), \(v,e,q_B\), and the six linear forms \(B+E,B+G,B+D,E+G,E+D,G+D\). Compare this exact divisor map with the M-22 atom decoder, M-28 six-sum parity table, M-83 weighted star, and the Gaussian exponent generator. Stop if the map is already implicit in the imported package or if it only recovers the known local parity fingerprints; the desired delta is a genuinely new divisor-class or local Selmer restriction.


## 11. Branch scope map and the separate cyclotomic line

The branch contents are complementary research records, not a linear supersession chain:

- main contains the later master-tuple/E1 synthesis and Korec/Wongpradit crosswalks.
- research/internet-update-2026-12-09 contains the expanded M-claim, local Kummer, six-Gaussian, and prime-local fingerprint development.
- 968-fibers-(Cipollini) contains the reorganized 968-row bounded-fiber package and its proof-audit notes.
- ccr-92cf07cd-v02ct4 contains the working audit/handoff history for the Cipollini package.
- claude/hopeful-mayer-mvn5fv is a separate Fermat/cyclotomic line, including the cyclosplit identity, small-order 3,4,6 analysis, generalized Bernoulli values, and minus class-number bounds.

The Claude branch shares broad tools with this project—Kummer theory, character decompositions, local congruences, and class-group information—but the arithmetic objects differ. Its cyclotomic class-number argument has not been mapped to the cuboid's Gaussian prime-orientation system, and the cuboid's F2 pairwise-product matrix is not a substitute for the cyclotomic eigenspace argument. No exact theorem transfer or common geometric object is currently established. Preserve that branch as a valid independent research stream; do not force a crosslink beyond this methodological comparison.


## Infinity character/divisor matrix crosslink (M-89)

The six Kummer linear forms (L_U,L_V,L_W,S_{UV},S_{UW},S_{VW}) have divisors supported at the eight infinity points, with coefficient vectors (-chi_U,-chi_V,-chi_W,-chi_{UV},-chi_{UW},-chi_{VW}). The missing triple character (chi_{UVW}) is the genus-two quotient whose Jacobian supplies the final two elliptic factors. The full 8-by-8 Hadamard table and audit are in GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md.


The follow-on M-90/M-91 chain completes the complementary fifth elliptic half and then proves its Kummer vector is affinely determined by the four earlier quotient vectors, with the common all-six twist surviving. See GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md and FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md.
