# Cipollini's genus-five curve, correlated Kummer halves, and the six-atom crosswalk

**Date:** 2026-12-10  
**Primary source:** Ricky Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526v1.  
**Related sources:** René Peschmann, arXiv:2604.28072 and arXiv:2604.09328; Valery Asiryan, arXiv:2610.10643.  
**Status:** exact coordinate crosswalk proved by substitution; elliptic doubling identities and bounded-fiber eliminations are imported from the cited preprint. This is not a global obstruction.

## 1. Why this paper matters to the repository

Cipollini completes the complementary 968 fibers left by Peschmann's 1,072-fiber theorem. The common parameter set is
\[
\mathcal P_{100}=\{(m,n):2\le m\le100,\ 1\le n<m,\ \gcd(m,n)=1,\ m-n\text{ odd}\},
\]
with 2,040 pairs. The two papers together report excluding every fiber in this bounded set. A fixed \((m,n)\) fiber still allows unbounded \((a,b)\), so this is an infinite-in-the-other-parameters theorem on each listed fiber, but it does not cover \(m>100\).

The paper's most portable contribution is not the finite list itself. It is a direct genus-five curve whose elliptic quotients carry four correlated rational points that are explicitly divisible by two. This produces simultaneous Kummer constraints that can be used before attempting a full genus-five rational-point computation.

## 2. Exact map from our master tuple to the genus-five curve

Use the repository's standard master-tuple notation
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U=m^2-n^2,\quad V=2mn,\quad W=m^2+n^2,
\quad g=\gcd(U_1,U).
\]
The primitive Euler-brick edges are
\[
A=\frac{U_1U}{g},\qquad
B=\frac{V_1U}{g},\qquad
C=\frac{U_1V}{g},
\]
where \(A\) is the unique odd edge. Let \(E,F,G\) be the face diagonals opposite the usual pairs, so
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,
\quad D^2=A^2+B^2+C^2.
\]

Cipollini defines the curve parameter and three square roots by
\[
\tau=\frac{UV_1}{U_1},\qquad
y_U=\frac{UW_1}{U_1},\qquad
y_V=\frac{\sqrt M}{U_1},\qquad
y_W=\frac{\sqrt{F_{\rm master}}}{U_1},
\]
where to avoid a naming collision with our physical face diagonal \(F\), the master-tuple square expressions are
\[
M=(V_1U)^2+(U_1V)^2,\qquad
F_{\rm master}=(W_1U)^2+(U_1V)^2.
\]
For a perfect specialization, \(\sqrt M=gG\) and \(\sqrt{F_{\rm master}}=gD\). Direct substitution gives the exact physical-coordinate form
\[
\boxed{
\tau=\frac{UB}{A},\quad
y_U=\frac{UE}{A},\quad
y_V=\frac{UG}{A},\quad
y_W=\frac{UD}{A}.
}
\]
Indeed, \(B/A=V_1/U_1\), \(E/A=W_1/U_1\), \(g/U_1=U/A\), and the two master square roots are \(gG,gD\).

These coordinates satisfy
\[
y_U^2=\tau^2+U^2,\qquad
y_V^2=\tau^2+V^2,\qquad
y_W^2=\tau^2+W^2.
\]
For example,
\[
y_V^2-\tau^2
=\frac{U^2(G^2-B^2)}{A^2}
=\frac{U^2C^2}{A^2}=V^2,
\]
because \(C/A=V/U\); the other two identities follow from \(E^2=A^2+B^2\) and \(D^2=A^2+B^2+C^2\). Thus every positive perfect master-tuple specialization gives a positive rational point on
\[
C_{U,V,W}:\quad
y_U^2=\tau^2+U^2,\quad
y_V^2=\tau^2+V^2,\quad
y_W^2=\tau^2+W^2.
\]
The map is a necessary-condition map in the direction used for exclusion. Do not silently use the converse without checking all exceptional and degeneracy conditions.

The smooth projective model has genus five: its degree-eight map to the \(\tau\)-line is branched at \(\pm iU,\pm iV,\pm iW\), six branch values each contributing four simple ramification points. Its sixteen rational boundary points (eight at \(\tau=0\), eight at infinity) are degenerate and do not represent positive perfect cuboids.

