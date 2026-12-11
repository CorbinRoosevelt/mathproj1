# Literature sweep and master-tuple bridge audit (2026-12-09)

## Scope and status discipline

This note records a literature-first sweep of the perfect-cuboid problem and the first concrete algebraic bridge extracted from it. It distinguishes proved theorems, bounded computations, conjectures, and exploratory/AI-assisted material. None of the sources below proves unrestricted nonexistence.

## High-value sources and what to borrow

### 1. Complete primitive master-tuple reduction

René Peschmann, *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072.

- Theorem 2.4: every primitive Euler brick has a unique standard master tuple (up to the stated face-label swap), with one odd edge X, and normalized edges
  \[
  X=U_1U_2/g,\quad Y=V_1U_2/g,\quad Z=U_1V_2/g,\quad g=\gcd(U_1,U_2).
  \]
- The master condition is M=(V_1U_2)^2+(U_1V_2)^2 square.
- The perfect condition is f_1=(W_1U_2)^2+(U_1V_2)^2 square.
- Theorem 4.5 excludes 1,072 explicit (m,n)-fibers with max(m,n)≤100, using rank-zero elliptic quotients and torsion-intersection counts. It is a bounded-fiber theorem, not a global result.
- The paper supplies a complete parametrization bridge, so the master-tuple framework is not merely an experimentally broad subfamily.

Borrowed tools: explicit elliptic quotients of genus-three fibers; torsion-intersection bounds; rank-zero certification via 2-descent or exact modular-symbol evaluation of L(E,1)/Ω_E, then modularity + Kolyvagin (with semistability/Manin-constant hypotheses checked); exact lift counts for rational torsion points.

### 2. Genus-three / Kummer / 2-descent route

Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328.

- Reduces the two simultaneous square conditions to C_A: w²=λ⁸+Aλ⁴+1, genus 3.
- The Klein-four action gives three elliptic quotients and an isogeny decomposition of the Jacobian (Kani–Rosen).
- A Kummer character on a distinguished elliptic quotient is nontrivial on 4-torsion; 2-descent excludes specified squareclasses.
- The paper explicitly leaves descent classes uncovered. Its finite parameter computation is not a global theorem.
- It points to a genus-five covering curve, whose rational points are finite by Faltings, but finiteness alone does not identify them.

Borrowed tools: quotient-by-involutions/Jacobian splitting, Kummer characters, explicit 2-descent, rank-zero specializations plus Silverman specialization where injectivity is certified, and genus-five covering curves.

### 3. Exponent-one blockers and the sharp residual E1 problem

Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks*, arXiv:2605.00573.

- For a Master-Hit, f_1=(W_1U_2)^2+(U_1V_2)^2 must be a square for a perfect cuboid.
- The universal exponent-one blocker statement is explicitly Conjecture 4.1, not a theorem. It is verified on 151,575 fully factored Master-Hits; 1,284,670 generated Master-Hits were checked to be non-perfect by exact integer arithmetic.
- Lemma 4.13 removes the common gcd:
  \[
  f_1=g_0^2(\xi^2+\eta^2),\quad
  g_0=\gcd(W_1U_2,U_1V_2),\quad \gcd(\xi,\eta)=1.
  \]
- Conjecture 4.14 (E1) says ξ²+η² is never a square, equivalently the coprime pair (ξ,η) is never a Pythagorean leg pair.
- Proposition 4.15 shows E1 implies the weaker basis blocker conjecture and hence no perfect cuboid within the Master-Hit class.
- The paper itself identifies the stalled step: combine the master condition M=square with hypothetical Pythagoreity of (ξ,η), and derive a contradiction from the parameter coprimalities; a height/discriminant estimate on the elliptic fiber is suggested but not supplied.

This is the cleanest direct arithmetic target found in this sweep. Since Peschmann's April reduction theorem identifies all primitive Euler bricks with master tuples, a proof of E1 for all Master-Hits would settle the full problem. The E1 statement remains conjectural.

### 4. Completion of the bounded fiber list

