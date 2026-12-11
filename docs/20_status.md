# 20. Status of the project (Dec 8, 2026): what is proved, reduced and excluded

## Setup
- A perfect cuboid is equivalent to s ∈ Q(i), off the 9 mirrors, with the Kummer classes of
  (s, s² + 1, s² − 1) equal to those of s̄.
- Equivalently, E_s[8] ≅ Ē_s[8] compatibly, where E_s is the Legendre curve with full 4-torsion.
- The parameter surface is B ≅ (X(8) × X(8))/Δ(Z/2)³: of general type, with q = 0 and π₁ = 1.

## Proved (with independent verification scripts)
- **Theorem D (docs/10, docs/12):** E_s is never isogenous to Ē_s. The isogenous locus is closed. The
  verification is exact, including the curve identifications E′ ≅ 50b1 and 784h1.
- **Theorems A, B, C, C′ and Lemma E (docs/04, docs/03):** they exclude, respectively:
  - odd-degree and even-degree isogenies;
  - the étale correspondences;
  - all unramified rational curves on B other than the 32 conics.
- **Y ⇒ R (docs/11):** Conjecture Y (only the 24 octahedral graphs) implies Conjecture R (only the 32
  conics).
- **Level 8 exactly (docs/15):**
  - With full 4-torsion, a_P = N(P) + 1 − 16·det N. So "16-congruence" evidence is vacuous.
  - Near-cuboid pairs have trace depth exactly 5: 8-congruent and not 16-congruent. Unrelated pairs
    have depth 4.
- **Quasi-étale transfer (docs/19, Props 1–2):** B is a degree-24 S₄-cover, branched only at points, of
  all four Kani–Schanz surfaces Z_{8,r} (rational, K3, K3, κ = 1). This comes with a lifting criterion
  and a genus table for the Hecke-graph curves (script-verified; reproduces Kani's criterion).
- **Twist dictionary (ledger row 18):** supp(c₁) ⊂ primes of 2·gcd(A, D)·gcd(B, C). The twist primes
  are the primes at which the cuboid's right sub-triangles are non-primitive.

## Reductions (honestly labelled)
- **Unconditional.** Finiteness ⇔ SC (a uniform upper bound on the twist primes). This is a
  *reformulation*: every unconditional method (Faltings, Chabauty, Lawrence–Venkatesh, Corvaja–Zannier,
  the determinant method) needs SC, and none can supply it.
- **Conditional.** Lang's conjecture plus Stoll–Testa Q7.5 (equivalently Kani's (*): every genus ≤ 1
  curve on B is modular or cuspidal) gives finitely many perfect cuboids (Kani 2014). Q7.5 is a finite
  problem (rational curves have degree ≤ 176), now reducible to an enumeration on the rational surface
  Z̃_{8,1}. This is a real reduction, but it **cannot decide existence**.

## Auxiliary genus-five Chabauty route (new structural reduction)

The rational order-four Kummer cover \(C_T:z^2=f(P+T)/f(P)\), with \(2T=T_2\), is genus five. Its symmetry audit now gives
\[
J(C_T)\sim_{\mathbb Q}
E_A\times E_1\times E_1^{(-1)}\times E_2\times E_2^{(-1)},
\]
where
\[
E_A:y^2=(x+A)(x^2-4),\quad A=-2+4\kappa^2,
\]
\[
E_1:Y^2=X(X+4\kappa)(X-4),\qquad
E_2:Y^2=X(X+4\kappa)(X+4).
\]
The larger symmetry audit also finds an order-four translation lift \(\lambda(P,z)=(P+T,iz/f(P+T))\), with \(\lambda^2=\upsilon\); the generated subgroup has order 32 and quotient signature \((4,2,2,2)\). The key correction is the reciprocal lift \( (P,z)\mapsto(P+T_2,1/z)\), since \(F(P+T_2)=F(P)^{-1}\). Together with the inversion lift this yields a \(D_8\times C_2\) symmetry and a bielliptic genus-two quotient. The full derivation and quotient maps are in docs/26 §§2.11–2.14.

