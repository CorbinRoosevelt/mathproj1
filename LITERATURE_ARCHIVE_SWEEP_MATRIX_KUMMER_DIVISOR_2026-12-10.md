# Literature archive sweep: matrix, Kummer, Gaussian, divisor, and surface connections

**Date:** 2026-12-10  
**Purpose:** follow the repository's own vocabulary into primary-source and archive searches; record what was actually read, what is only an abstract-level lead, and where a cross-program connection is justified. This is a literature map, not a proof of perfect-cuboid nonexistence.

## 1. Search map

The search terms were drawn from current repository concepts rather than only the phrase "perfect cuboid":

- six gcd atoms, opposite-edge square classes, K4 incidence/cut matrices;
- all-odd rank-two Kummer-T branch, half-angle torsion indices, signed sum/difference factors;
- genus-five curve, four split elliptic quotients, correlated halves, Kummer parity;
- master tuple, E1, exponent-one blocker, Gaussian split-prime asymmetry;
- product-only/common-odd-leg divisor coordinates and 2-adic valuation branches;
- Sharipov degree-12 polynomial, Q_2 Newton polygon, Q_2(i)-norm obstruction;
- Picard modular/ball quotient, theta parametrization, curves on the cuboid surface.

Searches covered arXiv, Hexagon, Zenodo/aiXiv, arXivorg.ru, and author/project pages. The sources below are separated by evidence level.

## 2. Peschmann: E1 and Gaussian anatomy — primary text read

**René Peschmann, "Exponent-one blockers and a Mordell-Weil construction of Euler bricks", arXiv:2605.00573.** The arXiv HTML was read through the master-tuple setup, quartic fibration, blocker conjecture, Gaussian factorization, canonical gcd decomposition, and the Mordell-Weil generation method (§§2–5, especially §§4.1–4.6).

The paper states the universal exponent-one blocker as Conjecture 4.1, not a theorem. Its finite verification covers 151,575 fully factored Master-Hits; the basis-form blocker is checked on a further 506 partially factored records. The universal implication chain is:
E1: xi^2+eta^2 is nonsquare => some odd-exponent split-prime blocker => the space-diagonal norm is nonsquare.
The paper explicitly supplies counterexamples to the "largest outside-parameter prime" strengthening (3 examples) and to the "smallest outside-parameter blocker has exponent one" strengthening (242 examples). Do not reintroduce either false strengthening.

### Exact repository overlap

Peschmann's Lemma 4.13 sets
\[
g_0=\gcd(W_1U_2,U_1V_2),\quad
\xi=W_1U_2/g_0,\quad \eta=U_1V_2/g_0
\]
and proves \(f_1=g_0^2(\xi^2+\eta^2)\), \(\gcd(\xi,\eta)=1\).

Repository claim M-04 sharpens this exact normalization:
\[
g_0=\delta c,\quad
\delta=\gcd(U_1,U_2),\quad c=\gcd(W_1,V_2),\quad \gcd(\delta,c)=1.
\]
Thus the repository result is a refinement of Peschmann's canonical gcd, not an independent decomposition. Its two coprime factors isolate two different cross-pairings of the Euclid data. This should be treated as a direct source-to-claim correspondence.

The paper's Proposition 4.10 also states the basic odd-prime valuation dichotomy for \(f_1=X^2+Y^2\): if \(v_p(X)\ne v_p(Y)\), then \(v_p(f_1)=2\min(v_p(X),v_p(Y))\); if equal, cancellation may raise the valuation. This is structurally analogous to the valuation-pair lemma used in M-32, but it is a different sum-of-squares identity. The shared lesson is that equal-valuation summands require an explicit cancellation analysis; one cannot infer the sign or exact valuation from support alone.

### Useful next crosslink, not yet a theorem

Peschmann's blocker prime is required to be coprime to the 23 distinct canonical parameter values (29 listed expressions with six repetitions). M-32 concerns odd primes dividing the squarefree physical invariant \(N=\operatorname{sf}(ABCD/2)\). These are not the same prime set. A future bridge would have to show when a physical-support prime can or cannot be a generic E1 blocker, and translate M-32's signed \(t_i\)-valuation into Gaussian valuations of
\[
\zeta=W_1U_2+iU_1V_2.
\]
No such identification is proved here. The exact M-04 factorization is the appropriate starting point, not an assumed bijection.