Ricky Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526.

Together with Peschmann's 1,072 fibers, this eliminates all 2,040 admissible fibers with max(m,n)≤100. The paper uses rank-zero/covering arguments for most fibers and stronger local-global sieves for the last cases, including p-adic height and quadratic Chabauty machinery. This is still bounded in the master parameters.

Borrowed tools: quadratic Chabauty, p-adic height sieves, explicit genus-five models, and local-global covering obstructions. Do not spend effort reproving the 2,040 bounded fibers.

### 5. Congruent-number elliptic curve route

Valery Asiryan:
- *On the Rank Condition for Perfect Cuboids*, arXiv:2610.10643: corrects a gap in the Paulsen–West rank argument and proves that the three associated points generate rank at least two.
- *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, arXiv:2609.38650: for each fixed squarefree invariant N, finitely many cuboid similarity classes occur; gives a rank-dependent quantitative bound and weighted zero-density result. This is unconditional and covers all ranks, but does not give M(N)=0, a total bound over N, or nonexistence.

Borrowed tools: positive-angle identity on the real compatibility surface; exclusion of positive-dimensional real abelian cosets; Mordell–Lang; quantitative Mordell–Lang; Smith's quadratic-twist rank-moment results. The independent reconstruction is already recorded in ASIRYAN_FIXED_N_FINITE_FIBER_METHOD_AUDIT_2026-12-09.md.

Paulsen–West, *On perfect cuboids and CN-elliptic curves*, Houston J. Math. 48 (2022), pp. 227–240, is the foundational correspondence. Ramsden–Sharipov, arXiv:1303.0765, develops 2- and 3-descent for the associated elliptic families.

### 6. Sharipov polynomial irreducibility strand

This is logically complementary: these are intermediate polynomial conjectures, not by themselves a proof of perfect-cuboid nonexistence.

- Asiryan, arXiv:2510.11768, proves irreducibility of the first degree-eight cuboid polynomial P_{a,u} using a fixed genus-one quartic and a rank-zero elliptic curve.
- Asiryan, arXiv:2610.25319, proves irreducibility of the second degree-ten polynomial Q_{p,q}. The key reusable method is rank-one Chabauty–Coleman on a fixed genus-two curve, with a certified Jacobian rank upper bound, an annihilating differential at p=3, and exact residue-disk enumeration. It handles both rational roots and horizontal conjugate pairs.
- Asiryan, arXiv:2611.01009, excludes 54 of the 76 nontrivial degree-partition patterns for Sharipov's third degree-twelve polynomial using a Q_2 normal form, Newton polygons, Hensel lifting, Q_2(i)-norm obstruction, finite-prime valuations, and real-root information. The remaining 22 patterns are only necessary possibilities; full irreducibility remains open.
- Sharipov's original polynomial and S_3-symmetry papers (2012, 2018/2021) explain the three conjectural intermediate formulations.

Borrowed tools: rank-one Chabauty on fixed genus-two curves; symmetric-square/horizontal-pair reductions; local Q_2 factorization constraints; real-root sign constraints. We should check whether any of these polynomial families can be pulled back to the master tuple variables before prioritizing them.

### 7. Surface geometry

Stoll–Testa, *Curves on the surface of cuboids*, Mathematics of Computation, DOI 10.1090/mcom/4238 (peer-reviewed, 2026): explicit full Picard group/Galois module, automorphism group, and classification of all integral curves of degree at most six on the cuboid surface. This is stronger and more reliable than treating the surface merely as a general-type surface.

Sato's *Curves of Genus at Most One on the Perfect Cuboid Surface* is a separate Hexagon-hosted manuscript with future date Dec. 10, 2026 in the source metadata (current project date Dec. 9). It is not an arXiv paper and Hexagon is a repository, not peer review. Its proposed genus-≤1 classification and Bombieri–Lang conditional finiteness remain unverified; prior audit and normalization caveat are in the Sato handoff sections.

### 8. Older and exploratory material