This is a potentially useful **auxiliary-curve** route, not a direct method on \(B\), so it does not contradict F5 below. Peschmann's Chabauty condition becomes the explicit five-elliptic rank inequality
\[
\operatorname{rk}E_A(\mathbb Q)+
\operatorname{rk}E_1(\mathbb Q)+\operatorname{rk}E_1^{(-1)}(\mathbb Q)+
\operatorname{rk}E_2(\mathbb Q)+\operatorname{rk}E_2^{(-1)}(\mathbb Q)<5.
\]
A later function-field calculation (docs/26 §§2.35–2.36) proves rk J(C_T)(Q(r)) = 0. This does not bound the ranks of the rational fibers: no uniform bound for the specialized sum has been proved. Per-fiber Chabauty alone is not a global solution; the remaining issue is a uniform specialization or rational-point argument across all admissible parameters. Also, Peschmann §5.4(c)'s statement \(2T_4=T_1\) conflicts with the actual rational 4-torsion: halves of \(T_1=(-A,0)\) have negative discriminant, while rational order-four points halve \(T_2=(2,0)\). Treat identification with the paper's notation accordingly.

## Excluded approaches (docs/14, docs/16, consolidated in docs/28; one line each)
- **F1 / B2′:** perfect cuboids exist over fields of every degree ≥ 2 (Euler bricks, Colman, Bremner).
  So no field-uniform, Galois or local property can work.
- **F2:** patterns in near-miss data are satisfied trivially by d = 1.
- **F3 / B1:** finiteness that holds per twist, per S or per group fails, because each cuboid
  generates its own data.
- **F4:** re-encodings (Galois images, Kani gluing, Bianchi forms, GSp₄) land back on B.
- **F5 / B8:** q = 0 and π₁ = 1 rule out methods requiring the corresponding structure on B itself (e.g. direct Mazur-type methods, direct Chabauty/formal immersion, or a nontrivial cover/self-map of B). This does not rule out auxiliary curves attached to individual fibers; F3 then requires any resulting bound to be uniform.
- **F6 / B4:** special-locus methods cannot reach the generic point.
- **F7:** counting bounds never reach 0.
- **F8:** size and abc bounds are blind to the Galois condition (abc gives only |c| ≫ H^{2−ε}).
- **F9:** the genericity fallacy (it is what killed docs/19 Prop 3).

## Open problems that would move the project
1. **Upper-bound the twist primes** (bound the non-primitivity primes of the sub-triangles). This needs
   a new global technique; none is known for simply connected surfaces of general type.
2. **Q7.5 via Z̃_{8,1}:** finite, conditional; a side result.
3. **Colman's question** (Fibonacci Quart. 1994): is there a perfect cuboid over Q(i) with all seven
   lengths nonzero? None exists with coordinates ≤ 200, but about 0.11 were expected, so this is
   uninformative.

## Verdict
- The conditional finiteness route uses Lang's conjecture together with Q7.5; neither is established here, and that route does not decide existence.
- Separately, unconditional finiteness is equivalent to SC, a reformulation of the open problem rather than a reduction.
- A resolution appears to require new input on rational points of this simply connected surface of general type; bounding twist-prime support is the main obstruction identified by the methods surveyed here, not a proved necessary condition for every conceivable approach.


The rational subgroup \(G_8=\langle\delta,\sigma,\upsilon\rangle\cong(\mathbb Z/2)^3\) gives a second, purely \(\mathbb Q\)-defined character decomposition: \(C_T/G_8=E_{\rm base}\) is elliptic, three index-two quotients are elliptic and 2-isogenous to \(E_{\rm base}\), and four free index-two quotients have genus two with elliptic Pryms. Thus \(J(C_T)\sim_{\mathbb Q}E_{\rm base}\times P_{00}\times P_{10}\times P_{01}\times P_{11}\). The next test is the exact kernel and exponent of this five-elliptic isogeny, to determine whether Stoll-style covering/elliptic-Chabauty methods apply.


The order-32 group generated over \(\mathbb Q(i)\) is identified as SmallGroups-library \((32,27)\), with signature \((2,2,2,4)\). This group/signature and a one-parameter canonical three-quadric family are already in Swinarski's classification. The quotient elliptic curves suggest the parameter relation \(c_8=\pm4(1-\kappa)/(1+\kappa)\) up to Legendre transformations; exact identification of the marked Galois covers remains open. The group action and five-elliptic decomposition are therefore not claimed as new general phenomena.