The paper also identifies a second Gaussian pair of gcds
\(\gcd(am+bn,an+bm)\) and \(\gcd(am-bn,an-bm)\), proves their prime supports disjoint, and observes that a substantial portion of exponent-two factors is not visible in the three recorded gcds. This suggests extending the repository's gcd-factor incidence matrix by a Gaussian two-channel layer, while keeping the empirically observed "invisible" square factors as a separate residual class.

## 3. Cipollini: genus-five four-quotient Kummer method

**Ricky Cipollini, arXiv:2609.14526.** The archive search reconfirmed the central genus-five curve
\[
C_{U,V,W}:\quad y_U^2=T^2+U^2,\quad y_V^2=T^2+V^2,\quad y_W^2=T^2+W^2,
\]
its four split elliptic quotients, and correlated halves. The repository already has the exact master-tuple coordinate map and the M-25 prime-support translation into \(U_1U/g,V_1U/g,U_1V/g\).

The result is bounded: together with Peschmann's 1,072 fibers, Cipollini claims elimination of the remaining 968 fibers for \(m\le100\), covering 2,040 admissible fibers. It is not a global nonexistence theorem. The companion package's all-order p-adic height-tail derivation remains a specific independent-audit item in the source registry.

The new M-32 magnitude table complements, but does not replace, the four-quotient Kummer data: M-32 supplies a physical support and an absolute torsion valuation; M-28–M-31 supply the sum-K4 edge and the two quotient faces on which the local Kummer vector is nontrivial. The missing sign/factor choice is exactly where a Gaussian signed-factor bridge may eventually enter.

## 4. Sato: curves of genus at most one on the cuboid surface

**Shuma Sato, "Curves of Genus at Most One on the Perfect Cuboid Surface", Hexagon 2612.00964v1.** The full accessible PDF text was checked. Theorem 2 lists **92** irreducible curves of geometric genus at most one on the singular surface \(\\bar S\): 32 conics, 12 genus-one curves in \(b_k=0\), and 48 genus-one curves in \(a_j=\\pm a_k\) or \(a_j=\\pm ic\). Thus the genus-one count is \(12+48=60\), and \(32+60=92\). Adding the 48 exceptional curves on the resolution \(S\) gives the 140 curves in \(\\mathcal G\). **There is no count inconsistency**; the previous version of this note confused the 92 curves on \(\\bar S\) with the 140 on \(S\). The PDF does contain a bibliography.

The manuscript identifies a level-4 congruence subgroup of index 1536 in a Picard modular group and uses a ball-quotient/branch-line/Gauss–Bonnet argument. It derives only a **Bombieri–Lang-conditional** finiteness statement for perfect cuboids up to scaling.

Evidence cautions: the Hexagon record labels the text "primarily AI-generated" and says no parts have been understood by a human; it is not peer-reviewed and the proof has not been independently audited. Keep it unverified, as a research lead rather than an adopted theorem. See LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md for the detailed correction and its comparison with Stoll–Testa.

Connection to the repository: this is the global projective cuboid surface/ball-quotient track, related to the existing theta-function, Picard/K3, and Stoll–Testa notes. It is not the same object as Cipollini's genus-five master-tuple fibre. The two geometries should not be identified merely because both are associated with perfect cuboids. The conditional finiteness claim is also logically distinct from Asiryan's unconditional finiteness for each fixed squarefree invariant \(N\): fixed-\(N\) finiteness plus zero density does not imply finiteness of the union over all \(N\).

## 5. Solovyov: common-odd-leg divisor coordinates and 2-adic branches