## 3. Four elliptic quotients and their explicit halves

For \(d_i,d_j\in\{U,V,W\}\), Cipollini uses
\[
E_{ij}:Y^2=X(X+d_i^2)(X+d_j^2),
\qquad
P_{ij}=(\tau^2,\tau y_i y_j).
\]
There are three such curves \(E_{UV},E_{UW},E_{VW}\). There is also
\[
E_\Sigma:Y^2=(X+U^2)(X+V^2)(X+W^2),
\qquad
P_\Sigma=(\tau^2,y_Uy_Vy_W).
\]
(The source denotes the fourth curve \(E_A\); \(E_\Sigma\) is used here to avoid confusing it with the physical edge \(A\).)

On the positive chart, the source gives the explicit halves
\[
Q_{ij}=
\left(
(\tau+y_i)(\tau+y_j),\
(\tau+y_i)(\tau+y_j)(y_i+y_j)
\right),
\qquad 2Q_{ij}=P_{ij},
\]
and
\[
Q_\Sigma=
\left(
\tau^2+y_Uy_V+y_Uy_W+y_Vy_W,\
(y_U+y_V)(y_U+y_W)(y_V+y_W)
\right),
\qquad 2Q_\Sigma=P_\Sigma.
\]
These identities are verified in the paper by substitution in the split cubic models and the duplication formula. They should be imported as exact formulas, not as a heuristic inferred from numerical points.

### Kummer consequence

For a split cubic
\[
E:Y^2=(X-e_1)(X-e_2)(X-e_3),
\]
the standard 2-descent/Kummer map records the three square classes
\[
\delta_i(P)=[X(P)-e_i]\in\mathbb Q^\times/\mathbb Q^{\times2},
\]
with the usual exceptional definitions at 2-torsion and the identity. If \(P=2Q\), then its Kummer image is trivial. In the present situation this is visible directly:
- on \(E_{ij}\), the three coordinate factors at \(P_{ij}\) are \(\tau^2,y_i^2,y_j^2\);
- on \(E_\Sigma\), the three factors at \(P_\Sigma\) are \(y_U^2,y_V^2,y_W^2\).

Thus a positive point of \(C_{U,V,W}\) produces four simultaneous elliptic points with trivial 2-Kummer classes and with explicitly correlated halves. The correlation is essential: all four points arise from the same \((\tau,y_U,y_V,y_W)\). Treating the four elliptic curves as independent loses information.

## 4. Translate M-25 into the same master-tuple coordinates

M-25 gives, in the all-odd rank-two Kummer-\(T\) branch,
\[
N_{\rm odd}=N_1N_2N_3,\quad
\gcd(N_i,N_j)=1,\quad
N_1\mid A,\ N_2\mid B,\ N_3\mid C.
\]
Substituting the master-tuple edge formulas yields the exact necessary support conditions
\[
N_1\mid \frac{U_1U}{g},\qquad
N_2\mid \frac{V_1U}{g},\qquad
N_3\mid \frac{U_1V}{g}.
\]
Equivalently, for every odd \(p\mid N\), its selected index imposes
\[
\begin{array}{c|c}
i(p)&\text{positive valuation condition}\\ \hline
1&v_p(U_1)+v_p(U)-v_p(g)>0\\
2&v_p(V_1)+v_p(U)-v_p(g)>0\\
3&v_p(U_1)+v_p(V)-v_p(g)>0.
\end{array}
\]
This is a direct translation of the physical edge partition, not a new restriction on the master tuple by itself. A prime can divide more than one physical edge; the \(N_i\) partition records which half-angle coordinate is the unique nonunit, not exclusive divisibility by that edge.

The physical-coordinate version of the genus-five map also gives
\[
v_p(\tau)=v_p(U)+v_p(B)-v_p(A),\quad
v_p(y_U)=v_p(U)+v_p(E)-v_p(A),
\]
\[
v_p(y_V)=v_p(U)+v_p(G)-v_p(A),\quad
v_p(y_W)=v_p(U)+v_p(D)-v_p(A).
\]
These equations are a clean interface for local calculations on \(C_{U,V,W}\). They do not yet identify an \(N_i\)-prime with a particular Kummer coordinate on one of the four elliptic quotients: those Kummer coordinates are all trivial for the doubled points. The missing information lives in the halves, their local denominators, and the pullback of the physical atom divisors.

