# Literature synthesis: genus-three descent, master-tuple fibrations, Gaussian blockers, and symmetry

**Date:** 2026-12-10  
**Branch:** \`research/internet-update-2026-12-09\`  
**Scope:** primary-source reading and cross-program translation. This note adds no global nonexistence claim. External computational and preprint results are labeled by their actual scope.

## Executive synthesis

The most useful literature methods now line up with four layers already present in this repository:

1. **Physical support layer:** the six pairwise gcd atoms, their \(K_4\) incidence matrix, the M-22 six-observation reconstruction, and the M-23–M-25 prime-to-torsion-index allocation.
2. **Primitive Euler-brick layer:** the two Euclidean Pythagorean pairs and the master tuple \((a,b,m,n)\), including the E1 normalizations and their gcd split.
3. **Residual square-condition layer:** the space-diagonal norm \(f_1\), its Gaussian factorization, and the question whether it is a square.
4. **Curve/arithmetic layer:** genus-three curves, their three elliptic quotients, Kummer characters, 2-descent, and Mordell–Weil fiber computations.

The literature's strongest practical lesson is to preserve the distinctions between these layers. A prime dividing the squarefree congruent invariant \(N\), a prime in a physical gcd atom, a prime dividing a master-tuple parameter, and a prime blocking the E1 norm are not interchangeable classes of primes.

---

## 1. Peschmann: the master-tuple fiber and genus-three curve

Sources:
- René Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328.
- René Peschmann, *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072.

### 1.1 The master-tuple reduction

The fiber paper states a structural reduction: every primitive Euler brick has a standard master-tuple representation, after the unique odd edge is selected and the two face-diagonal partners are ordered. The master tuple consists of two coprime Euclidean pairs \((a,b)\), \((m,n)\), with the usual order and parity conditions. The first two face-diagonal square conditions are automatic from this parametrization; the master-hit condition imposes the remaining face-diagonal square.

The remaining perfect-cuboid condition is encoded by the additional norm
\[
 f_1=(W_1U_2)^2+(U_1V_2)^2,
 \quad U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
 \quad U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2.
\]
The primitive edge triple in the paper is
\[
 X=U_1U_2/g,\quad Y=V_1U_2/g,\quad Z=U_1V_2/g,
 \qquad g=\gcd(U_1,U_2),
\]
up to the declared coordinate convention. The final space-diagonal condition is equivalent to \(f_1\) being a square (the actual scaled norm for the primitive brick is \(f_1/g^2\)).

**Borrowed progress.** This is a completeness result for the primitive Euler-brick parametrization, not merely a family of examples. It gives a common parameter space on which our physical gcd atoms, the \(N_i\) partition, and E1 factors can be expressed. It is the right place to attempt the still-open translation
\[
 (u,v,e,q_A,q_B,q_C;\ N_1,N_2,N_3)
 \longrightarrow
 (a,b,m,n;\ U_i,V_i,W_i;\ g,q_A,q_B,q_C).
\]
Do not assume this map is already established: the present repository has several master-tuple gcd identities, but the complete M-25 prime-to-\(N_i\) dictionary has not yet been derived.

### 1.2 Genus-three reduction and its elliptic quotients

The companion paper reduces the simultaneous square conditions to the genus-three family
\[
 C_A:\quad w^2=\lambda^8+A\lambda^4+1.
\]
It identifies a Klein-four involution structure and three elliptic quotients; the Jacobian is isogenous to the product of those three elliptic curves. This is important because the original problem is not simply one elliptic curve: the three quotient curves retain different involution/coordinate information.

On one distinguished elliptic quotient \(E_A\), the paper uses
\[
 f(P)=\frac{2y(P)}{(x(P)-2)(x(P)+2)}
\]
and computes its divisor
\[
 \operatorname{div}(f)=(T_1)-(T_2)-(T_3)+(O).
\]
It then defines the associated Kummer character. The character is nontrivial on the indicated rational 2-torsion points and on every rational 4-torsion point in the generic torsion configuration. Translation by selected 2-torsion points changes the square class of \(f(P)\), and the 4-torsion divisor argument prevents simultaneous square values across the relevant translates.

The 2-descent is recorded by three square classes \((\delta_1,\delta_2,\delta_3)\), attached to the roots \((-A,2,-2)\) of the cubic. Two especially useful consequences are:
- if \(\delta_3=1\), then \(f(P)\) has square class \(2\), so it cannot be a rational square;
- if an odd prime divides \(\delta_3\), it must divide \(\delta_1\) or \(\delta_2\).

The second statement is a local support implication arising from the even valuation of \(y^2=(x+A)(x-2)(x+2)\). It is not a theorem about our six physical atoms yet.

**Repository crosswalk.** The three \(\delta_i\) are a natural new target for the six-atom valuation matrix. For a prime \(p\), the current matrix records the parity support of \(p\) among the six gcd atoms; M-24/M-25 then select a unique \(t_i\) in the all-odd rank-two T branch. The Peschmann descent records parity of valuations of \(x+A,x-2,x+2\). The missing mathematical object is an explicit rational map from the master-tuple elliptic quotient coordinates to our half-angle \(t_i\) or to the six atom valuations. Until this is constructed, the similarity between “one selected torsion index” and “one of three descent coordinates” is a research analogy, not an identification.

**Concrete next calculation.** Pull back the three functions \(x+A,x-2,x+2\) along the master-tuple map; compute their divisors on the relevant genus-three curve and evaluate their orders along the six physical atom divisors. This would give a divisor-incidence matrix analogous to M-22, but over \(\mathbb Z\) or \(\mathbb F_2\) with geometric multiplicities. Compare its row space with the existing six-observation matrix.

### 1.3 Bounded fiber theorem

The 1,072-fiber paper proves a conditional-on-fiber criterion: if one of two elliptic quotients has rank zero and an explicit lift count of rational points to the genus-three fiber is exactly the eight known degenerate points, then the fiber has no nondegenerate rational point. It reports 1,072 verified fibers with \(\max(m,n)\le100\). A later paper by Ricky Cipollini reports eliminating the 968 remaining admissible fibers in the same bounded range, giving a combined census of 2,040 fibers.

This is significant borrowed progress, but its scope is bounded: it does not exclude master tuples with larger \((m,n)\). It also does not imply that a rank-zero specialization proves generic rank zero; specialization direction and injectivity must be checked exactly.

**Repository action.** Treat these papers as a completed bounded-fiber frontier, not as an unfinished search task. Do not repeat the \(m,n\le100\) census. Use their fiber equations and lift-count criterion as a template for any new fibers outside that range, and record the exact rank certificate and lift count for each new fiber.

---

## 2. Peschmann: exponent-one blockers and Mordell–Weil generation

Source: René Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573.

### 2.1 The exponent-one statement is a conjecture

For each master-hit the paper considers
\[
 f_1=(W_1U_2)^2+(U_1V_2)^2.
\]
A blocker is a prime \(\ell\mid f_1\) with odd valuation. The proposed universal strengthening says that there is always a blocker with
\[
 v_\ell(f_1)=1
\]
and with \(\ell\) coprime to all 29 listed canonical expressions in the master parameters. This is explicitly a conjecture. It is empirically verified on 151,575 fully factored master-hits, not proved for all master-hits. The paper also gives counterexamples to two tempting strengthenings: the largest outside-parameter prime need not be a blocker, and the smallest outside-parameter blocker need not have exponent one.

### 2.2 Gaussian interpretation

The blocker primes are precisely the relevant split primes \(\ell\equiv1\pmod4\) for which the two conjugate Gaussian valuations of the sum-of-two-squares representation are unequal modulo 2. This is the right arithmetic language: a rational sum of two squares is a rational square only if the valuations in the Gaussian factors meet the required parity condition at every split prime.

**Crosslink to the atom work.** Our \(q_A,q_B,q_C\) are supported on primes \(1\bmod4\), and the six atoms partition the prime support of the pairwise length gcds. The M-25 theorem assigns each odd \(p\mid N\) to one physical edge factor \(N_i\). The E1 blocker \(\ell\), however, is required to avoid every canonical master-parameter expression. Thus a universal blocker would be an *external* prime relative to the master parameter support, whereas the \(N_i\) are *internal* primes forced into \(A,B,C\). These are complementary prime populations, not the same set.

A useful conjectural bridge is to factor the E1 Gaussian summands into the same signed Euclid factors used in the repository's E1 gcd split, then ask whether the \(N_i\)-support partition constrains which Gaussian conjugate can carry the odd valuation. No such implication is proved here.

### 2.3 Mordell–Weil generation

For fixed coprime \((m,n)\), the master-hit condition is a genus-one quartic
\[
 H_{m,n}:\quad s^2=V_2^2t^4+(4U_2^2-2V_2^2)t^2+V_2^2,
 \qquad U_2=m^2-n^2,\quad V_2=2mn,
\]
with \(t=a/b\). A quartic-to-Weierstrass map gives an elliptic curve \(E_{m,n}\) and a rational function \(\tau\) returning \(t^2\). Rational points for which \(\tau(P)\) is a positive rational square yield master-hits. The paper uses bounded Mordell–Weil combinations to generate more Euler bricks.

**Borrowed computational method.** This gives a reproducible way to expand the Euler-brick/master-hit dataset beyond classical parameter scans: enumerate points on \(E_{m,n}\), test \(\tau(P)\) exactly, lift to \((a,b)\), and certify all gcd and square conditions by integer arithmetic. The repository should not import the paper's empirical E1 conjecture as a theorem, but its generator can be used to produce stress tests for our six-atom and M-25 predictions.

### 2.4 New experiment suggested by the literature

For every fully factored master-hit in the external database (or a reproducible subset):
1. reconstruct the physical edges and diagonals;
2. compute \(u,v,e,q_A,q_B,q_C\) exactly;
3. compute the six parity observations from M-22;
4. compute the M-25 torsion-index label where its hypotheses apply;
5. compute all 29 canonical master expressions and the E1 blocker set;
6. record whether the E1 blocker is coprime to all six atoms and to \(N_1N_2N_3\), and whether its Gaussian conjugate valuation pattern correlates with the selected \(t_i\).

This is a data experiment, not a proof of the universal blocker conjecture. It could falsify an overstrong proposed bridge quickly.

---

## 3. Sharipov: \(S_3\)-symmetry and multisymmetric factor equations

Source: Ruslan Sharipov, *Perfect Cuboids and Multisymmetric Polynomials*, arXiv:1205.3135.

The cuboid equations are invariant under permutation of the three edge coordinates, i.e. an \(S_3\)-action. Sharipov organizes the edge triple and face-diagonal triple as two rows of a \(2\times3\) array and uses multisymmetric polynomials under simultaneous column permutation.

Among the displayed factor equations are
\[
(e_{[1,0]})^2-2e_{[2,0]}-D^2=0,
\]
\[
(e_{[0,1]})^2-2e_{[0,2]}-2D^2=0,
\]
and the cubic relation
\[
2e_{[1,2]}+6e_{[3,0]}-2e_{[0,1]}e_{[1,1]}
+e_{[1,0]}e_{[0,1]}^2+3e_{[1,0]}D^2-e_{[1,0]}^3=0.
\]
These are symmetric consequences of the full cuboid equations, not replacements for them.

**Connection to the repository's matrix representation.** The M-22 decoder currently chooses an \(A\)-star basis: it singles out two atoms incident to \(A\), then uses one opposite-edge parity. This is efficient and minimal, but not manifestly \(S_3\)-equivariant. Sharipov's symmetry suggests a systematic companion construction:
- apply all six permutations of \(A,B,C\) to the M-22 observation basis;
- record the induced permutation matrices on the six atom coordinates;
- verify that each permuted basis gives an inverse decoder;
- compute the common invariant and orbit decomposition of the observation rows;
- compare the resulting invariant rows with the multisymmetric polynomial equations.

The first three checks are finite linear algebra and should be executable. The final comparison is a new algebraic problem: express the multisymmetric invariants in terms of atom products and master-tuple factors. This may reveal symmetric combinations that are invisible in the chosen \(A\)-star coordinates.

Do not claim Sharipov's factor equations already imply M-25 or E1; they are polynomial identities under the \(S_3\)-action, whereas M-25 is a branch-specific valuation theorem.

---

## 4. Top–Yui: keep the cuboid surfaces separate

Source: Jaap Top and Noriko Yui, *Congruent number problems and their variants*, MSRI Publications 44 (2008), 613–640.

The survey distinguishes:
- the full seven-coordinate projective cuboid surface, retaining all three face diagonals and the body diagonal;
- a six-coordinate semi-perfect variant retaining two face diagonals and the body diagonal, but relaxing the third face diagonal;
- a different six-coordinate semi-perfect variant retaining all three face diagonals while relaxing the body diagonal.

For the first semi-perfect variant, a sequence of birational transformations leads to
\[
 u^2=(s^2t^2+1)(s^2+t^2),
\]
and then to a Kummer surface built from a product of 2-isogenous elliptic curves. For the second variant, the survey records an elliptic fibration
\[
 y^2=x(x+4t^2)(x+(1-t^2)^2)
\]
and a Kummer description over \(\mathbb Q(\sqrt2)\), together with a rank-two section in the indicated setting.

**Borrowed lesson.** Every surface or K3 model in this repository should carry an explicit “relaxed coordinate” label and an explicit birational map from the original variables. Similar-looking Kummer equations do not establish that two models are the same. The useful next step is to compare the branch divisors and function fields of our product-only auxiliary surfaces with these two semi-perfect models. If they differ, record the non-equivalence rather than forcing a false identification.

---

## 5. Tou: rational-cuboid parametrizations and the Euler-brick layer

Source: Erik R. Tou, *Parameterizations for Rational Cuboids and Pyramids*, *Mathematics Magazine* (published online 2025-09-29), DOI 10.1080/0025570X.2025.2540251.

Tou surveys Saunderson's 1740 parametrization and later rational-cuboid constructions, then synthesizes these with an elliptic-curve approach and generalizes to Euler pyramids. A rational cuboid here means rational edges and rational face diagonals; the body diagonal is not required to be rational.

**Repository use.** This is a parameterization/identification source, not a perfect-cuboid obstruction. It should be mined to:
1. identify which classical rational-cuboid families are already represented by the two Euclidean pairs in the master tuple;
2. identify whether Tou's elliptic curve is birational or isogenous to the master-hit fiber \(H_{m,n}\);
3. track exceptional parameters and degenerate points in the rational maps;
4. express the final body-diagonal square condition in the same normalization as \(f_1\).

The publisher abstract confirms the article's scope, but the full article formulas have not been independently transcribed and checked in this repository. No formula-level equivalence is asserted here.

---

## 6. Ramsden–Sharipov: earlier 2- and 3-descent is prior art

John Ramsden and Ruslan Sharipov, *Two and three descent for elliptic curves associated with perfect cuboids*, arXiv:1303.0765, studies two parametric families of elliptic curves arising from rational perfect cuboids and discusses rank calculations by 2- and 3-descent.

This prevents us from describing descent on cuboid-associated elliptic curves as a new idea. The new work must be the exact translation of the current atom/torsion data into a specific descent map, local image, or Selmer restriction. In particular, the three descent coordinates in Peschmann's later model should be compared with the earlier two-family 2-/3-descent models before any novelty claim is made.

---

## 7. Prior-art boundaries and research tasks

| Literature idea | What can be borrowed now | What it does not establish |
|---|---|---|
| Peschmann genus-three/Kummer reduction | Three elliptic quotients; divisor/Kummer character; explicit 2-descent support rules | No global nonexistence; some descent classes remain |
| Peschmann fiber theorem + Cipollini | Rigorous fiber rank/lift-count strategy; completed \(m,n\le100\) frontier as reported | No result for all larger fibers |
| Peschmann exponent-one blocker | Gaussian valuation language; 29-parameter coprimality target; Mordell–Weil generator | Universal blocker is a conjecture supported by finite data |
| Sharipov multisymmetric equations | \(S_3\)-equivariant organization and polynomial factor identities | No direct valuation allocation or E1 theorem |
| Top–Yui K3/Kummer models | Explicit models of two distinct semi-perfect problems | Neither model is automatically the full cuboid surface |
| Tou parameterization synthesis | Identify/reconcile rational-cuboid parameterizations and elliptic fibers | Does not impose the body-diagonal condition |
| Ramsden–Sharipov descent | Prior-art baseline for 2-/3-descent on cuboid elliptic families | Does not automatically give our six-atom local map |

### Prioritized new work

1. **Build the divisor-incidence bridge.** Pull back Peschmann's \(\delta_i\) functions to the master-tuple model and compute their orders along the six atom divisors. This is the strongest route to connect M-22/M-25 to an established descent.
2. **Make M-22 \(S_3\)-equivariant.** Generate all six permuted decoders, compute their orbit structure, and identify symmetric combinations. This is low-cost exact linear algebra inspired by Sharipov.
3. **Audit the E1 blocker against the M-25 prime partition.** Use a factored Master-Hit dataset, but distinguish conjectural universal statements from verified finite observations. Test whether a blocker prime can ever coincide with an atom prime or a prime of \(N_i\).
4. **Reproduce selected master-hit fibers.** Start with a few \((m,n)\) fibers outside the already completed bounded census; use exact elliptic arithmetic and publish lift-count certificates.
5. **Parameterization equivalence.** Compare Tou's rational-cuboid elliptic parameterization to \(H_{m,n}\) by explicit birational maps and exceptional-divisor analysis.
6. **K3 model identity audit.** Compare branch divisors and function fields before identifying any repository surface with a Top–Yui semi-perfect Kummer model.

## Evidence discipline

- Peschmann's master-tuple and fiber statements are reported as theorems in preprints; the bounded fiber scope is explicit. Their full computations have not been rerun by this repository.
- The universal exponent-one blocker is explicitly conjectural despite verification on 151,575 fully factored cases.
- Sharipov's multisymmetric identities are exact polynomial identities.
- Top–Yui is a survey of primary results; distinguish the two semi-perfect models from the full cuboid surface.
- Tou is peer-reviewed, but the full formula-level crosswalk is still open here.
- Ramsden–Sharipov is prior art for elliptic 2-/3-descent.
- No new claim of global perfect-cuboid nonexistence is made.


## 8. S3 orbit of the minimal decoder

Sharipov's (S_3)-symmetry suggests transporting the M-22 observation basis through every permutation of (A,B,C). This is now checked exactly in `s3_equivariant_atom_decoder_audit.py`: all six transported (6\times6) matrices have rank six, and all (6\cdot64=384) atom-vector cases are exhaustively injective. Thus the minimal reconstruction is not tied to the A-star choice; it has a six-element (S_3)-orbit of valid bases. This is an equivariance/robustness result about the linear decoder, not a new cuboid obstruction. See `LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md`.


## 8. Asiryan: exact identification of the three points and rank obstruction

Sources:
- Valery Asiryan, *On the Rank Condition for Perfect Cuboids*, arXiv:2610.10643.
- Valery Asiryan, *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, arXiv:2609.38650.

### 8.1 The three points are exactly our half-angle parameters

Asiryan defines \(D_N:N\eta^2=t-t^3\), \(E_N:Y^2=X^3-N^2X\), with \(N=\operatorname{sf}(abcg/2)\). For a positive cuboid with edges \(a,b,c\), face diagonals \(d,e,f\), and body diagonal \(g\), the three points have first coordinates
\[
Q_1:\ t=\frac{ag}{de+bc},\quad
Q_2:\ t=\frac{bg}{df+ac},\quad
Q_3:\ t=\frac{cg}{ef+ab}.
\]
Under the repository's labels \(a=A,b=B,c=C,d=E,e=F,f=G,g=D\), these are exactly
\[
t_1=\frac{AD}{EF+BC},\quad
t_2=\frac{BD}{EG+AC},\quad
t_3=\frac{CD}{FG+AB}.
\]
This is an exact identification, not merely a similarity of formulas. It means M-23–M-25 are local prime-by-prime restrictions on the three rational points in Asiryan's positive cuboid configuration on \(D_N\).

In particular, in the all-odd rank-two T branch, for every odd \(p\mid N\), exactly one of the three x-coordinates \(t_i\) is a \(p\)-adic nonunit, and its index agrees with the physical edge factor \(N_i\): \(p\mid N_i\Rightarrow p\mid\) the corresponding one of \(A,B,C\). The rank theorem gives an additional global constraint on the same three points: they generate a subgroup of rank at least two. The M-25 result does not replace this rank theorem; it refines the local support of the three points at each odd prime.

### 8.2 A correction to Paulsen–West matters

Asiryan identifies a gap in Paulsen–West's original rank-one proof: translation by a rational 2-torsion point interchanges the two point sequences only at odd indices, not at even indices. Asiryan supplies the missing parity case using division polynomials, Ingram's primitive-divisor theorem and a positivity lemma. The final rank-at-least-two theorem is unconditional. Therefore cite Asiryan's corrected theorem, not the incomplete intermediate sequence-swap argument in Paulsen–West.

### 8.3 Fixed-squareclass finiteness

Asiryan's second paper proves that for each fixed positive squarefree \(N\), the number \(M(N)\) of positive rational perfect-cuboid similarity classes with that invariant is finite, with a bound exponential in the rank of \(E_N\). It also proves a weighted zero-density statement over squarefree \(N\). This is substantial global distribution information, but it does not bound \(N\), prove that \(M(N)=0\) for every \(N\), or prove that the total number of cuboids across all \(N\) is finite.

**New synthesis with M-25.** Our edge-supported partition \(N_{\rm odd}=N_1N_2N_3\), with \(N_1\mid A,N_2\mid B,N_3\mid C\), is a factorization of the prime support of Asiryan's fixed squareclass invariant, organized by which of the three points \(Q_i\) has nonunit x-coordinate. This makes the atom matrix a local support coordinate system for the positive \(D_N\)-configuration. The exact relation is:
\[
p\mid N_i\quad\Longleftrightarrow\quad v_p(t_i)\ne0
\]
within the all-odd rank-two T branch and for odd \(p\mid N\). The forward edge divisibility is M-25; uniqueness of the nonunit is K-02/M-23–M-25. No statement is made at \(p=2\) or outside that branch.


## 9. Asiryan's Sharipov-polynomial program: local fields plus low-genus curves

The repository already records three successive polynomial papers; their scopes should be read as a ladder of partial irreducibility results, not as one completed cuboid proof.

- **First polynomial, degree 8 (arXiv:2510.11768, v4 dated 2026-11-04).** The paper proves irreducibility of the first Sharipov cuboid polynomial for nonzero integer parameters with \(u^2\ne a^2\). Over \(\mathbb Q(\sqrt2)\), it factors into conjugate quartics; a hypothetical further factorization would yield a rational point on a genus-one quartic whose elliptic model is \(Y^2=X(X-8)(X-9)\), a rank-zero curve of conductor 48. The rational-point calculation then rules out the needed parameter values.
- **Second polynomial, degree 10 (arXiv:2610.25319, v2).** The paper proves irreducibility for coprime positive parameters \(p\ne q\). It reduces possible linear and quadratic factors to rational points and horizontal conjugate pairs on a fixed genus-two curve, and uses a certified Jacobian rank bound plus a rank-one Chabauty–Coleman differential at the prime 3.
- **Third polynomial, degree 12 (arXiv:2611.10012).** A uniform \(\mathbb Q_2\) factorization normal form, Newton polygons, Hensel lifting and a \(\mathbb Q_2(i)\)-norm obstruction exclude 54 of the 76 nontrivial complete degree partitions. Exactly 22 necessary patterns remain. The paper explicitly does not claim those patterns occur or prove full irreducibility.

**Connection to our local matrix.** The degree-12 argument is particularly relevant methodologically: it converts polynomial factorization into a finite local support/degree-pattern problem, using \(2\)-adic valuations and a Gaussian norm obstruction. Our six-atom decoder likewise converts physical gcd data into a finite \(\mathbb F_2\) support vector, while M-24/M-25 lift support to \(p\)-adic valuations. A plausible crosswalk is to express the three Sharipov polynomial factor constants in terms of the six atoms and compare their \(\mathbb Q_2\)- and \(\mathbb Q_2(i)\)-square classes with the M-22 observation rows. This remains a proposed calculation; the polynomial factorization normal form is not a direct theorem about the M-25 \(N_i\).

The first and second polynomial results use low-genus arithmetic (rank zero on a genus-one quotient; rank-one Chabauty on genus two), while Peschmann's final square condition leads to a genus-three curve and three elliptic quotients. This suggests an efficient strategy: use the lower-genus polynomial models to eliminate parameter subfamilies before invoking the more expensive genus-three/Mordell–Weil fiber machinery. The exact parameter maps and exceptional loci must be checked before combining these methods.


## 10. Cipollini's genus-five curve and correlated Kummer halves

Source: Ricky Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526v1. The paper closes the 968 fibers complementary to Peschmann's 1,072, giving a reported complete exclusion of the 2,040 admissible fibers with \(m\le100\). It remains a bounded-fiber theorem; the variable Euclid pair \((a,b)\) is unbounded even on a fixed \((m,n)\)-fiber.

The most portable borrowed construction is the genus-five curve
\[
C_{U,V,W}:\quad y_U^2=\tau^2+U^2,\quad y_V^2=\tau^2+V^2,\quad y_W^2=\tau^2+W^2,
\]
together with four split elliptic quotients \(E_{UV},E_{UW},E_{VW},E_\Sigma\). A positive point gives explicit halves \(Q_{ij}\) and \(Q_\Sigma\) of the corresponding elliptic points. Consequently all four points have trivial 2-Kummer images, but their halves are correlated through the same \((\tau,y_U,y_V,y_W)\). This is stronger than treating four elliptic quotient rank calculations independently.

### Exact physical-coordinate crosswalk (M-26)

For the repository's master tuple,
\[
A=U_1U/g,\quad B=V_1U/g,\quad C=U_1V/g,\quad
E=W_1U/g,\quad G=\sqrt M/g,\quad D=\sqrt{F_{\rm master}}/g,
\]
Cipollini's coordinates are exactly
\[
(\tau,y_U,y_V,y_W)=\left(\frac{UB}{A},\frac{UE}{A},\frac{UG}{A},\frac{UD}{A}\right).
\]
This is checked by direct substitution and the face-diagonal equations. It identifies the genus-five point with physical ratios in our notation. M-25's partition \(N_{\rm odd}=N_1N_2N_3\), \(N_1\mid A,N_2\mid B,N_3\mid C\), therefore becomes
\[
N_1\mid U_1U/g,\quad N_2\mid V_1U/g,\quad N_3\mid U_1V/g.
\]
The prime-to-index information is now in the same coordinate system as Cipollini's curve, but no pullback theorem from the six atom divisors to the elliptic halves has been proved.

See GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md for the exact formulas, all four doubling points and halves, the Kummer interpretation, fiber-method breakdown, reproducibility caveat, and next calculations.

### What is not imported as a theorem here

The \(m\le100\) fiber census is recorded as an external preprint theorem claim, not a global result and not independently rerun by this repository. The paper's p-adic height sieve relies on an all-order coefficient bound whose derivation is assigned to a companion-package proof file. The package's zip artifact and its all-order proof have not yet been independently inspected or replayed here. Preserve this audit gap; do not overstate the fiber theorem or its computational verification.


### 8.4 The corrected rank-one proof, in reusable form

The key gap in Paulsen–West is not the final rank statement but the sequence reduction: translating the base point \(G\) by 2-torsion \(T\) exchanges the two positive-abscissa sequences only at odd indices. At even indices the two entries remain in their original sequence classes. The correction matters because the parity pattern with two \(B\)-entries, one at an odd index and one at an even index, is not removed by the original global-swap assertion.

Asiryan first proves the geometric positivity lemma
\[
\boxed{\sigma_1Q_1+\sigma_2Q_2+\sigma_3Q_3\ne S
\quad\text{for every }\sigma_i\in\{\pm1\}.}
\]
If such a signed sum equalled \(S\), the corresponding degree-zero divisor would be principal. Riemann–Roch on \(D_N:N\eta^2=t-t^3\) gives a function of the form \(\eta-\alpha t^2-\beta t\), with \(\alpha\ne0\). Substitution produces a cubic whose roots are the three positive parameters \(t_i\). Vieta gives \(s_2=\beta^2/\alpha^2=1\), so \(\beta=\pm\alpha\). The case \(\beta=\alpha\) forces \(s_1<0\); the case \(\beta=-\alpha\) forces \(s_1+s_3=2\), contradicting
\[
(1-t_1)(1-t_2)(1-t_3)=1-s_1+s_2-s_3>0.
\]
Multiplicity is included, so no distinctness assumption is needed.

Assuming the subgroup generated by \(Q_1,Q_2,Q_3\) has rank one, choose a generator \(G\) of the saturation of that subgroup and write each \(Q_i=[k_i]G+R_i\) with rational 2-torsion \(R_i\). After the valid division-polynomial exclusions and parity-preserving index halving, the only remaining pattern can be normalized as
\[
Q_1=[a]G,\quad Q_2=[b]G+T,\quad Q_3=[c]G+S+T,
\qquad a,b\text{ odd},\ c\text{ even}.
\]
Removing the torsion translations from the compatibility equation gives
\[
X_aX_b+X_aX_c-X_bX_c+N^2=0,
\]
where \(X_k=X([k]G)\) on \(E_N:Y^2=X^3-N^2X\). Let \(m=\max(a,b,c)\). Since \(X(G)<0\), Ingram's primitive-divisor theorem supplies a prime \(p\nmid2N\) at which the reduction of \(G\) has exact order \(m\). The valuation of the displayed identity then forces
\[
m=b\implies b=a+c,\qquad
m=c\implies c=a+b.
\]
Substituting either additive relation back into the original positive-point configuration gives one of the forbidden signed sums equal to \(S\), contradicting the Riemann–Roch positivity lemma.

This is a clean reusable proof architecture: (i) correct parity bookkeeping for 2-torsion translations, (ii) division-polynomial leading terms to reduce sequence patterns, (iii) a primitive denominator prime at the largest index, and (iv) a geometric positivity contradiction. The conclusion is that the three cuboid points generate a subgroup of rank at least two; it does not say the subgroup has rank exactly two. Thus our rank-two Kummer table is a refinement of one possible remaining case, not a complete treatment of every configuration allowed by Asiryan.