**V. G. Solovyov, archive AX-136694 (arXivorg.ru, 2026-11-17; not an arXiv paper).** The archive's extracted full text was read. It chooses an odd edge \(h\) as a common leg in three Pythagorean triangles and writes the other legs/hypotenuses using odd divisors \(f_i\mid h^2\):
\[
X_i=(h^2-f_i^2)/(2f_i),\qquad Z_i=(h^2+f_i^2)/(2f_i).
\]
It then orders three such divisors and derives a single equation for the remaining Pythagorean relation. The note reports \(f_1>1\), \(f_2/f_1<\sqrt2\), exclusion of a geometric progression \(f_2^2=f_1f_3\), and a 2-adic parity condition on two difference factors. Its two remaining branches are the asymmetric cases with a factor 2 in one of \(a_2^2-a_1^2\), \(a_3^2-a_1^2\); it also highlights common odd prime divisors among the three radicand factors.

The repository's existing source audit identifies two proof gaps in the manuscript: its claim that the quadratic denominator is always negative is not justified and is false for some ordered triples \(f_1<f_2<f_3\); and its asserted fixed-curve reduction to \(Y^2=X^3-X\) does not follow from the displayed variables (the resulting coefficient is variable, \(Y^2=X^3-u^2X\)). The archive explicitly disclaims peer review. Therefore the divisor parametrization is useful as a coordinate viewpoint, but the claimed exclusions are not imported into the claim ledger as proved results.

Connection target: compare the three common-odd-leg divisors \(f_i\) to products of the six physical gcd atoms and product-only coordinates. The relevant question is whether the three \(f_i\) can be expressed as products of atom subsets or master-tuple gcd factors. No such exact map has yet been derived. Its 2-adic "one factor has the extra 2" phenomenon is a useful comparison point for the repository's two-adic normalization notes, but is not the same local statement as M-32, which is for odd \(p\mid N\).

## 6. Asiryan: Sharipov polynomial factorization, rank, and square-class finiteness

### Degree-12 factorization

**Valery Asiryan, arXiv:2611.10012.** The archive search confirms a uniform normal form for complete rational factorization of the even degree-12 third Sharipov polynomial. The proof uses \(\mathbb Q_2\) Newton polygons, Hensel lifting, and a norm obstruction from \(\mathbb Q_2(i)\), together with a real-root count. It excludes 54 of 76 nontrivial degree partitions; 22 remain as necessary possibilities. It does not prove full irreducibility, nor does it exclude rational roots in general. This is an external partial theorem relevant to the repository's Sharipov-polynomial track. The shared \(\mathbb Q_2(i)\) language with Gaussian/E1 work is methodological, not yet a common obstruction.

### Rank condition

**Valery Asiryan, arXiv:2610.10643.** The abstract reports an unconditional proof that the three cuboid points generate a subgroup of rank at least two, correcting a parity gap in the Paulsen–West rank-one argument by a Riemann–Roch positivity lemma and Ingram primitive-divisor theorem. The repository already records the result and its precise scope: generated rank at least two, not ambient rank exactly two. Thus the repository's rank-two Kummer analysis applies only when the generated subgroup has rank exactly two; it is a refinement on that stratum, not a contradiction or replacement.

### Fixed squarefree invariant

**Valery Asiryan, arXiv:2609.38650.** The paper claims unconditional finiteness \(M(N)\le C^{1+r_N}\) for each fixed positive squarefree invariant \(N\), plus weighted zero density of every fixed positive moment \(M(N)^q\). It does not prove total finiteness across all \(N\), and does not prove nonexistence. The method works on the compatibility surface in \(E_N^3\), using exclusion of positive-dimensional real abelian cosets and quantitative Mordell–Lang. This is distinct from the local six-atom/Kummer route and should be recorded as a global counting result, not folded into a local prime-support argument.

## 7. Yi Yu: prime-cofactor bound — abstract-level lead only

**Yi Yu, "A Prime-Cofactor Bound on Edges", Zenodo 24702719 / aiXiv 2612.00398.** The accessible record states that for a primitive perfect cuboid edge \(a\), with \(R=a\) if \(a\) is odd and \(R=a/2\) otherwise, every factorization \(R=p^k m\), \(p\nmid m\), satisfies \(p\le m^2\). It gives the corollary excluding an edge of the form \(4p^k\) for \(p\ge5\). The record explicitly describes the manuscript as AI-assisted, not human peer-reviewed, and not formalized in Lean. The primary PDF/proof was not independently audited in this sweep, so this is not imported as a theorem.