## 5. What Cipollini's 968-fiber proof actually imports

The paper divides the 968 complementary fibers as follows:
- 585 are eliminated by the core whole-fiber concordant and \(C_\pm\) rank-zero/infinity arguments: 320 concordant fibers and 396 \(C_\pm\) fibers, with 131 in both sets;
- 263 more are eliminated by \(\mathbb Q(i)\)-trace rank-zero (96), exact concordant/Ono-type rank-zero (93), \(C_\pm\) rank-zero (34), negative-branch genus two (12), bielliptic quadratic Chabauty (15), one \(E_{uV}\) rank-zero case, and isogeny/Gaussian-Mordell–Weil/CRT (12);
- 46 further fibers are handled by variants of the height/Kummer proposition or a higher 2-isogeny rank-zero argument;
- the final 74 split into 35 \(E_{uV}\) higher 2-isogeny descents, 23 central \(L\)-value enclosures, six \(C_\pm\) higher-descent/full-five/CM cases, eight rank-one height/Kummer sieves, one exact 2-primary projection at 2, and one full algebraic 8-descent.

The resulting count is \(848+46+74=968\). Together with Peschmann's 1,072 fibers, the authors report the full 2,040-fiber exclusion for \(m\le100\). Bounded rational-point searches are not used as completeness arguments; the stated certificates are rank/descent, exact torsion, explicit lift, or local-sieve arguments.

### Reproducibility and audit boundary

The paper states that the companion package contains exact inputs, scripts, outputs, valuation trees, component/Kummer images, local series, and the fiber-by-fiber ledger. Its p-adic height sieve uses the all-order coefficient bound
\[
v_p(c_N)\ge -4-2\lfloor\log_p(N+1)\rfloor.
\]
For \(p\ge11\), retaining degrees \(0,\ldots,22\) of a degree-24 expansion and applying the stated rescaling yields complete congruences modulo \(p^{20}\). The paper points to the file proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md in the companion package for the all-order derivation. This repository has not independently inspected or replayed that proof file or the package's computations. Accordingly, the 968-fiber result is recorded as an external preprint theorem claim with its bounded scope and a specific reproducibility audit task, not as a locally verified theorem.

## 6. New research questions created by the crosswalk

1. **Pull back atom divisors to the genus-five curve.** Express \(A,B,C,D,E,G\) as rational functions on the master-tuple/genus-five model, then compute the divisors of the six pairwise gcd support functions on a suitable integral model. The desired output is a valuation-incidence matrix that can be compared with M-22.
2. **Lift M-25 from edges to the four elliptic halves.** For each \(p\mid N_i\), calculate the \(p\)-adic valuations of the coordinates of \(Q_{UV},Q_{UW},Q_{VW},Q_\Sigma\), not just of the doubled points. Determine whether the unique nonunit half-angle index forces a forbidden local Kummer pattern on one of these halves.
3. **Use the four simultaneous doubles outside the bounded fiber list.** For \(m>100\), first test rank-zero quotient obstructions and exact torsion/lift counts. Only then invoke the expensive genus-five height/Kummer sieve.
4. **Audit the all-order tail estimate independently.** Reconstruct the division-polynomial and local-height coefficient bounds in a stand-alone proof, and test the package's exact local-disk implementation. Do not treat a stated congruence precision as complete until the tail estimate is proved for every retained disk.
5. **Compare the genus-five Kummer data with Peschmann's genus-three Kummer character.** Both are descent structures attached to cuboid specializations, but they live on different models and have different functions. An explicit correspondence is required before identifying their square classes.

## 7. Scope and prior-art discipline