A stronger conclusion is now available: \(C_T\) has a rational subgroup \(A_{\rm diag}\cong(\mathbb Z/2)^4\) with quotient \(\mathbb P^1\), branched at the five rational values \(\infty,-A,2,-2,2+4\kappa\). The inertia generators are \(\delta B,C,\upsilon B,\upsilon C,\delta\), respectively; the deck factor in the first and third is essential. The quotient coordinate is \(t=x_E(2P+T)\). The canonical diagonal model, all twist classes, ten rational conics, full rational kernel, and 31 normalized étale covers are explicit in docs/26 §§2.19–2.28. Thus Stoll's covering-collection/elliptic-Chabauty method is structurally applicable per fiber, but no uniform Selmer/covering argument across \(\kappa\) has been obtained.


**Important correction:** the earlier inertia list in docs/26 §2.18 omitted the deck involution from two reflection stabilizers. The corrected list and fixed-point verification are in §§2.18–2.19. The branch values themselves are unchanged.


A new auxiliary arithmetic bound: over the Pythagorean function field \(\mathbb Q(r)\), the elliptic surfaces \(E_1,E_2\) are K3 surfaces with fibers \(I_2^4I_4^4\). Shioda–Tate gives geometric generic Mordell–Weil rank at most two for each (and their constant \(-1\)-twists). The function-field 2-descent images lie in squareclasses generated by \(-1,\kappa\), since \(1\pm\kappa\) are squares. This does not bound every specialized rank, but it makes Stoll's function-field specialization method a concrete next test. Details in docs/26 §2.20.


The distinguished rational point \(P_0\) on \(C_T\) has an eight-point orbit equal to the branch divisor of \(C_T\to E_A\). Its images on the four non-\(E_A\) character elliptics are branch 2-torsion, and its images on \(E_A\) are \(\pm T\) of order four. Hence the orbit contributes only torsion to all five elliptic factors; Stoll's generic rank-\(\ge5\) orbit obstruction does not apply automatically. Details in docs/26 §2.21.


The four canonical twist classes left open in §2.19 are now determined by the local expansion at the rational point above \(O\):
\[
(d_0,d_1,d_2,d_3,d_4)\equiv(-\kappa,-1,-1,-\kappa,1)
\]
in rational squareclasses. Thus the canonical model is the explicit intersection
\[
X_1^2-X_2^2-4\kappa^3X_0^2=0,\quad
\kappa X_3^2-X_2^2-4\kappa X_0^2=0,\quad
X_4^2+X_2^2-4\kappa^2X_0^2=0.
\]
See docs/26 §2.22 for the local-parameter derivation.


The four twists are now explicitly identified: the five character elliptics are \(E_2,E_1,E_2^{(-1)},E_1^{(-1)},E_A\), in branch-omission order \(i=0,\ldots,4\) (docs/26 §2.23). Despite repeated \(j\)-invariants, the five-elliptic quotient isogeny is justified by distinct \(A_{\rm diag}\)-characters: all off-diagonal correspondences vanish. Its kernel has order \(2^5\) and lies in \(J(C_T)[2]\); the rational conic classes are proved to span it exactly (docs/26 §§2.24, 2.27).


The canonical rational point and all ten conic points are now explicit: \(P_0=[1/(\kappa\rho_+):2:2/\rho_+:2/\kappa:0]\), with \(\rho_+^2=1+\kappa\); each \(Q_{ij}\) receives its projected rational point. This supplies the rational tangent points needed to write the étale double-cover equations in Stoll's construction. See docs/26 §2.25.


The ten tangent lines at the rational conic points are explicit. The conic classes generate the full rational kernel \((\mathbb Z/2)^5\), and all 31 nonzero kernel classes have normalized étale double-cover models (docs/26 §§2.27–2.28).


The rational conic classes are proved to generate the full isogeny kernel \(\ker\varphi=\langle T_{ij}\rangle\cong(\mathbb Z/2)^5\), by a branch-divisor parity argument. All 31 nonzero kernel classes have normalized étale-cover models (docs/26 §§2.27–2.28).


The exceptional 31st cover is now normalized as well. With \(\rho_+^2=1+\kappa\),
\[
\gamma_\Theta=\bigl(2^{20}\kappa^{13}\rho_+^{13}(\kappa-1)^3\bigr)^{-1}
\]
makes the normalized exceptional cover split above \(P_0\). Thus all 31 nonzero elements of the rational 2-isogeny kernel have explicit normalized étale double-cover models with rational lifts of the known orbit. The remaining Stoll work is the arithmetic of the quartic-field genus-one curves.