Potential translation if independently verified: for a fixed physical edge, its prime valuation is the sum of valuations of the incident gcd atoms (e.g. \(A=u\,v\,q_A\) in the primitive six-atom factorization). A prime-power/cofactor inequality could therefore become a weighted constraint on one column of the physical atom matrix. This is only a proposed translation; the paper's \(R\) must not be confused with the repository's squarefree invariant \(N=\operatorname{sf}(ABCD/2)\).

## 8. New cross-program questions

1. **Gaussian two-channel augmentation.** Add the two disjoint Gaussian gcds from Peschmann's Proposition 4.21 to the existing master-tuple gcd factorization. Determine which of their prime supports overlap \(\delta=\gcd(U_1,U_2)\), \(c=\gcd(W_1,V_2)\), or the three physical opposite-edge gcds, and isolate the residual exponent-two primes invisible to those gcds.
2. **Signed torsion/Gaussian bridge.** For a prime in an M-32 physical support stratum, determine whether the sign of \(v_p(t_i)\) is encoded by the Gaussian valuation difference \(v_\pi(\zeta)-v_{\bar\pi}(\zeta)\), or whether a further independent square-class coordinate is required. First establish a formula; do not infer a bijection from equal counts.
3. **Divisor-to-atom map.** Derive the exact map, if any, from Solovyov's common-odd-leg divisors \(f_i\) to products of the six physical gcd atoms. Check it on the canonical Euler brick and on symbolic gcd decompositions before asserting equivalence.
4. **2-adic versus odd-prime local layers.** Compare the common-odd-leg factor-of-2 split, the Sharipov \(\mathbb Q_2(i)\)-norm obstruction, and the repository's odd-prime M-28–M-32 support map. They are distinct local layers; a combined local-global matrix should have separate rows for \(p=2\), odd physical support, and Gaussian split-prime asymmetry.
5. **Surface/fibre separation.** Find a rational map or incidence correspondence, if one exists, between the global cuboid surface \(\bar S\), the genus-five master-tuple fibre, and the four elliptic quotients. Until then, keep their genus and dimension labels separate.

## 9. Source and evidence discipline

- Peschmann E1: conjecture plus finite verification; primary text read.
- Cipollini fibers: bounded theorem claim; abstract/available archive review read; p-adic tail proof still needs independent package audit.
- Sato surface curves: unverified AI-generated manuscript; count discrepancy unresolved.
- Solovyov divisor reduction: archive manuscript; useful coordinates, but two proof gaps recorded.
- Asiryan degree-12 factorization: partial external theorem; 22 patterns remain.
- Asiryan rank/finiteness: external theorem reports with distinct scopes.
- Yi Yu prime-cofactor bound: abstract-level AI-assisted lead; primary proof not audited.

No item in this sweep establishes global nonexistence of perfect cuboids.


## 10. Beauville / X(8) / Gaussian character literature crosswalk

The new repository keywords Beauville, X(8), theta functions, Gaussian twist classes, and derived-triangle gcd lead to a coherent global-surface literature cluster:

- **Stoll–Testa, “Curves on the surface of cuboids” (Math. Comp. 2026; DOI 10.1090/mcom/4238).** The accepted primary manuscript was read. Section 4 gives the genus-five modular curve
  \[
  X(8):\quad u^2=2xy,\quad v^2=x^2-y^2,\quad w^2=x^2+y^2,
  \]
  and the quotient \((X(8)\times X(8))/G_0\cong\\bar S\) over \(\\mathbb Q(i)\), with diagonal \(G_0\cong(\\mathbb Z/2)^3\) sign action. This is a global surface construction, not Cipollini's genus-five fibre.