- The master-tuple parametrization is imported from Peschmann; the genus-five curve and four elliptic quotients are imported from Cipollini.
- The exact substitution \((\tau,y_U,y_V,y_W)=(UB/A,UE/A,UG/A,UD/A)\) is verified here from the repository's master-tuple formulas.
- The \(N_i\) divisibility statements are M-25; their substitution into \((U_1,V_1,U,V,g)\) is an exact coordinate translation.
- The explicit elliptic halves and the 2-Kummer interpretation are prior literature, not new discoveries.
- The pullback of the six atom divisors to the genus-five curve, and any resulting new local obstruction, remain open.
- The combined \(m\le100\) result is a bounded-fiber theorem claim, not a proof of unrestricted perfect-cuboid nonexistence.


## Explicit half-point Kummer crosslink (M-27)

The three pairwise elliptic halves have Kummer images that factor as pairwise products of ([t+y_i]), ([t+y_j]), and ([y_i+y_j]). In physical coordinates the six forms are (B+E,B+G,B+D,E+G,E+D,G+D), forming a second K4 on four labels. This is a concrete expression for the previously open half-coordinate/atom-divisor bridge, but its valuation relation to the original six gcd atoms remains open. See GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md.


## M-28 crosslink — local valuation fingerprints of the half-Kummer sum graph

`GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md` derives the six sum–difference identities for the second K4 on `(B,E,G,D)`, gives the atom-stratum parity vectors for odd `p|N` in the all-odd rank-two T branch, and computes the stacked `9×6` half-Kummer map. Its rank is 5 with common-twist kernel `(1,1,1,1,1,1)`. The local vectors depend on minimum endpoint valuations in `v,e,q_B,q_C`; singleton `B` retains the exceptional `E+G` bit. The companion audit checks identities and all 64 matrix inputs, not the hand valuation proof. This is not a cuboid obstruction.


## M-29: the fourth elliptic quotient is the fourth sum-K4 face

The explicit `Q_Sigma` half has Kummer factors `(E+G)(E+D)`, `(E+G)(G+D)`, `(E+D)(G+D)`. Thus the four elliptic quotients see all four triangular faces of the sum K4 on `{B,E,G,D}`. The fourth quotient adds no F2 rank: its three rows are combinations of the first nine and the full `12×6` map has rank 5 with common-twist kernel. See `GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md`.


## M-30 two-face support law

Combining the M-28 physical atom-to-sum parity table with M-29's four-quotient matrix shows that a nonzero local sum-edge bit is visible on exactly the two elliptic quotient faces containing that edge. The diagonal atoms map `q_A→GD`, `q_B→BD`, `q_C→ED`; the ordinary atoms `v,e` map to `BE,BG`. See `GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md`.

## M-34: full local dictionary
The physical support → torsion index/magnitude → second sum-K4 edge → two quotient faces chain is assembled in `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md`. This is the combined local dictionary for M-23–M-32. It retains the key caveat that the parity bit can vanish and that the torsion sign/common twist are not determined by support alone.

## Genus-five 2-cover descent method comparison

Daniel R. Hast's Explicit Two-Cover Descent for Genus 2 Curves (arXiv:2009.10313v4) constructs a different genus-five curve as a quotient of a 16-cover and a hyperplane section of a twisted Kummer surface. Its Jacobian is isogenous to a restriction of scalars of a genus-one Jacobian over a degree-five étale algebra; the divisor pullback formula in Remark 4.2 gives a concrete route from squareclass functions to valuation data. This is a useful methodological comparison for the present Kummer/atom matrices, but Hast's curve is not Cipollini's master-fibre curve. A genus-two quotient and explicit morphism are prerequisites before importing this descent. See GENUS_FIVE_TWO_COVER_DESCENT_LITERATURE_CROSSLINK_2026-12-10.md.


## B-star / physical K4 crosslink

The physical-coordinate point is exactly the B-star of the cuboid: the three equations are the scaled triangles (A,B,E), (B,C,G), and (B,F,D), with common leg B. Their leg gcds are v,e,q_B, so the genus-five square roots are the common scaling of the corresponding Gaussian hypotenuses v(E/v), e(G/e), q_B(D/q_B). The three star atoms are one row of the K4 star-incidence system underlying M-22 and M-84. The six Kummer linear forms (B+E,B+G,B+D,E+G,E+D,G+D) form the second K4 already exposed in M-27/M-29. The cross-branch synthesis and audit are in `GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md` and `genus_five_star_k4_crosslink_audit.py`.