A further arithmetic simplification: all quartic étale algebras arising from the 90 Stoll representations are contained in the single field \(L=\mathbb Q(i,\sqrt\kappa)\). This follows because every conic coefficient has squareclass in \(\langle-1,\kappa\rangle\), using that \(1\pm\kappa\) are rational squares. Thus the genus-one curves are all defined over subfields of one biquadratic extension per parameter; only the rank/Selmer analysis remains. See docs/26 §2.29.


A concrete Stoll Case-2 cover \(T=[D_{01}-D_{02}]\) has étale algebra \(K=\mathbb Q(r)^4\), already split over \(\mathbb Q(q)\). Its four components are two copies each of elliptic curves \(E_+,E_-\) of rank one over \(\mathbb Q(q)\); after base change to \(\mathbb Q(r)\), their total rank is at least four. Thus Stoll's strict rank-\(<4\) condition fails generically for this \(T\), and by specialization for all but finitely many rational parameters. See docs/26 §2.30. This is a negative result for one cover, not for the entire covering collection.


**Stoll Case 1 has a positive generic rank result for the \(P_0\)-normalized twist.** For \(T=[D_{01}-D_{23}]\), the degree-four étale algebra is \(\mathbb Q(i)(r)\times\mathbb Q(i)(r)\). Each component elliptic curve has exact function-field rank \(1\), so the full Weil-restriction rank is \(2<4\). The proof decomposes the Legendre curve with \(\lambda=\mu^2\) across the quadratic tower \(\mathbb Q(i)(\mu)\subset\mathbb Q(i)(r)\); its quadratic twist \(2(\mu^2+1)\) has geometric rank \(2\), but only a one-dimensional Galois-invariant subspace over \(\mathbb Q(i)\). Other Selmer cosets give further twists not yet ranked. See docs/26 §2.31 and the reproducible reduction checks in scripts/case1_twist_rank_checks.py. This is a generic function-field result only: it does not bound the rank of every rational specialization \(r=r_0\).


## Auxiliary genus-five route: current status (Dec 8, 2026)