- **Freitag–Salvati Manni, “Parametrization of the box variety by theta functions” (Michigan Math. J. 2016; arXiv:1303.6495).** Primary text read. Theta constants give the box variety as a modular quotient of two level-eight modular curves by a diagonal level-four subgroup; the parametrization is over \(\\mathbb Q(i)\). They also describe a Kummer quotient and the level-4/8 moduli problem.
- **Beauville, “A tale of two surfaces” (arXiv:1303.1910).** Primary text read. The surface with \(q=4,p_g=7\) mapping 2-to-1 to the cuboid surface is \((C\\times C')/(\\mathbb Z/2)^2\), with two genus-five curves and a free even-sign action; the curves are étale \((\\mathbb Z/2)^2\)-covers of genus-two curves controlled by Lagrangian 2-torsion. In the cuboid example the genus-five curve is the same modular \(X(8)\) model.
- **yachi Lean source, commit fa9f1abf44db835b54667120a3c545a7eb2c30e7.** The BeauvilleLambda, BeauvilleCharacters, CongruentCharacters, QuarterCharacters, and OctahedralJ source files were read; the Lake build was not reproduced. The three modular twist classes are represented by \(2\\xi\), \(\\xi^2-1\), and \(\\xi^2+1\), with \(\\xi=(a+g)/(b-ic)\). Their pairwise products are the twists of three \(j=1728\) elliptic factors. The three derived-triangle gcds are exactly \(uvq_Bq_C\), \(veq_Aq_C\), and \(ueq_Aq_B\), hence give a rank-two \(\\mathbb F_2\) character projection of the six physical atoms.
- **Bruin–Thomas–Várilly-Alvarado (2022), arXiv:1912.08908.** Primary text read. Rational curves outside the known conics must pass through at least seven nodes; genus-one curves through at least two.
- **García-Fritz–Urzúa (2020), arXiv:1804.07671.** Its cuboid-surface low-genus bounds were checked against the cited primary literature. This is an earlier symmetric-differential/Vojta geometric filter; Stoll–Testa later improve the genus-one intersection bound.
- **Ramsden–Sharipov (2013), arXiv:1303.0765.** Full 37-page primary text read. It studies two parameter-dependent Mordell-curve families and 2-/3-descent. Its parameter N0 is not the repository's squarefree N, and no exact map to the current master-tuple or six-atom coordinates is known.

Full formula-level comparison, the six-atom matrix, model distinctions, source-quality boundaries, and next pullback questions are recorded in LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md.



## 11. Picard modular tower and computational companion

The bibliography chain from Sato's manuscript has now been followed to the primary sources:

- **Uludağ (2004), “Covering Relations Between Ball-Quotient Orbifolds,” Math. Ann. 328, 503–523, arXiv:math/0304412.** The primary manuscript is read. It constructs towers of ball-quotient orbifolds on P² and K3 surfaces. The four-line/three-diagonal orbifold later used for the cuboid surface is part of this covering tower.
- **Holzapfel–Petkova (2013), “An Octahedral Galois-Reflection Tower of Picard Modular Congruence Subgroups,” Progress in Mathematics 304, 377–401.** The primary PDF is read. For the Gaussian Picard group they prove Γ/Γ(2) ≅ Z/2 × S4 and identify the central Z/2 preimage Γ'=⟨Γ(2),σ0⟩ as the index-24 Uludağ surface group. They describe its degree-four cover of the Apollonius orbifold and the Kummer model from E×E with E=C/Z[i].
- **Bakker–Tsimerman (2018), “The Kodaira dimension of complex hyperbolic manifolds with cusps,” Compositio Math. 154, 549–564.** Primary PDF read. General cusp-volume and divisor-positivity results; methodological analogue cited by Sato, not a direct theorem on the dimension-two cuboid surface.
- **Kani (2014), “Perfect Cuboids and the Box Variety.”** One-page conference abstract read; a pointer to the geometric literature, not a technical theorem source.
- **aomussi/perfect-cuboid-curves, tag v1.0.0.** The computational companion README and scripts were source-inspected. They reproduce the appendix calculations using Python's standard library, but were not executed in this repository. The finite Appendix A.5 sweep has bounded Gaussian coordinates, a coset-index cap, and a key that is not a full symmetry normal form; the paper explicitly says these computations are consistency checks and are not used in the proofs.

****Exact subgroup bridge.** Sato's index-24 subgroup ΓP=π2^{-1}(Z(G2)) is the same subgroup as Holzapfel–Petkova's Γ'. Sato's level-four subgroup Λ has ΓP/Λ ≅ (Z/2)^6, the sign deck group of the cuboid surface. The full quotient Γ1/Λ has the exact extension 1→(Z/2)^6→Γ1/Λ→S4→1 and order 1536, matching Stoll–Testa's full automorphism group extension. The full level-four uniformization and genus≤1 classification remain Sato's unverified manuscript claims; the independently established Stoll–Testa automorphism group is a strong consistency check, not a proof of Sato's ball quotient theorem.

**Important conflicting prior claim.** Holzapfel's 2004 paper, Section 7, states that Γ/Γ(2) is the binary octahedral group 2O. This is incompatible with the later Holzapfel–Petkova 2013 and Sato 2026 computation Γ/Γ(2)≅Z/2×S4: both groups have order 48 but differ in involution count (one versus 19). Sato explicitly flags the 2004 description as incompatible with his lattice. The 2013 H–P quotient and Sato's computed element-order distribution agree; exact reduction-kernel conventions should still be compared. See SRC-HOLZAPFEL04 and the detailed crosswalk.

**Independent numerical foundations.** Kobayashi–Nakamura–Sakai (1989), full note read, supplies the log-canonical orbifold Miyaoka–Yau inequality whose equality characterizes finite-volume complex 2-ball quotients. Stover (2011), full paper read, gives orbifold Euler–Poincaré characteristic 1/32 for the standard Gaussian Picard lattice. The explicit integral change-of-basis matrix P in the detailed crosswalk identifies Stover's Hermitian form with Sato's; 1536·(1/32)=48 matches Sato's reported orbifold Euler number. This conditional volume check is M-33 and does not verify Sato's index or uniformization.


See LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md for the detailed group comparison and the proposed six-dimensional sign-character / gcd-atom divisor map.


## M-41 Gaussian signed-channel crosslink (2026-12-10)

The q_A torsion sign rho_1 is now identified with Peschmann's Gaussian gcd bundle: rho_1=+1 iff p divides G_-=gcd(am-bn,an-bm)=d_{++}d_{--}, and rho_1=-1 iff p divides G_+=gcd(am+bn,an+bm)=d_{+-}d_{-+}. Peschmann 2604.28072 Theorem 2.1 already gives the disjoint product g_+g_-=g; M-41 resolves the four signed subchannels and links them to M-38. Since G_±²|f1, q_A primes have f1 valuation at least two and cannot be generic exponent-one blockers. See GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md.

## Third-wave literature synthesis: Gaussian common hypotenuses and 2-adic orbit gates

A further primary-text pass is recorded in THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md. It reads Wongpradit–Sangwisut (2023) through the free-abelian Gaussian PPT theorem and Lemma 10, rechecks Korec 1992's three simultaneous body-triangle Gaussian allocations, and reads the AMRAL 2026 common-hypotenuse search, (p^2q) orbit analysis, and fixed-slice genus-two Chabauty papers. The central synthesis is a proposed six-triangle Gaussian generator matrix, together with a distinct 2-adic valuation block. The (p^2q) frontier still has 22 open orbits; no new nonexistence claim follows.

## Explicit genus-five two-cover descent method

Daniel R. Hast, arXiv:2009.10313v4 (2022), was read through its twisted Kummer surfaces, genus-five quotient, explicit divisor pullback, genus-one maps, Jacobian isogeny, and rational-point computation. Theorem 4.4 identifies the genus-five Jacobian up to isogeny with a restriction of scalars of an elliptic Jacobian over a degree-five étale algebra. The paper is not about cuboids; its genus-five curves differ from both Cipollini's master-fibre curve and the Stoll–Testa modular curve. The useful transfer is its explicit Cassels squareclass/divisor method. See GENUS_FIVE_TWO_COVER_DESCENT_LITERATURE_CROSSLINK_2026-12-10.md.
