# Literature sweep: perfect cuboids, elliptic curves, Gaussian arithmetic, and computational reductions

**Date:** 2026-12-09  
**Branch:** \`research/internet-update-2026-12-09\`  
**Purpose:** a literature-first map of methods and leads that could plausibly expose a new obstruction. This is not a claim that every listed preprint is correct or peer reviewed.



## Targeted prior-art update: global K4 star-divisor identity (2026-12-10)
A focused search of the prime-divisibility and modular-constraint literature found close ingredients but no exact match for `gcd(N_odd,L_XY)=N_XN_Y` across all six normalized matching-triangle legs. Roberts (2010) was read in full (mod-7/19 edge divisibility; 1 mod 4 prime factors of the space diagonal); Plick (2017) was read in full (mod-125 argument and a 5^4 product budget across seven standard segment lengths). Their results are important prior art for global divisibility restrictions, but use the standard edge/face/body-diagonal coordinates and do not state the unique p-adic leader-vertex K4 partition. van Luijk's thesis was previously reviewed geometrically; no exact match is identified in the notes. Paulsen–West's abstract was checked but its full PDF was inaccessible in this pass. Detailed comparison and novelty boundary: `LITERATURE_PRIOR_ART_GLOBAL_STAR_DIVISOR_2026-12-10.md`. No novelty certification is claimed.


## Executive assessment

The literature points to five serious mathematical interfaces, not one isolated trick:

1. **The master-tuple E1 interface** is still the cleanest direct global target. A hypothetical perfect cuboid is reduced to a Master-Hit, and the remaining condition is that a coprime explicit pair \((\xi,\eta)\) must not be Pythagorean. E1 remains conjectural.
2. **The congruent-number configuration interface** turns a cuboid into three positive points on \(E_N:y^2=x^3-N^2x\), with rank at least two. Asiryan proves fixed-\(N\) finiteness without assuming rank two; yachi formalizes a rank-one Kummer/quarter-triangle reduction. Rank two and rank three remain.
3. **The Gaussian norm interface** appears independently in Peschmann's \(f_1=N(\zeta)\), the product-only normal form, and Weilun Da's criterion involving \(N(t),N(t^2-1),N(t^2+1)\). These should be cross-walked, not pursued as separate unrelated formulations.
4. **The local factorization interface** is developed by Sharipov and Asiryan. The third degree-12 polynomial now has a strong \(2\)-adic factorization normal form: 54 of 76 nontrivial factor-degree patterns are excluded, 22 remain. This is a necessary-condition route, not a full cuboid exclusion.
5. **Fixed-fiber arithmetic geometry** has become quite sophisticated: genus-3/5 covers, elliptic quotients, 2-descent, Mordell–Weil sieves, local heights, Chabauty and quadratic Chabauty. It is effective on selected fibers but does not by itself control the free parameter uniformly.

The strongest next step is not to open a sixth parametrization. It is to build a common arithmetic dictionary between (i) E1's primitive Gaussian pair, (ii) the product-only \(h,r,s,t\) normal form, (iii) the master-tuple gcd/support factors, and (iv) the congruent-curve Kummer classes. That is where independent constraints may collide.

## 1. High-value sources and what they contribute

### 1.1 Peschmann: complete master-tuple reduction and E1

- René Peschmann, [Quartic reductions and elliptic obstructions for perfect Euler bricks](https://arxiv.org/abs/2604.09328), arXiv:2604.09328.
- René Peschmann, [A torsion-intersection proof on 1,072 explicit master-tuple fibers](https://arxiv.org/abs/2604.28072), arXiv:2604.28072.
- René Peschmann, [Exponent-one blockers and a Mordell–Weil construction of Euler bricks](https://arxiv.org/abs/2605.00573), arXiv:2605.00573.

The first paper reduces the simultaneous square conditions to the genus-three curve
\[
C_A:\quad w^2=\lambda^8+A\lambda^4+1
\]
with three elliptic quotients from a Klein-four action, Kani–Rosen Jacobian decomposition, Kummer characters and explicit 2-descent.

The second paper's structural theorem identifies every primitive Euler brick with a unique standard master tuple (up to its stated labeling convention), so the master-tuple reduction is not merely a broad experimental subfamily. It excludes 1,072 explicit fibers with \(\max(m,n)\le100\). Cipollini later treats the remaining 968 fibers in the same bounded rectangle; neither bounded package supplies a uniform all-fiber theorem.

The third paper isolates the sharp residual obstruction. With
\[
f_1=(W_1U_2)^2+(U_1V_2)^2=N_{\mathbb Z[i]}(W_1U_2+iU_1V_2),
\]
a Master-Hit is a perfect cuboid exactly when \(f_1\) is a square. Removing the common gcd gives
\[
f_1=g_0^2(\xi^2+\eta^2),\quad
g_0=\gcd(W_1U_2,U_1V_2),\quad \gcd(\xi,\eta)=1.
\]
E1 says \(\xi^2+\eta^2\) is never a square for any Master-Hit. This is equivalent to saying the primitive pair \((\xi,\eta)\) is never the legs of a Pythagorean triple. E1 implies the weaker blocker conjecture and would exclude every perfect cuboid through the complete master-tuple parametrization.

**Crucial evidence distinction:** the universal exponent-one blocker is a conjecture, not a theorem. It is checked on 151,575 fully factored Master-Hits; the basis/odd-blocker version is checked on another 506 partially factored hits; 1,284,670 generated Master-Hits were screened for \(x^2+y^2+z^2\) not square. Those are large and useful data, not a universal proof. The paper itself identifies the bottleneck: combine \(M=\square\) with hypothetical Pythagoreity of \((\xi,\eta)\), then contradict parameter coprimalities. It suggests a height/discriminant estimate on its elliptic fiber, but does not supply it.

### 1.2 Cipollini: finite-fiber methods

Ricky Cipollini, [Elimination of René Peschmann's 968 Remaining Hard Fibers](https://arxiv.org/abs/2609.14526), arXiv:2609.14526.

Together with Peschmann's 1,072 fibers, the bounded rectangle \(\max(m,n)\le100\) is covered by 2,040 exclusions. The method menu includes genus-five curves, 2-descent, Kummer parity, rank-zero elliptic quotients, quadratic Chabauty, and p-adic height sieves. The p-adic tail estimate is deferred to a companion package and has not been independently reconstructed here.

**Borrow:** the strategy of finding a quotient with rank zero or a low-rank genus-two quotient, then using a finite Mordell–Weil sieve to force the rational points into degenerate torsion classes. Do not spend effort rebuilding the 968 package unless a specific gap or transferable lemma is identified.

### 1.3 Asiryan and Paulsen–West: congruent-number curves

- William Paulsen and Graham West, [On perfect cuboids and CN-elliptic curves](https://www.math.uh.edu/~hjm/Vol48-2.html), Houston J. Math. 48 (2022), 227–240.
- Valery Asiryan, [On the Rank Condition for Perfect Cuboids](https://arxiv.org/abs/2610.10643), arXiv:2610.10643.
- Valery Asiryan, [Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids](https://arxiv.org/abs/2609.38650), arXiv:2609.38650.

Paulsen–West encode a hypothetical cuboid as three compatible positive rational points on a congruent-number curve. Asiryan identifies a gap in the earlier rank-one argument and proves that the three configuration points generate a subgroup of rank at least two, even if the ambient curve has larger rank.

The fixed-squareclass paper proves that for each fixed squarefree invariant \(N\), the number of rational cuboid similarity classes is finite, with an explicit (very large) bound depending on \(\operatorname{rank}E_N(\mathbb Q)\). The geometric core is valuable: the positive compatibility surface contains no positive-dimensional real abelian coset. Mordell–Lang then gives finitely many cosets, and each contributes at most one positive rational configuration. This is **finiteness of each fiber**, not emptiness, total finiteness over \(N\), or a global height bound.

**Borrow:** use the no-positive-coset lemma as a geometric template; seek an additional arithmetic argument that makes each finite fiber empty or bounds \(N\) uniformly. The user's working assumptions abc and Vojta may be useful only after an explicit height inequality or exceptional-locus classification is supplied.

### 1.4 yachi/lean-playground: the most useful formalized arithmetic library

Repository: [yachi/lean-playground](https://github.com/yachi/lean-playground), current inspected cuboid commit dated 2026-11-07.

The README and source modules report a large Lean 4/Mathlib library. Especially relevant:

- \`KummerDescent.lean\`, \`KummerAddition.lean\`, \`RankOneReduction.lean\`: Asiryan's rank-one pattern, Kummer classes and a 2-descent reduction.

- \`DivisorForm.lean\`: an exact equivalence with a positive rational surface
  \[
  r_1^2+r_1^{-2}+r_2^2+r_2^{-2}-r_3^2-r_3^{-2}=2,\quad r_i>1.
  \]
  Setting \(x_i=r_i-r_i^{-1}>0\) turns this into
  \[
  x_1^2+x_2^2=x_3^2,\qquad x_i^2+4\in\mathbb Q^{2}\ (i=1,2,3).
  \]
  Conversely, from rational \(x_i>0\) with these four conditions, choose \(y_i^2=x_i^2+4\) and \(r_i=(y_i+x_i)/2>1\). This is a compact alternative global model: a rational Pythagorean triple whose three entries each have \(x_i^2+4\) square.
- \`PrimeSupport.lean\`: exact 17 support shapes for a prime dividing the seven physical lengths; only seven shapes for \(p\equiv3\bmod4\); three shapes for \(p=2\). In particular, a prime dividing two edges divides exactly those edges and their common face diagonal; a prime dividing two face diagonals divides no edge or the space diagonal; a prime dividing the space diagonal divides at most one edge.
- \`DiagonalTwoPrimes.lean\`, \`FaceDiagonalF2.lean\`: partial classification of an even face diagonal \(2^s p^k\). The F1 branch is empty by a reusable divisibility-versus-size lemma; F2 reduces to types II/III, with further subfamilies excluded, but the full family remains open.
- \`EulerSecondFamily.lean\`: Euler's two-parameter Euler-brick family is shown to be Saunderson's family for a Euclidean triple, and is never perfect by Pocklington's quartic theorem.
- \`QuarterTriangle.lean\`: a quarter triangle has \(m,m-n,m+n\) all squares; the Kummer condition on the third point is equivalent to this integer square pattern. It proves several sign cases impossible and proves a quarter triangle cannot have square hypotenuse.
- \`TwistRigidity.lean\`: the square-class condition in the positive configuration is automatic; a positive configuration already gives a rational perfect cuboid.
- \`FiberDescent.lean\), \`FiberDescentCert.lean\), \`FiberList.lean\`: 91 finite master-tuple fibers excluded by replayable descent certificates.
- \`PrimeSupport.lean\), \`EdgeTwoPrimes.lean\), \`DiagonalPrimePower.lean\`: every edge has at least three distinct prime factors; no face diagonal is a prime power; detailed prime-support shapes.
- \`Bridges.lean\`, \`QuarterCharacters.lean\`, \`GaussianQuartic.lean\`: Gaussian norm identities and square-class constraints for derived triangles.
- \`ThirdConjecture*.lean\`: kernel-checked irreducibility certificates for the third cuboid polynomial on large residue classes.

The project README distinguishes theorem, partial result, data certificate and infrastructure. The exact edge-prime theorem was subsequently built successfully by the project's GitHub Actions core job at commit 95cb89a92ff74695c987e0c2c5db9268f9b89344. Other files in this broad library were source-inspected but not all independently rebuilt in this repository; do not generalize the CI result beyond the imported build target.

**Potentially new crosswalk:** its quarter-triangle obstruction is an alternate elementary target for the rank-one Kummer branch. Our current Kummer audit has not eliminated rank two or rank three. The Gaussian quarter-character identities for \((ag,bc,de)\) should be compared against E1's \((\xi,\eta)\), not merely catalogued beside them.

### 1.5 Sharipov–Asiryan: polynomial irreducibility and the \(2\)-adic normal form

- Ruslan Sharipov, [Perfect cuboids and irreducible polynomials](https://arxiv.org/abs/1108.5348), arXiv:1108.5348 / Ufa Math. J. (2012).
- Valery Asiryan, [Irreducibility of the first Sharipov cuboid polynomial](https://arxiv.org/abs/2510.11768), arXiv:2510.11768.
- Valery Asiryan, [Irreducibility of the second Sharipov cuboid polynomial](https://arxiv.org/abs/2610.25319), arXiv:2610.25319.
- Valery Asiryan, [Excluding 54 of the 76 Nontrivial Factorization Patterns of the Cuboid Polynomial](https://arxiv.org/abs/2611.10012), arXiv:2611.10012.

The first polynomial route uses a rank-zero elliptic curve. The second uses a fixed genus-two curve and rank-one Chabauty–Coleman. The third is especially relevant as a reusable local method: it writes the even degree-12 polynomial as \(F(t^2)\), uses the involution \(t\mapsto-t\), Newton polygons and Hensel lifting over \(\mathbb Q_2\), a norm obstruction from \(\mathbb Q_2(i)\), and signed-square restrictions on factor constants. It reduces the 76 nontrivial degree partitions to 22 necessary patterns; 37 exclusions follow from evenness and 17 from the additional arithmetic restrictions. It does **not** rule out rational roots or prove full irreducibility.

**Borrow:** adapt the uniform \(\mathbb Q_2\) factor-shape and norm-obstruction method to the residual E1 or master-condition quartics, where the relevant expressions are already Gaussian norms. The current repository's third-polynomial track records 22 residual partitions; this source is now correctly registered as arXiv:2611.10012 (the previous registry identifier 2611.01009 was wrong).

### 1.6 Stoll–Testa and the surface geometry

Michael Stoll and Damiano Testa, [Curves on the surface of cuboids](https://doi.org/10.1090/mcom/4238), *Mathematics of Computation* (2026).

This is peer-reviewed and supplies the strongest established surface-geometric base: the full Picard group/Galois action of the desingularized cuboid surface and complete classification of integral curves of degree at most six. Their earlier low-genus curve inventory includes the known 32 conics and 60 genus-one curves on the singular surface, plus 48 exceptional curves on the resolution.

The Hexagon-hosted manuscript by Shuma Sato, *Curves of Genus at Most One on the Perfect Cuboid Surface*, claims a complete geometric-genus-\(\le1\) classification and a Bombieri–Lang conditional finiteness consequence. However, its metadata date is **2026-12-10**, one day after this research snapshot, it is not an arXiv paper (the arXiv number 2612.00964 belongs to an unrelated paper), and Hexagon says deposits are not peer reviewed. It remains a watchlist lead, not evidence. Even if its classification and Bombieri–Lang argument are correct, the conclusion is finiteness up to scale, not nonexistence.

### 1.7 Weilun Da: a Gaussian criterion and four empirical loci

Weilun Da, [Perfect parallelepipeds and the perfect cuboid: two conjectures, four special loci, and a Gaussian criterion](https://zenodo.org/records/21885730), Zenodo, 2026-08-11.

The abstract reports: four cuboid-free loci \(F,W,D,L\) covering all 382 primitive examples with common perpendicular edge at most 9,000,000; a proof that a known two-parameter family of perfect parallelepipeds is cuboid-free; and the criterion that a perfect cuboid exists iff there is a nondegenerate Gaussian rational \(t\) for which
\[
N(t),\quad N(t^2-1),\quad N(t^2+1)
\]
are all rational squares. It also computes degree-24 rational functions for associated modular \(j\)-invariants.

This is a preprint and the PDF/scripts were not independently audited here. The Gaussian criterion is a particularly promising bridge to Stoll–Testa's Beauville coordinates and Peschmann's \(f_1=N(\zeta)\). The four-locus census is exploratory evidence only; finite coverage of known examples is not a classification theorem.

### 1.8 AMRAL crystallization: bounded search and one closed rational slice

The AMRAL line has three distinct useful items; its own scope statements are unusually explicit.

- [Overview and independent recomputation](https://amral.evemisslab.com/en/perfect-cuboid/papers/overview/), 2026-11-08.
- [No perfect cuboid with body diagonal below \(10^{12}\)](https://amral.evemisslab.com/en/perfect-cuboid/papers/search-to-1e12/), 2026-11-02.
- [No perfect cuboid with an edge/body-diagonal ratio \(448:1073\)](https://amral.evemisslab.com/en/perfect-cuboid/papers/fixed-slice/), 2026-11-08.
- The [\(p^2q\) frontier](https://amral.evemisslab.com/zh/perfect-cuboid/papers/) is registered separately as \`SRC-AMRAL-P2Q-ORBIT\`.

The \(g\le10^{12}\) search is an independently drilled bounded search inside Matson's older odd-edge bound \(2.5\times10^{13}\), not an extension of the known global bound. Its value is reproducible search architecture, a Gaussian-prime construction of admissible body diagonals, and a measured cost curve.

The \(448:1073\) slice is more mathematically interesting. It maps any cuboid in that fixed ratio to a genus-two curve
\[
Y^2=(2-r^2)(M^2r^4-2M^2r^2+L^2),
\quad M=975^2,\quad L=1352033,
\]
then claims its rational points are exactly four known degenerate points. The proof uses two rank-one elliptic quotients, a Mordell–Weil sieve, local-height subdivision at nine bad primes and quadratic Chabauty at 11. The paper reports that the earlier programme's QC series had a height-normalization error and a missing division-polynomial factor. Its proof-side reviewer checked many identities/ranks/sieve targets, but explicitly did **not** recompute the \(p\)-adic function series or the subdivision itself; the authors' code is therefore central. This is a valuable method template for fixed master-tuple or product-only fibers, not a global theorem.

### 1.9 Daiki Ando: a Prym/Chabauty fixed-parameter route

[Daiki Ando, perfect-cuboid Chabauty repository](https://github.com/nkc-daiki/perfect-cuboid-chabauty), paper and Magma/PARI/Python scripts.

The repository claims that no cuboid occurs for integer Saunderson parameter \(r=2,\ldots,500\), using a genus-five fiber mapped to a genus-two Prym curve, 2-Selmer rank-zero computations and a uniform two-differential Coleman bound. This is potentially useful because it illustrates a genus-five-to-genus-two projection and a uniform Coleman bound when the Prym Jacobian has rank zero.

**Preliminary proof audit found two concrete gaps.**

1. **Generic rank / no sections.** Propositions 4.1 and 4.2 infer generic rank zero from finitely many rank-zero specializations. This reverses the useful direction of Silverman's specialization theorem: specialized rank is at least generic rank for all but finitely many specializations, so a finite set of good fibers can all lie in the exceptional set. More importantly, the manuscript itself says exactly this in §4.2 ("the converse direction does NOT hold"), but its §16 summary table nevertheless labels \(\operatorname{rank}J(A_r)/\mathbb Q(r)=0\) as PROVEN via Silverman plus 499 specializations. This is an internal contradiction. Theorem B/no-sections depends on the invalid generic-rank step and is not established by the written proof.

2. **The claimed \(15\mid Q\) local obstruction.** In §6.2, the \(p=5\) argument says that if \(f(u)\equiv0\pmod5\), then \(u\) is a root/Weierstrass point and hence degenerate. This confuses a root modulo 5 with an exact rational root: \(f(u)\equiv0\pmod5\) only says \(v_5(f(u))\ge1\), and a rational square \(y^2=f(u)\) can have even positive valuation. The argument therefore does not exclude those residue classes. The \(p=3\) discussion in §6.1/6.3 also acknowledges only a partial obstruction in two of the three \(r\bmod3\) classes, then asserts that the \(p=5\) result covers the rest; the stated p=5 lemma does not repair the root-class gap. Theorem C and \(15\mid Q\) are not proved as written.

The finite-range Theorem A (\(r=2,\ldots,500\)) is logically separate from both gaps and may stand if each individual 2-Selmer/Chabauty certificate is correct. The Prym map, genus-five-to-genus-two projection, 2-descent and conditional uniform Coleman bound remain valuable method leads. The full Magma run and the finite range were not reproduced in this sweep.

### 1.10 Additional parameterization and search references

- Erik R. Tou, [Parameterizations for Rational Cuboids and Pyramids](https://doi.org/10.1080/0025570X.2025.2540251), *Mathematics Magazine* (2025): a useful synthesis of Saunderson and elliptic-curve parametrizations, extended to Euler pyramids.
- Robert D. Matson, [Results of computer search for a perfect cuboid](https://unsolvedproblems.org/S58.pdf) (2015): odd-edge lower bound \(2.5\times10^{13}\), minimum edge lower bound \(5\times10^{11}\).
- Randall L. Rathbun, [The Integer Cuboid Table](https://arxiv.org/abs/1705.05929): Pythagorean-group enumeration and a large bounded Euler-brick data set.
- William Paulsen and Graham West (above): congruent-number encoding.
- Allan J. MacLeod, [Computation of perfect “almost-cuboids”](https://web.math.pmf.unizg.hr/glasnik/48.1/48%281%29-02.pdf): elliptic/descent methods for parallelepipeds with four rectangular faces.
- Tim S. Roberts, [Some constraints on the existence of a perfect cuboid](https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf): elementary divisibility by 7 and 19 and the \(1\bmod4\) prime restriction on the space diagonal.
- Thomas A. Plick, [A New Constraint on Perfect Cuboids](https://math.colgate.edu/~integers/r3/r3.pdf), *INTEGERS* 17 (2017), A3: a modulo-125 theorem forces one of the seven segment lengths divisible by 25 and, among the other six, either another divisible by 25 or two divisible by 5. In particular, (5^4) divides the product of all seven lengths, improving the previous (5^3) condition.
- Korec's classical restrictions and Leech's divisibility table are formalized in the yachi Lean project and remain foundational constraints.

### 1.11 Low-confidence leads

- Yi Yu, [A Prime-Cofactor Bound on Edges](https://zenodo.org/records/24702719), AI-assisted preprint, 2026-12-01. It claims \(p\le m^2\) whenever an edge parameter \(N\) factors as \(p^k m\), \((p,m)=1\), and excludes edges \(4p^k\) for \(p\ge5\). It is explicitly not human peer-reviewed or formalized. The yachi Lean result that every edge has at least three distinct prime factors appears stronger in the immediate two-prime-edge direction, so first compare exact hypotheses before borrowing.
- Richard Cespedes, “A Layered Obstruction-Prime Sieve for Primitive Euler Bricks” (Academia listing only in this sweep): reported dataset of 3,852 primitive Euler bricks, with layered obstruction primes covering 95.35% and 179 escapes. This is a lead for residue-pattern mining, not a source-quality theorem; the full manuscript/data and reproducibility were not obtained.
- Jonathan Reed's Hexagon manuscript claims a global nonexistence proof. It is primarily AI-generated/unreviewed, and no mathematical reliance is placed on it. Any future examination should begin with the rank-zero and rational-point steps, not the conclusion.

### 1.12 Solovyov: common-odd-leg divisor equation (AX-136694)

Sh. V. Solovyov, *A Fundamental Diophantine Equation for the Perfect Cuboid and Arithmetic Restrictions on Its Solutions*, repository manuscript AX-136694, dated 17 November 2026:
https://arxivorg.ru/mathematics/fundamentalnoe-diofantovo-uravnenie-sovershennogo-kuboida-i-arifmeticheskie-ogra/

This is not an arXiv identifier or a peer-reviewed publication. The hosting repository explicitly disclaims peer review. The useful part is the common-odd-leg divisor parametrization: for a fixed odd edge \(A\), each right triangle with even leg \(X_i\) and hypotenuse \(Z_i\) gives
\[
f_i=Z_i-X_i,\qquad f_i(A^2/f_i)=A^2,\qquad
X_i=(A^2-f_i^2)/(2f_i).
\]
Under our physical labeling these three \(f_i\) are exactly the product-only variables \(x=E-B\), \(y=F-C\), \(z=D-G\). The paper's bounds \(f_1>1\), \(f_2/f_1<\sqrt2\), its exclusion \(f_2^2=f_1f_3\), and its 2-adic parity condition therefore overlap the product-only constraints already in the repository: \(z>1\), \(y^2<2z^2\), \(y^2\ne xz\), and \(R=\kappa^2\). In particular, the ratio bound follows immediately from \(Q>0\) and \(x>y>z\):
\[
Q=z^2(x^2+y^2)-x^2y^2>0
\Longrightarrow x^2(y^2-z^2)<y^2z^2
\Longrightarrow y^2<2z^2.
\]
The divisor viewpoint is useful as a bridge, but these inequalities are not new obstructions for our current normal form.

**Proof audit.** Lines 157–164 claim the denominator
\[
Z=f_1^2f_2^2+f_1^2f_3^2-f_2^2f_3^2
\]
is always negative. Line 159 uses
\[
f_2^2(f_2^2-f_1^2)>f_1^2f_2^2,
\]
which is equivalent to \(f_2^2>2f_1^2\), contradicting the paper's own earlier bound \(f_2/f_1<\sqrt2\). The sign assertion is false: \((f_1,f_2,f_3)=(81,99,121)\) has an exact-square radicand and \(Z=16{,}867{,}521>0\). Thus the paper has not justified discarding one quadratic root or its claimed single-root invariant formula. The original quadratic equation before root selection remains valid. The geometric-progression exclusion may be repairable by proving its denominator nonzero directly, independently of the false sign claim. A second gap appears in the claimed elliptic-curve elimination of the complete-splitting branch (lines 203-205). With the manuscript's own definitions \(X=z^2\), \(Y=z(x_2^2-x_1^2)/2\), \(u=x_1x_2\), and \(x_1^2+x_2^2=2z^2\), direct expansion gives
\[
Y^2=X^3-u^2X,
\]
not \(X^3-X\). The fixed curve \(E_1\) would require \(u^2=1\), but \(x_1,x_2>1\), so \(u>1\). The stated "complete splitting" conditions do not supply \(u=1\). Thus Theorem 4's fixed-elliptic-curve contradiction is not established; the correct curve is the variable congruent-number curve \(E_u:y^2=x^3-u^2x\). This does not rule out a different proof of that branch, but the displayed map does not prove it.

The new repository note CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md develops the part not present in this manuscript: the gcds of each divisor parameter with its complementary divisor, their pairwise-coprime structure, and the resulting one-partial-coordinate valuation principle.

### 1.13 yachi's new Beauville characters, congruent numbers, and edge-prime theorem

The current main branch of yachi's Lean project, commit fa9f1abf44db835b54667120a3c545a7eb2c30e7, adds four directly relevant files:
- BeauvilleLambda.lean: for a perfect cuboid, the product of the six gcds
  \[
  u v e q_Aq_Bq_C
  \]
  is never \(2^k m^2\).
- BeauvilleCharacters.lean: each of
  \[
  uvq_Bq_C,\qquad ueq_Aq_B,\qquad veq_Aq_C
  \]
  is never \(2^k m^2\). These are the three pairwise products of the Beauville square classes \(\mu_1,\mu_2,\mu_3\), proving those classes pairwise distinct.
- CongruentCharacters.lean: the three corresponding diagonal-sum products are congruent numbers. Their square classes avoid \(p\,m^2\) for \(p\equiv3\bmod8\) and \(2p\,m^2\) for \(p\equiv5\bmod8\).
- EdgeTwoPrimes.lean: every edge has at least three distinct prime factors, every edge has at least two odd prime factors, and the odd edge has at least three distinct odd prime factors; the third Pythagorean triangle through the space diagonal is essential.

Here \(u=\gcd(A,C)\), \(v=\gcd(A,B)\), \(e=\gcd(B,C)\), and \(q_A,q_B,q_C\) are the three opposite-edge/face-diagonal gcds. Our new six-gcd orthogonality lemma shows these six factors are pairwise coprime. Therefore the three four-factor products are disjoint unions of prime supports. Each subset must contain an atom with nontrivial odd squarefree part; because each atom occurs in exactly two of the three subsets, at least two distinct gcd atoms must have nontrivial odd squarefree part. If exactly two do, they cannot belong to the same pair-intersection \(\{u,q_B\}\), \(\{v,q_C\}\), or \(\{e,q_A\}\).

This is the clearest new bridge from the master-tuple cross-gcd trident to the Beauville character classes and the congruent-number/Kummer route. The next question is whether the three distinct congruent-number square classes can be inserted into the local rank-two Kummer parity table to force a contradiction or an impossible local square class.

The Lean source was inspected at the stated commit, including the theorem statements and proof terms. I did not run the full Lake build, so record these as external formalization source-inspected, not independently rebuilt. The geometric input is Stoll–Testa, *Curves on the surface of cuboids*, especially its \(X(8)\) and genus-two curve analysis in §4 ([arXiv:1009.0388](https://arxiv.org/abs/1009.0388)).

## 2. Cross-literature patterns that may matter

### Pattern A: three Gaussian norm formulations may be the same obstruction in different coordinates

Peschmann has
\[
f_1=N(W_1U_2+iU_1V_2),\qquad
f_1=g_0^2(\xi^2+\eta^2).
\]
Da's criterion asks for three simultaneous square norms \(N(t),N(t^2-1),N(t^2+1)\). The project has the product-only Gaussian state and Stoll–Testa Beauville coordinates. These are all built from Gaussian norms and squareclasses.

There is also an exact physical-coordinate interpretation of E1. Write the primitive cuboid edges as
\[
X=U_1U_2/\delta,\quad Y=V_1U_2/\delta,\quad Z=U_1V_2/\delta,\quad
d_{XY}=W_1U_2/\delta,\quad \delta=\gcd(U_1,U_2),
\]
and let \(D\) be the space diagonal. Then
\[
W_1U_2=\delta d_{XY},\qquad U_1V_2=\delta Z,
\]
so
\[
g_0=\gcd(W_1U_2,U_1V_2)=\delta q,\quad
q=\gcd(d_{XY},Z),\quad
(\xi,\eta)=(d_{XY}/q,Z/q).
\]
Thus E1's primitive pair is exactly the primitive pair of legs in the right triangle
\((d_{XY},Z,D)\). The condition \(\xi^2+\eta^2\) square is the remaining space-diagonal condition in physical coordinates, after removing the gcd. This is a coordinate identity, not a new obstruction; its value is that it lets the product-only and prime-support gcd restrictions be translated directly onto the E1 pair.

The quarter-triangle condition in the yachi Kummer work is **not** the same condition: it concerns a derived triangle such as \((XD,YZ,d_{XY}d_{XZ})\) and a Kummer 2-divisibility class. An explicit map between that derived triangle's Euclid parameters and \((\xi,\eta)\) is still needed.

**Action:** derive explicit birational/rational maps between these Gaussian variables, or prove they are distinct. In particular, track the Gaussian gcd, split-prime valuation asymmetry and the exact square factors. A useful target is to show that the primitive pair \((\xi,\eta)\) inherits a norm-square condition from one of the product-only support identities, or conversely that E1 forces one of the three Da norms to have an odd split-prime valuation.

### Pattern B: the quarter-triangle branch may be a concrete Kummer face of E1

The yachi Kummer reduction makes the rank-one configuration's third point a quarter point. The quarter condition translates to two explicit squares in the derived triangle:
\[
cg(ef+ab)\in\mathbb Q^2,\qquad
2(ef+ab)(ef+ab+cg)\in\mathbb Q^2.
\]
The integer theory says a primitive Pythagorean pair has all of \(m,m-n,m+n\) square. This is a strong Diophantine condition, not merely a generic Kummer class.

**Action:** compare the quarter-triangle parametrization with E1's coprime \((\xi,\eta)\) and the master-tuple factors \(d_{++},d_{--},d_{+-},d_{-+}\). Determine whether a rank-one Kummer branch forces a special E1 factorization, and whether the E1 gcd-support theorem excludes it. Do not infer that this solves rank two or three.

### Pattern C: local \(2\)-adic normal forms could reduce E1's residual square condition

Asiryan's third-polynomial work shows how a global factorization question can be constrained by a uniform \(\mathbb Q_2\) normal form, Hensel lifting, Newton polygons and norm obstructions in \(\mathbb Q_2(i)\). E1 is itself a Gaussian norm-square question with explicit parity and coprimality.

**Action:** compute the exact 2-adic valuations of \(\xi+i\eta\) and the two master-condition Gaussian expressions under \(\gcd(a,b)=\gcd(m,n)=1\), \(a-b,m-n\) odd. The target is a finite list of local squareclass branches; then compare each with the global gcd support split. This is a more concrete next step than a generic modular sieve.

### Pattern D: fixed-fiber Chabauty can be repurposed, but uniformity is the real obstacle

Peschmann/Cipollini, AMRAL's \(448:1073\) slice and Ando's Prym family all show that a fixed parameter can produce a genus-two or genus-five curve with manageable quotients. The barrier is that the parameter itself varies and ranks can jump.

**Action:** choose a parameterization where the fibre's genus-two quotient and its rank can be bounded uniformly, or show that the exceptional rank-jump locus is itself a curve/surface whose rational points are tractable. Never infer a generic-rank statement from finitely many good specializations.

### Pattern E: prime-support restrictions and the E1 blocker should be unified

Peschmann's blocker is a split prime \(p\equiv1\pmod4\) at which the two conjugate Gaussian valuations are unequal. yachi's support theorem constrains which of the seven cuboid lengths a prime may divide, and its edge theorem gives at least three distinct prime factors. The product-only work has a stronger exact support split, including a unitary divisor \(s\mid g\) and \(\operatorname{rad}(g_+)\mid\operatorname{rad}(xy)\).

**Action:** pull every E1 blocker prime back through the master tuple and the physical cuboid lengths. Use the new exact split \(g_0=\delta c\): a prime can lie in (i) \(\delta=\gcd(U_1,U_2)\), (ii) \(c=\gcd(W_1,V_2)\), or (iii) neither common-gcd factor and only appear in the residual primitive norm. Every prime of \(c\) is \(1\bmod4\), divides \(mn\), and is coprime to the product-only support factor \(s\mid\delta\). Then classify whether the prime is also supported on a pairwise gcd of the product-only triple. Peschmann's data says many higher-power factors are not visible in the three simple gcds; that residual population may be where a global argument is needed.

### Pattern F: Plick's \(5\)-adic condition is a missing global support constraint

Plick's theorem is stronger than merely saying that some length is divisible by \(5\): at least one of the seven lengths has \(v_5\ge2\), and among the other six either another has \(v_5\ge2\) or at least two have \(v_5\ge1\). Thus
\[
v_5(abcdefg)\ge4.
\]
The proof is a short but nontrivial classification modulo \(125\), applied to the four square equations. The external yachi README still lists the older Leech product divisibility with \(5^3\), so this sharper theorem does not appear to be formalized in that library snapshot.

**Action:** translate the complete Plick residue alternatives into (i) the product-only \(h,r,s,t\) valuation system, (ii) the master-tuple \(d_{\pm\pm}\) and E1 factors, and (iii) the common-hypotenuse state variables. In the \(p^2q\) branch, split \(5\mid g\) from \(5\nmid g\); if \(5\nmid g\), the 5-adic valuations of the six integer legs can be read from their normalized rational states. This is a potential local gate on the 15 remaining orbits, but no orbit is closed by Plick's theorem alone.

### Pattern G: the divisor-form surface may be a useful independent global model

The yachi Lean theorem is an exact equivalence, not a heuristic parametrization. In the variables
\[
x_i=r_i-r_i^{-1},\qquad y_i=r_i+r_i^{-1},
\]
the equation is simply
\[
x_1^2+x_2^2=x_3^2,\qquad y_i^2-x_i^2=4,\quad x_i,y_i\in\mathbb Q_{>0}.
\]
Equivalently, a perfect cuboid exists iff there is a positive rational Pythagorean triple \((x_1,x_2,x_3)\) for which all three \(x_i^2+4\) are rational squares. This packages the six cuboid square conditions into a single Pythagorean triple plus three conic-square conditions.

**Action:** compare this model with the E1 primitive pair and the congruent-number curve. The \(x_i\) are rational differences \(r_i-r_i^{-1}\), not the E1 pair \((\xi,\eta)\) without an additional map. The product surface is a potentially useful target for \(2\)-adic/5-adic local analysis and for a conditional height argument, but the equivalence itself is not an obstruction.

### Pattern H: the three E1 orientations have a common gcd base and a one-coordinate valuation allocation

Let \(q_A=\gcd(A,G)\), \(q_B=\gcd(B,F)\), \(q_C=\gcd(C,E)\), where \(A\) is the odd edge and \(E,F,G\) are the face diagonals. These three gcds are pairwise coprime and every prime dividing them is \(1\bmod4\). In a Peschmann master tuple,
\[
q_A\mid g,\qquad \gcd(q_B,g)=\gcd(q_C,g)=1,
\]
and the three polynomial E1 normalization gcds are \(gq_A,gq_B,gq_C\), whose pairwise gcds are all exactly \(g\).

The same gcds appear as complementary-divisor gcds in the product-only coordinates:
\[
\gcd(x,A^2/x)=v,\quad \gcd(y,A^2/y)=u,\quad
\gcd(z,A^2/z)=q_A.
\]
Since \(u,v,q_A\) are pairwise coprime, at each prime \(p\mid A\) at most one of \(x,y,z\) can have a valuation strictly between \(0\) and \(2v_p(A)\). This sharpens the existing support split by assigning the exceptional coordinate to \(v,u\), or a divisor of \(g\).

A further signed-gcd restriction is \(q_A\perp d_{--}\), hence \(q_A\mid d_{++}d_{+-}d_{-+}\). A \(q_A\)-prime is z-partial and can be paired only with a full \(x\), a full \(y\), or neither; it can never divide both \(x\) and \(y\).

**Action:** carry this trident through the four signed gcd factors and the \(h_0,h_1,r,s\) support split. It may reduce the prime-by-prime case tree before any new descent is attempted. Full proof and a 120-brick exact regression are documented in the cross-gcd trident note and its census script.

### Pattern I: six pairwise-coprime gcd atoms are the support coordinates of the Beauville characters

The primitive cuboid has six pairwise-coprime gcd atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),\quad
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
They satisfy
\[
uvq_A\mid A,\quad veq_B\mid B,\quad ueq_C\mid C,\quad
q_Aq_Bq_C\mid D.
\]
The external yachi character products are exactly
\[
uvq_Bq_C,\qquad ueq_Aq_B,\qquad veq_Aq_C.
\]
Because the six atoms are pairwise coprime, these are disjoint support unions. Their non-\(2^k\)-square property implies at least two distinct atoms have nontrivial odd squarefree part, and the three classes are pairwise distinct. This is the most direct current bridge to the rank-two congruent-number/Kummer track. The three square classes multiply to the identity and are pairwise distinct/nontrivial, so they are exactly the three nonzero elements of a two-dimensional \(\mathbb F_2\)-subspace of \(\mathbb Q^\*/\mathbb Q^{\*2}\): a triangle of congruent-number twists. The external edge-prime theorem says each of \(A,B,C\) has at least three distinct prime factors, every edge has at least two odd prime factors, and the odd edge (A) has at least three distinct odd prime factors; compare this with the three pairwise-coprime gcd atoms already dividing each edge.

**Action:** compute the squarefree kernels of the six atoms in the local master-tuple normal form, then translate the three character products into the odd-index Kummer table. Test whether any primitive rank-two relation forces a forbidden equality among these three classes.

### Pattern J: the derived-triangle gcds are the Beauville character products

For a primitive cuboid with odd edge \(A\), even edges \(B,C\), face diagonals \(E,F,G\), and space diagonal \(D\), let
\[
u=(A,C),\ v=(A,B),\ e=(B,C),\quad
q_A=(A,G),\ q_B=(B,F),\ q_C=(C,E).
\]
The exact gcds of the three derived-triangle leg pairs are
\[
\gcd(AD,BC)=uvq_Bq_C,\quad
\gcd(BD,AC)=veq_Aq_C,\quad
\gcd(CD,AB)=ueq_Aq_B.
\]
Thus the three gcd classes in yachi's Beauville-character results are not merely abstract four-atom products: they are exactly the gcds of the leg pairs in the derived right triangles \((AD,BC,EF)\), \((BD,AC,EG)\), \((CD,AB,FG)\). This is proved prime-by-prime in DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md.

The same yachi project proves in QuarterCharacters.lean that for each derived triangle, its leg gcd \(K\) times a four-factor shifted-sum product \(W\), or twice that product, is a square. For the odd-edge orientation \(K_AW_A\) is necessarily a square. In the two even-edge orientations the 2-adic branch is determined exactly by comparing \(v_2(B)\) and \(v_2(C)\): the orientation with smaller/equal 2-adic edge valuation gives \(K_iW_i\) square; the orientation with larger valuation gives \(2K_iW_i\) square. If the two valuations tie, all three products are squares.

This is a useful synchronization of the master-trident and Stoll–Testa/Beauville/Gaussian descriptions. It is not a new nonexistence obstruction. The component results already exist in yachi's formalization; the novelty claim is limited to the explicit gcd crosswalk and 2-adic branch allocation, and remains provisional pending a wider search.

A second important borrowed result is yachi's Contradiction.lean: for every modulus \(m>0\), the positive triple \((m,3,4)\) satisfies all four cuboid equations modulo \(m\), because it reduces to the degenerate box \((0,3,4)\). Therefore no single-modulus congruence obstruction can prove nonexistence. The repository's modulo-125 crosswalk is still useful for organizing Plick's alternatives, but it cannot by itself close a branch.

### Pattern K: the 5-adic signature of the E1 normalization gcds

The six pairwise-coprime trident atoms \(u,v,e,q_A,q_B,q_C\) contain 5 in exactly one place for every primitive Euler brick. The existence argument is elementary: if no edge is divisible by 5, its three nonzero square residues would have to be pairwise opposite in \(\{1,4\}\), impossible; if two edges are divisible by 5, their common face diagonal is; if exactly one edge is, the opposite face diagonal is. Pairwise coprimality gives uniqueness. The edge/face selection is known prior art (Roberts/yachi and the two-case AMRAL B46 five-adic bridge); it is not claimed as new.

The master-tuple identities \(h_A=gq_A,\ h_B=gq_B,\ h_C=gq_C\), \(q_A\mid g\), and \(\gcd(g,q_Bq_C)=1\) convert that single-atom fact into an exact valuation signature:
\[
(v_5(h_A),v_5(h_B),v_5(h_C))=
(r+a,r,r),\ (0,b,0),\ (0,0,c),\ \text{or }(r,r,r),
\]
according as the unique 5-atom is \(q_A\), \(q_B\), \(q_C\), or one of \(u,v,e\). Here \(a,b,c>0\), \(r\ge a\) in the \(q_A\) case, and \(r\ge0\) in the edge-edge case. The only support patterns are therefore \(000,010,001,111\): exactly two normalization gcds can never be 5-divisible, and \(h_A\) can never be the only one.

The 120-brick exact census regression gives support counts \(000:53,\ 111:36,\ 010:17,\ 001:14\), with no forbidden pattern. The exact proof and the full valuation table are in E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md. The component results are known; the provisional novelty claim is only the pullback to the three E1 normalization gcds. It is a global necessary condition, not a cuboid exclusion.

## 3. What not to do

- Do not treat any of the finite searches (\(g\le10^{12}\), odd edge \(\le10^9\), 499 integer Saunderson parameters, 91 or 2,040 master fibers) as a global theorem.
- Do not treat the universal exponent-one blocker or E1 as proved.
- Do not use finite good specializations to conclude generic rank zero.
- Do not merge the original cuboid surface, the product-only K3 double cover, and the genus-three master-tuple curve; they are different varieties.
- Do not rely on the Sato manuscript until its date/provenance discrepancy and proof are independently resolved.
- Do not treat AI-assisted/unreviewed preprints or database correlations as theorem-level evidence.
- Do not revisit the bounded 968-fiber package without a named mathematical gap or reusable technique.

## 4. Recommended order of work

1. **Primary:** explicit coordinate crosswalk between E1's \((\xi,\eta)\), the product-only support normal form and the master-tuple four-gcd decomposition.
2. **Parallel local attack:** derive the \(\mathbb Q_2(i)\) factorization/valuation normal form for the E1 pair and master-condition Gaussian integers, inspired by Asiryan's third-polynomial paper.
3. **Kummer branch:** compare the quarter-triangle square system with E1 and see whether the product-only gcd bridge excludes the rank-one pattern by an elementary argument.
4. **Residual polynomial branch:** use the 22 remaining third-polynomial factor partitions as a target list, not as 22 independent brute-force searches; look for one additional local condition that collapses several partitions.
5. **Fixed-slice methods:** borrow the genus-two quotient/Mordell–Weil sieve/QC workflow only for a specific fiber with an exact map and a certified rank/height computation.

## 5. Source registry and evidence discipline

All named works above have been added to \`research/sources.json\` with explicit evidence labels. The incorrect previous identifier for Asiryan's third-polynomial paper has been corrected from 2611.01009 to **2611.10012**. The source registry now has 44 records and the claim database has 57 entries. Claims in this note that concern external results remain classified as reported/unverified unless the cited work is peer reviewed or the exact proof has been independently reconstructed in this repository.


## 6. Additional AMRAL PITC package comparison (R23–R26)

A targeted search of the AMRAL package collection found three relevant releases not yet fully represented in the source map:

- **R23 (2026-11-21):** Gaussian source completeness, exact gcd profiles, zero-index valuation exceptions, and a three-even-leg bridge for the \(g=p^2q^2\) slice. The package page, manifest, and README were inspected; the full paper/code were not independently audited in this pass. Its own README says the 179-class exclusion is a proof candidate and Lean is not kernel-verified.
- **R25 (2026-11-21):** two independent Gaussian/Euclid source-coverage routes, 30 ordered prime-pair checks, 384 parity residues, and a correction to an earlier overstrong fixed-odd-edge normalization interface. Page/manifest/README inspected; full paper/code not independently audited. Lean is authored but uncompiled; the 179-class exclusion remains a candidate.
- **R26 (2026-11-21):** the visible Chinese paper text was read. It proves the elementary parity normalization for an odd space diagonal: exactly one odd edge; after relabelling, both even edges are divisible by 4; their 2-adic valuations differ by at least 2; one is divisible by 16. It also checks all 4096 mod-16 edge residue triples. This duplicates the mathematical content of our existing M-03 parity lemma, so it is **not a new repository theorem**. The package explicitly says its Lean code is uncompiled and that the package host has not independently rerun it.

The useful lesson is methodological: R25's correction warns against fixing the odd edge before a valid permutation/canonicalization theorem is established. Our cross-gcd and derived-triangle notes use \(A\) as the unique odd edge only after the odd-space-diagonal parity lemma; they must retain that hypothesis and must not silently assume an arbitrary input ordering. R23's zero-index valuation exceptions and source-completeness certificates are promising comparison targets for the E1 Gaussian source allocations, but their full paper and code still need direct audit before borrowing a theorem. The three records are registered as SRC-AMRAL-R23, SRC-AMRAL-R25, and SRC-AMRAL-R26.


The same package series continues through R27–R30:
- **R27:** reports an exact modulo-16 iff for the parity-normalized edge pattern, with 384 of 4096 residue triples surviving. The Lean bridge is explicitly uncompiled. This is a finite local classification, not an integer-solution theorem.
- **R28:** gives two elementary proofs that equal positive Pythagorean legs are impossible and finite-modulus pseudowitnesses showing that congruence modulo \(2^k\) need not lift to exact equality. The no-equal-legs result is weaker than our M-03 valuation-gap lemma; the pseudowitnesses are a useful guardrail against promoting finite residue sieves to global proofs.
- **R29:** reports a unique binary canonical normalization for positive Pythagorean triples and the general 2-adic valuation gap. This is a promising normalization interface for the three derived triangles: the next comparison is whether its unique binary factors identify cross-triangle gcds among \(m_i,n_i,m_i+n_i\). Its Lean kernel was not run.
- **R30:** contains another no-equal-legs Lean candidate but reports pre-step CI runner failures and no kernel pass.

For R27–R30 only the package pages and README-level summaries were inspected in this pass; their complete mathematical papers and code were not independently replayed. The series repeatedly distinguishes paper claims, Python certificates, and uncompiled Lean candidates. These four sources are registered as SRC-AMRAL-R27 through SRC-AMRAL-R30.


## Expanded bibliography cross-reference

The expanded, bibliography-mined survey is now maintained in [EXPANDED_LITERATURE_BIBLIOGRAPHY_2026-12-09.md](EXPANDED_LITERATURE_BIBLIOGRAPHY_2026-12-09.md). It adds classical parameterization and divisibility literature, Top–Yui's full historical/geometric reference map, semi-perfect cuboid and K3/Kummer antecedents, number-field constructions, modern search algorithms, and general Chabauty/Mordell–Weil/K3 method references. The canonical registry contains 53 deduplicated source records. This note remains the cross-paper mathematical synthesis; the expanded bibliography is the broad source catalogue.


## Second-wave primary-source sweep

A further primary-source pass is recorded in [SECOND_WAVE_LITERATURE_SWEEP_2026-12-09.md](SECOND_WAVE_LITERATURE_SWEEP_2026-12-09.md). It materially expands the historical derived-cuboid chain and the modular/K3 geometry bibliography, and corrects the novelty map: pairwise-product derived-cuboid transformations and the Eulerian derived-family exclusions are prior art. The structured source registry now contains 87 distinct records.


## Cipollini 2026: genus-five curve and correlated Kummer halves

Cipollini's arXiv:2609.14526 closes the 968 fibers complementary to Peschmann's 1,072, for all 2,040 admissible \((m,n)\) pairs with \(m\le100\). It remains bounded. Its direct genus-five curve \(y_U^2=\tau^2+U^2,\ y_V^2=\tau^2+V^2,\ y_W^2=\tau^2+W^2\) maps to three pairwise split elliptic quotients and a fourth three-factor quotient; the associated four points have explicit, correlated halves and trivial 2-Kummer images. The exact physical-coordinate crosswalk is \((\tau,y_U,y_V,y_W)=(UB/A,UE/A,UG/A,UD/A)\). M-25 then translates to \(N_1\mid U_1U/g,\ N_2\mid V_1U/g,\ N_3\mid U_1V/g\). See GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md. The paper's p-adic height completeness relies on an all-order tail bound in a companion package; our repository has not independently audited that proof or replayed the package.