- Top–Yui, *Congruent number problems and their variants*, MSRI Publications 44 (2008), pp. 613–640: survey of congruent-number curves, rational cuboids, K3/Kummer surfaces, elliptic modular surfaces, and modular forms. Useful for historical geometric models and semi-perfect variants.
- Brebner (2018) constructs perfect K-rational cuboids over number fields of every degree n≥2. This does not contradict the rational case, but warns against arguments that silently use only algebraic closure or general number fields.
- Yelle, arXiv:2602.00239, is explicitly exploratory and does not claim a definitive impossibility proof; its rigid cyclic-gluing lemmas apply only with extra symmetric closure assumptions.
- AMRAL/PITC packages (54 rounds, Nov. 2026) contain parity, Gaussian valuation, modular-orbit, and Lean-interface ideas. Their own pages say they are not proofs, Lean is not compiled, and the index site has not independently rerun/reviewed the packages. Treat as grey literature and audit individual lemmas before borrowing.
- Yi Yu, Zenodo 24702719 / aiXiv 2612.00398, claims a prime-cofactor bound on edges. It is explicitly AI-assisted, not human peer-reviewed, and no independent verification is recorded. It is a candidate for later proof audit, not an input to the argument now.

## New exact bridge: split Peschmann's common gcd into three coprime pieces

Use the standard primitive Euclid triples
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
with the usual coprimality and opposite-parity conditions. Put
\[
g=\gcd(U_1,U_2),\quad u=U_1/g,\quad v=U_2/g.
\]
Then u,v are coprime odd integers.

Define two cross-gcds
\[
d=\gcd(W_1,V_2)=\gcd(a^2+b^2,2mn),\qquad
e=\gcd(V_1,V_2)=2\gcd(ab,mn).
\]
The primitive Pythagorean-triple coprimalities give
\[
\gcd(W_1,u)=\gcd(V_1,u)=\gcd(v,V_2)=1,\qquad \gcd(u,v)=1.
\]
Prime-by-prime valuation comparison therefore yields the exact identities
\[
\boxed{\gcd(W_1U_2,U_1V_2)=g\,d,}
\qquad
\boxed{\gcd(V_1U_2,U_1V_2)=g\,e.}
\]
For example, after factoring out g, the first gcd is gcd(W_1v,uV_2); because W_1 is coprime to u, v is coprime to V_2, and u,v are coprime, its prime valuations are exactly those of gcd(W_1,V_2). The second identity is identical with W_1 replaced by V_1.

Consequences:
- d is odd and divides mn; every prime divisor p|d satisfies p≡1 mod 4, since p|a²+b² and p is odd.
- e is even and e=2 gcd(ab,mn).
- gcd(d,e)=gcd(g,d)=gcd(g,e)=1, hence g,d,e are pairwise coprime.
- de|V_2=2mn.

Thus Peschmann's primitive E1 pair can be written more explicitly as
\[
\boxed{\xi=\frac{W_1v}{d},\qquad \eta=\frac{uV_2}{d},\qquad \gcd(\xi,\eta)=1,}
\]
whereas the primitive pair controlling the third-face master condition is
\[
\boxed{\mu=\frac{V_1v}{e},\qquad \nu=\frac{uV_2}{e},\qquad \gcd(\mu,\nu)=1.}
\]
The master condition is μ²+ν² square; the perfect-cuboid condition is ξ²+η² square. The two gcds d,e are coprime and divide the same even factor V_2, with d odd and e even.

If both square conditions hold, write
\[
\mu^2+\nu^2=M_0^2,\qquad \xi^2+\eta^2=D_0^2.
\]
Then the three exact equations
\[
(V_1v)^2+(uV_2)^2=(eM_0)^2,
\]
\[
(W_1v)^2+(uV_2)^2=(dD_0)^2,
\]
\[
(eM_0)^2+(U_1v)^2=(dD_0)^2
\]
hold, the third by subtracting the first from the second and using W_1²−V_1²=U_1². This is a useful three-right-triangle chain. It is an exact reformulation, not a contradiction.