The detailed calculations are in \`docs/26_finite_length_routes.md\`; this section supersedes the older chronological notes that previously followed the verdict.

- The correct rational order-four point satisfies \(2T=T_2\). The reciprocal lift
  \[
  \upsilon(P,z)=(P+T_2,1/z)
  \]
  is valid because \(F(P+T_2)=F(P)^{-1}\). Together with the inversion lift, it yields the \(D_8\times C_2\) symmetry and the explicit five-elliptic decomposition
  \[
  J(C_T)\sim_{\mathbb Q}
  E_A\times E_1\times E_1^{(-1)}\times E_2\times E_2^{(-1)}.
  \]
  The earlier no-\(T_2\)-lift calculation is withdrawn.
- The rational diagonal model, the \(A_{\rm diag}\cong(C_2)^4\) quotient, all ten rational conics, the full kernel \((C_2)^5\), and all 31 normalized nonzero kernel covers are explicit in docs/26 §§2.18–2.29.
- The representative Stoll Case-2 cover has generic Weil-restriction rank at least four and fails the strict rank-\(<4\) condition. The \(P_0\)-normalized Case-1 cover has generic rank two and meets the condition, but the other Selmer cosets remain unranked. Stoll's covering and local-Selmer method is established prior art; the unresolved issue is uniform control of specializations and surviving covering classes.
- **New generic-rank calculation (docs/26 §§2.35–2.36):** the biquadratic cover \(\mathbb Q(r)/\mathbb Q(\kappa)\) and its four twist eigenspaces prove
  \[
  \operatorname{rk}E_j(\mathbb Q(r))
  =\operatorname{rk}E_j^{(-1)}(\mathbb Q(r))=0
  \quad(j=1,2).
  \]
  The remaining elliptic surface \(E_A/\mathbb Q(r)\) has eight \(I_4\)-fibers and two \(I_8\)-fibers. Its Euler number is 48, \(h^{1,1}=40\), and its reducible-fiber root rank is 38; Shioda–Tate forces its geometric Mordell–Weil rank to be zero. Consequently
  \[
  \boxed{\operatorname{rk}J(C_T)(\mathbb Q(r))
=\operatorname{rk}J(C_T)(\mathbb Q(i)(r))=0.}
  \]
  The full geometric rank over \(\overline{\mathbb Q}(r)\) is nevertheless eight, because the four variable elliptic factors each have geometric rank two and nontrivial Galois characters. This is an arithmetic generic-rank-zero result, not geometric rank zero for the whole Jacobian.
- **Boundary:** none of these function-field ranks bounds the ranks of every rational fiber \(J(C_{T,r_0})(\mathbb Q)\). Specialization can add sections. Thus the genus-five Chabauty inequality holds generically over \(\mathbb Q(r)\), but a uniform rational-specialization/Selmer theorem is still missing. The result does not yet exclude any cuboid.


- **Per-fiber alternative to Chabauty (docs/26 §2.37):** over \(\mathbb Q(i)\), \(J(C_T)\sim E_A\times E_1^2\times E_2^2\), so its endomorphism algebra has dimension at least nine. Dem'yanenko–Manin therefore gives effective finiteness of a fixed fiber's \(C_T(\mathbb Q(i))\) whenever \(\operatorname{rk}J(C_T)(\mathbb Q(i))<9\), extending the rank range beyond Chabauty. The condition and the height constant are still fiber-dependent; no uniform cuboid exclusion follows yet. There is also a possible threshold obstruction: if a non-branch cuboid point has non-torsion images on all five rational elliptic factors, then the same decomposition forces rank at least 9 over Q(i), so the rank-<9 criterion would not apply on that fiber. Stoll states this rank contribution only as typical; the torsion exceptions remain to be checked.

- **One-factor torsion exclusion (docs/26 §2.38):** for every rational point in the non-branch locus with \(0<r<1\), its image on \(E_1\) is non-torsion. The proof uses \(v_3(\kappa)>0\), nonsplit multiplicative reduction at 3, \(E_1(\mathbb Q)_{\rm tors}=C_4\times C_2\), and a local obstruction to lifting either order-four point. This proves one factor's rank contribution; because E1 and its -1 twist become isomorphic over Q(i), the E1-isotypic pair contributes at least rank 2 to J(Q(i)). Since the generic Jacobian rank over Q(i)(r) is zero, this forces a specialization rank jump of at least 2. It does not prove the rank-nine lower bound; the other four projections and the cuboid-to-nonbranch dictionary still need auditing.


## Congruent-number configuration and common-twist rigidity (Dec 8, 2026)

A positive configuration on a congruent-number curve is equivalent to a rational perfect cuboid; Asiryan, arXiv:2610.10643v1, attributes the converse to Paulsen–West, Proposition 3.1. The external Lean source TwistRigidity.lean gives an independent elementary descent proof of the twist-triviality step: if at least three of the four sums
\[
A^2+B^2,\quad A^2+C^2,\quad B^2+C^2,\quad A^2+B^2+C^2
\]
have one positive rational squareclass \(k\), and the fourth has squareclass \(1\) or \(k\), then \(k\) is a square. Thus no additional squareclass condition is needed when passing from a positive configuration to a rational cuboid.

A corollary for the master genus-five fiber is that if \(U^2+V^2=W^2\) and the three quantities \(T^2+U^2,T^2+V^2,T^2+W^2\) share one positive squareclass, that class is trivial (docs/26 §2.47). This rules out a nontrivial *common* twist, not three independent twists.

This is a structural equivalence and a useful cleanup of the twist bookkeeping, not a cuboid nonexistence result. The rank-at-least-two theorem and the quarter-free problem remain unchanged. The external TwistRigidity.lean and TwistTwo.lean files contain no sorry/admit/axiom, but the introduction commit's CI was cancelled and later CI did not rebuild the unchanged files; the mathematical descent was audited manually, while the Lean build remains uncertified. Details and the sharpness warning (three face sums alone permit squareclass \(2\)) are in docs/29 §4.


### Fifth-quotient prior-art correction (Dec 8, 2026)

Cipollini's arXiv:2609.14526v1 §3 explicitly uses the fifth quotient \(E_B:y^2=R(R+U^4)(R+V^4)\) on fibers \((80,33)\) and \((94,93)\), proving rank zero by higher \(2\)-isogeny descent and excluding the torsion points. The fifth quotient is therefore already a concrete rank-zero fiber tool. The eight terminal rank-one height/Kummer rows in that paper use other pairs of elliptic quotients; the rank of \(E_B\) on those eight rows is not reported. A rank-zero result there would give direct exclusions; rank one could add a height equation. The fact that the \(E_B\) Kummer coordinates are squares identically on \(C\) does not automatically give a new independent state restriction. See docs/26 §2.48.


### Uniform p-adic height-tail audit (Dec 8, 2026)

The all-order coefficient estimate used by Cipollini's p-adic height sieves remains a load-bearing proof obligation, not an independently verified theorem in this project. Conditional on
\(v_p(c_N)\ge -4-2\lfloor\log_p(N+1)\rfloor\), the rescaled term \(p^3c_N(pz)^N\) has valuation at least \(N-1-2\lfloor\log_p(N+1)\rfloor\ge20\) for \(p\ge11,N\ge23\); the elementary tail arithmetic is sound. Naskręcki–Verzobio's Theorem 1.1 and Lemma 3.3 give exact pointwise local-height/division-polynomial valuation identities, but do not alone imply coefficientwise bounds for a varying analytic family or uniformity over accepted charts. The independent audit target is the (38,29) pair \(E_{UV},E_{UW}\) at \(p=11,13\). See [docs/31](31_uniform_padic_height_tail_audit.md) for the proof obligations and decision rule. The supplied bad-prime \(\Omega\) certificate is a distinct stage and does not certify the good-prime Taylor tail.


### Formal-series criterion for the height tail (Dec 8, 2026)

A sufficient all-order criterion is now isolated in [docs/33](33_formal_series_tail_criterion.md). For \(A(T)\in1+T\mathbb Z_p[[T]]\), the degree-\(N\) coefficient of \(\log A(T)\) has valuation at least \(-\lfloor\log_p N\rfloor\), directly from the logarithm series. A product of two such logarithms therefore has coefficient valuation at least \(-2\lfloor\log_p(N+1)\rfloor\). Consequently, any chart expression built from integral power series and at most two such logarithmic factors, with total fixed prefactor valuation at least \(-4\), satisfies Cipollini's target estimate.

This is a proved formal-series lemma and a concrete normal-form target. It is **not yet** a proof that the actual \((38,29)\) local-height chart expressions have this form. The next task is to extract those exact expressions and verify integrality of their substitutions and prefactors chart by chart. The companion-file derivation remains the decisive input.


### Direct p-adic height coefficient-bound precedent (Dec 8, 2026)

A literature check found a potentially more direct route than expanding the sigma function by hand. Duque-Rosero–Hashimoto–Spelier, *Geometric quadratic Chabauty and p-adic heights*, Proposition 5.2, give a residue-disk coefficient bound for Nekovář-height coordinates:
\[
v_p(a_n)\ge n-1-2\lfloor\log_p n\rfloor+v,
\]
with an explicit geometry/filtration-dependent constant (v). Under a parameter scaling (T=p\nu), this becomes a bound of the same logarithmic-denominator shape as the Cipollini tail estimate. The constant is not universal, and the theorem's hypotheses concern their geometric quadratic Chabauty construction; applicability to Cipollini's elliptic quotient height differences is not established. The next comparison is to identify whether the companion's \(\rho(T)\) is a Nekovář-height coordinate (or a controlled combination), track the exact parameter scaling, and calculate its constant. See [docs/33](33_formal_series_tail_criterion.md).


### Elliptic sigma-function route to the height tail (Dec 8, 2026)

The actual equation (9) in Cipollini's paper is a difference of two elliptic local \(p\)-adic heights plus/minus two squared elliptic logarithms. Bianchi's *Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture* gives the local identities
\[
\lambda_p(P)=-2\log_p(\sigma_p(P)),\qquad
\lambda_p([m]P)=m^2\lambda_p(P)-2\log_p(f_m(P)).
\]
On a residue disk whose reduced point has order \(m\) prime to \(p\), the quotient \(\sigma_p([m]P)/f_m(P)\) is an analytic unit after cancellation of the common simple zero divisor. Thus the local height is a fixed \(p\)-adic unit times the logarithm of an integral unit, provided the integral-model/chart hypotheses are checked. This is a direct local normal form for the two height summands in \(\rho\).

For (38,29), \(U=603,V=2204,W=2285\). Direct finite-field counts give
\[
\#E_{UV}(\mathbb F_{11})=8,\quad \#E_{UW}(\mathbb F_{11})=16,\quad
\#E_{UV}(\mathbb F_{13})=\#E_{UW}(\mathbb F_{13})=16.
\]
All four curves have good ordinary reduction and their group orders are prime to the sieve prime. A stronger exact enumeration of the genus-five fiber gives the finite-disk order distributions: at \(p=11\), all eight affine \(\mathbb F_p\)-points induce order \(2\) on both quotients; at \(p=13\), the eight-plus-eight \(UV\) points have orders \(2,4\), while all sixteen \(UW\) points have order \(2\). Thus every finite disk has an explicitly checked prime-to-\(p\) multiplication index. The eight infinity points are treated by a separate sigma-ratio cancellation. The pure-Python check is in [scripts/check_38_29_quotient_reductions.py](../scripts/check_38_29_quotient_reductions.py).

At infinity, both quotient points tend to \(O\), but their local parameters satisfy \(t_{ij}=-z/(s_i(z)s_j(z))\) for \(z=1/T\) and \(s_i(0)=\pm1\). The ratio of the two sigma functions is therefore an analytic unit, so the difference of local heights has a plausible logarithm-of-a-unit expression there as well.

This gives a much more specific route than the generic formal-series criterion. It is not yet the tail proof: the exact \(\alpha_B,\alpha_C\) valuations (required to be at least \(-4\) after normalization), every finite/branch chart substitution, and the infinity signs still need certification. Full details and the conditional coefficient budget are in [docs/34](34_elliptic_sigma_local_height_tail.md). The geometric quadratic Chabauty coefficient-bound precedent in [docs/33](33_formal_series_tail_criterion.md) remains useful background, but the elliptic sigma route now better matches the actual equation.


### Exact Bianchi residue-disk formula located (Dec 8, 2026)

A full-text check of Bianchi's *Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture* found the precise identity: §4.1, equation (11), writes the whole local height on a residue disk as
\[
\lambda_p(Q)=-\frac{2}{m^2}\log_p\left(
\frac{\sigma_p^{(\gamma)}(mQ)}{f_m(Q)}
\right),
\]
where \(m\) is prime to \(p\) and kills the reduction of \(Q\). The sigma and division-polynomial zeros match simply, so the quotient extends across the disk. Footnote 7 explicitly permits \(m=\operatorname{ord}(\overline Q)\). At good ordinary primes this is the Mazur–Tate sigma function for the unit-root splitting.

This precisely supports the local-height part of Cipollini's \(\rho\)-series. Combined with the exact \((38,29)\) disk-order enumeration, it establishes the prime-to-\(p\) multiplication hypothesis on every finite disk: \(m=2\) at 11, and \(m=2,4\) at 13. It does not settle the coefficient bound by itself: the cancelled quotient must be shown integral in the chosen minimal model/differential normalization, and the global rank-one scalars \(\alpha_{UV},\alpha_{UW}\) must satisfy the sufficient valuation bound \(v_p(\alpha_i)\ge-4\). The infinity disks require the separate sigma-ratio argument in docs/34. See docs/02, docs/31, and docs/34.


The remaining scalar check is genuinely arithmetic, not just a formal normalization exercise. Since \(\alpha_i=h_p(G_i)/\log_p(G_i)^2\), rank one and integrality of numerator/denominator do not by themselves imply \(v_p(\alpha_i)\ge-4\): the actual generator's logarithm may have extra \(p\)-divisibility. The package's exact rank-one generators and height/logarithm normalizations are needed to certify the valuation. The finite residue-disk orders and branch pullbacks are now checked; see docs/34 §5–7.


### Conditional all-order coefficient proof completed (Dec 8, 2026)

The local-height tail argument is now reduced to explicit all-order lemmas in [docs/34 §8](34_elliptic_sigma_local_height_tail.md). For an integral formal logarithm composed with \(u(s)\in p\mathbb Z_p+s\mathbb Z_p[[s]]\), the degree-\(N\) coefficient loses at most \(\lfloor\log_p(N+1)\rfloor\) powers of \(p\). The logarithm of an integral analytic unit loses at most \(\lfloor\log_p N\rfloor\). Hence the two squared elliptic logarithms and two local-height sigma quotients imply Cipollini's stated tail bound, conditional on integral-unit normalization and \(v_p(\alpha_i)\ge-4\). The infinity chart has the same bound because the ratio of the two sigma functions is an integral unit.

This is a genuine all-order derivation conditional on the remaining exact arithmetic inputs, not a check through a finite degree. The remaining load-bearing work is to certify the package's exact \(\alpha_{UV},\alpha_{UW}\) valuations and match the invariant differentials/height normalizations. The finite-disk reduction orders and branch pullbacks are already checked for (38,29) at 11 and 13.


The finite support is even smaller than the point counts alone suggest: at \(p=11\), every affine residue point has \(T=0\); at \(p=13\), the only affine \(T\)-coordinates are \(0,\pm2\), with the latter exactly the two \(W\)-branch values. Thus the finite residue disks to check are eight \(T=0\) disks at 11, and eight \(T=0\) plus eight \(W\)-branch points at 13. No generic finite \(T\)-disk occurs. The checker asserts this support explicitly.


The local chart geometry has now been made explicit in docs/34: at \(T=0\), use \(T\) and the three binomial square-root expansions; at the two \(p=13\) \(W\)-branch disks, use \(s=y_W\), with \(P_{UV}\) ramified of order 2 and \(P_{UW}\) unramified; at infinity, use \(z=1/T\). The formal-log coefficient argument also explicitly handles the nonzero constant term on a finite disk: it lies in \(p\mathbb Z_p\), so the same squared-log bound follows. The finite/branch coefficient proof is therefore reduced to the exact scalar and normalization checks, not further chart discovery.


### Height-normalization reconciliation (Dec 8, 2026)

The apparent \(2p\) normalization mismatch between Harvey's computational height and Bianchi's quadratic-Chabauty height is now explicit (docs/34 §9). Bianchi defines \(h_p=(-2p)h_p^{\mathrm{MST06}}\), and in the ordinary case her local sigma height is \(\lambda_p=-2\log_p\sigma_p\); her residue-disk formula has the same factor \(-2/m^2\). Harvey's height is \(2p\) times [MST06], with a sign-convention difference. Therefore the factor \(p\) must be applied consistently to both global \(h_p(G)\) and local \(\lambda_p\); it is not an extra coefficient loss if Cipollini's equation (9) follows Bianchi throughout. Cipollini cites Bianchi and explicitly identifies the mechanism with quadratic Chabauty, so that is the natural reading. Still to verify from the companion code: the actual routine/normalization used to compute each \(h_p(G_i)\), and consistency with the sigma local-height term. If the scalar comes from Harvey/Sage convention while the local term is Bianchi-normalized, \(\alpha_i\) shifts by one \(p\)-adic valuation. This is now a focused code/metadata check, not an open-ended normalization question.


### Correction: Bianchi versus Harvey normalization (Dec 8, 2026)

The previous status note suggested that mixing Harvey's computational height with Bianchi's height could shift \(v_p(\alpha_i)\) by one. That specific claim is withdrawn. Bianchi defines \(h_p=-2p\,h_p^{\rm MST06}\), while Harvey states his height is \(+2p\,h_p^{\rm MST06}\). The factor \(p\) is present in both; the difference is a sign, which does not change valuations. Harvey's formal-subgroup formula \(h_p(P)=2\log_p(\sigma_p(P)/d(P))\) is consistent with this comparison. Thus this published-convention switch alone does not cost one \(p\)-adic digit. The exact Sage/companion routine, invariant differential, and local/global sign matching still need checking, but the decisive unresolved inputs remain the actual generator heights and logarithms. The corrected analysis is in [docs/34 §9](34_elliptic_sigma_local_height_tail.md).


A Sage source-code check strengthens the convention match: the implementation of padic_height_via_multiply returns \(-2\log_p(\text{sigma-value})/n^2\), with the source comment explicitly saying the minus sign was chosen to match the \(p\)-adic BSD normalization. This is consistent with Bianchi's local sigma sign/factor. The accessible source is Sage 10.10 and the API documentation spans 9.4/10.8; the package reports 10.9, and its actual call site is still hidden in the archive. Thus the convention appears compatible if that Sage routine is used, but we have not established that it is the routine used. See docs/34 §9.


## 2026-12-10 cross-branch correction: exact \(c_1\) atom formula

The historical support statement above is sharpened by M-95. With \(e=\gcd(B,C)\), \(q_A=\gcd(A,G)=\gcd(A,D)\), and \(s=(B+iC)/(D-A)\), the exact rational squareclass is
\[
[s]=
\begin{cases}
[2eq_A],&v_2(B)<v_2(C),\\
[eq_A],&v_2(C)<v_2(B).
\end{cases}
\]
Thus \(c_1=[s]\) is the physical opposite-edge class \(Z=[eq_A]\), with a factor of 2 determined by the parity orientation of the primitive triangle \((B/e,C/e,G/e)\). The derivation is in [LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md](../LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md). It identifies only \(c_1\), not \(c_2,c_3\), and does not identify the genus-17 twist-cover Selmer set with the newer genus-five Kummer system.