An exact integer regression over 10,000 random admissible parameter pairs verified the gcd identities and pairwise-coprimality/divisibility claims; the proof above is elementary and does not depend on the regression.

## Research priority after the sweep

1. Attack Peschmann E1 directly. The new g,d,e split separates the master square's common factor from the space-diagonal square's common factor. Try to force incompatible primitive Pythagorean parametrizations using d|a²+b²,mn, e=2 gcd(ab,mn), de|2mn, and the known g=g_+g_- decomposition.
2. Revisit the exact quartic/elliptic fiber H_{m,n} and the genus-three Kani–Rosen quotients, but use Cipollini's and Peschmann's completed bounded-fiber methods as templates rather than rediscovering them.
3. Check whether Asiryan's rank-one Chabauty method for a fixed genus-two curve can be transported to any residual symmetric-square or covering curve in the master-tuple setting.
4. Keep the rank-two Kummer valuation branches as a complementary independent filter; they do not supersede the global master-tuple and fixed-N methods.
5. Do not use the exponent-one blocker as a theorem. Its proof, or even the weaker E1 statement, is precisely the unresolved bottleneck.


### Sharpening: one shared integer q and a 2-adic separation theorem

Set
\[
\alpha=W_1/d,\qquad \beta=V_1/e,\qquad q=uV_2/(de).
\]
All three are integers because d|W_1, e|V_1, and de|V_2. The two primitive pairs above become
\[
(\xi,\eta)=(\alpha v,e q),\qquad
(\mu,\nu)=(\beta v,d q).
\]
The original first Euclid triple is
\[
(gu)^2+(e\beta)^2=(d\alpha)^2.
\]
If the master condition and the perfect-cuboid condition both hold, we therefore have three primitive Pythagorean triples:
\[
(gu,e\beta,d\alpha),\qquad
(\beta v,dq,M_0),\qquad
(\alpha v,eq,D_0).
\]
The second is the third-face triple; the third is the space-diagonal triple. This is a compact crossed-Pythagorean system with the same v and q in both latter triples.

It also gives a clean proof of the two-adic separation claimed in the AMRAL/PITC R26 grey-literature note, without relying on that uncompiled package. Since the primitive triples (U_1,V_1,W_1) and (U_2,V_2,W_2) have odd U_i and even V_i, their even legs V_1,V_2 are divisible by 4. Let r_i=v_2(V_i). Since e=gcd(V_1,V_2),
\[
v_2(\mu)=r_1-\min(r_1,r_2),\qquad
v_2(\nu)=r_2-\min(r_1,r_2),
\]
because u,v are odd. If M is a square, the coprime pair (\mu,\nu) is a primitive Pythagorean pair. Exactly one leg is even, and that even leg is divisible by 4. Hence
\[
\boxed{|v_2(V_1)-v_2(V_2)|\ge2.}
\]
The normalized primitive edges satisfy Y=vV_1 and Z=uV_2 with u,v odd, so
\[
\boxed{|v_2(Y)-v_2(Z)|\ge2,\quad 4\mid Y,\quad 4\mid Z.}
\]
Thus at least one of the two even edges is divisible by 16. This is an elementary consequence of the standard primitive Pythagorean parametrization and the master condition, not an independent new theorem from the R26 package. It is also consistent with the package's own disclaimer that it does not prove cuboid nonexistence.


## M-41 Gaussian signed-channel crosslink (2026-12-10)

The q_A torsion sign rho_1 is now identified with Peschmann's Gaussian gcd bundle: rho_1=+1 iff p divides G_-=gcd(am-bn,an-bm)=d_{++}d_{--}, and rho_1=-1 iff p divides G_+=gcd(am+bn,an+bm)=d_{+-}d_{-+}. Peschmann 2604.28072 Theorem 2.1 already gives the disjoint product g_+g_-=g; M-41 resolves the four signed subchannels and links them to M-38. Since G_±²|f1, q_A primes have f1 valuation at least two and cannot be generic exponent-one blockers. See GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md.
