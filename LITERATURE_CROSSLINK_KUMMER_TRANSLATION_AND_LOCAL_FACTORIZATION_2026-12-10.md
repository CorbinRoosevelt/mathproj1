# Literature crosslink: torsion-translation characters and local factorization fingerprints

**Date:** 2026-12-10  
**Purpose:** primary-source follow-up driven by M-22 (six-atom decoder), M-23–M-25 and M-32 (prime-to-torsion index and valuation), M-35–M-38 (signed torsion residue), M-41–M-44 (Gaussian channels), and M-45 (E1 parameter descent).  
**Status:** literature synthesis only. No new perfect-cuboid obstruction is claimed.

## 1. Primary papers located and read

1. Valery Asiryan, [Excluding 54 of the 76 Nontrivial Factorization Patterns of the Cuboid Polynomial P_a,b,u(t)](https://arxiv.org/abs/2611.10012), arXiv:2611.10012v1 (4 Nov 2026), 24 pp. Primary HTML read, especially §§2–12 and the exact local Q_2 construction.
2. Valery Asiryan, [Irreducibility of the Cuboid Polynomial Q_p,q(t) via the Rank-One Chabauty–Coleman Method](https://arxiv.org/abs/2610.25319), arXiv:2610.25319v2 (4 Nov 2026). Primary HTML read, including the genus-two curve, rank-one differential, residue-disk argument at 3, and quadratic-factor reduction.
3. René Peschmann, [Quartic reductions and elliptic obstructions for perfect Euler bricks](https://arxiv.org/abs/2604.09328), arXiv:2604.09328v1 (10 Apr 2026), 12 pp. Primary PDF read, especially §§2–7: genus-three/Klein-four quotient, Kummer function and divisor, torsion translation character, 2-descent square classes, and Gaussian norm restriction.
4. Valery Asiryan, [Irreducibility of the Cuboid Polynomial P_a,u(t) via a Rank-Zero Elliptic Curve](https://arxiv.org/abs/2510.11768), arXiv:2510.11768v4 (4 Nov 2026). Primary HTML read through the genus-one quartic and elliptic rank-zero descent. This is a control case: a different first-polynomial specialization, not a full cuboid nonexistence result.

These are preprints unless otherwise indicated. The theorem scopes below are retained; none is upgraded into a theorem about all perfect cuboids.

## 2. Peschmann's Kummer translation character

The genus-three curve is
\[
C_A:\quad w^2=\lambda^8+A\lambda^4+1.
\]
Its Klein-four involutions \(\lambda\mapsto-\lambda\), \(\lambda\mapsto1/\lambda\), and \(\lambda\mapsto-1/\lambda\) give three genus-one quotients. Its Jacobian is isogenous to their product:
\[
J(C_A)\sim E_A\times E_A'\times E_A''.
\]
For the distinguished quotient
\[
E_A:\quad y^2=(x+A)(x-2)(x+2),
\]
the function
\[
f=\frac{2y}{(x-2)(x+2)}
\]
satisfies
\[
f(P)^2=\frac{4(x+A)}{x^2-4}.
\]
The non-degenerate rational-point condition on C_A is equivalent to the existence of P in E_A(Q) for which f(P) is a nonzero rational square other than 1.

The divisor identity is
\[
\operatorname{div}(f)=(T_1)-(T_2)-(T_3)+(O),
\]
where T_1=(-A,0), T_2=(2,0), T_3=(-2,0) are the rational 2-torsion points. Translation defines a square-class character
\[
\chi_f(T)=\left[\frac{f(\,\cdot+T\,)}{f(\cdot)}\right]
\in \mathbb Q(A)(E_A)^*/\mathbb Q(A)(E_A)^{*2}.
\]
Peschmann proves
\[
\chi_f(T_1)=\chi_f(T_2)=[-1],\qquad
\chi_f(T_3)=[1],
\]
and proves \(\chi_f(T_4)\ne1\) for every rational point of order four. The 4-torsion statement follows because the translated divisor has odd coefficients and therefore cannot be twice a divisor.

**Connection to repository:** this is structurally close to treating torsion information as a character-valued label, but it is not the same character as M-35. Peschmann's \(\chi_f\) is a function-field square class under translation by torsion on E_A; M-35 is a prime-local sign obtained from normalized endpoint orientations, and M-41/M-42 identify it with a Gaussian gcd channel. No map between E_A torsion and repository parameters t_1,t_2,t_3 or the three points on E_N has been proved.

A useful comparison target is a character compatibility diagram, not an asserted equality:
\[
\begin{array}{ccc}
\text{physical atom }p &\longrightarrow& \text{signed torsion residue }\rho_i(p)\\
\downarrow && \downarrow\\
\text{descent square classes }\delta_j(p)&\longrightarrow&
\text{translation character }\chi_f(T_j).
\end{array}
\]
The missing arrows require an explicit rational map from master-tuple coordinates to P=(x,y) on E_A, followed by valuation calculations of x-r_j. Until that map is written, the two character systems remain distinct.

### 2.1 The 2-descent support rule

Peschmann's 2-descent class is represented by
\[
\delta(P)=(\delta_1,\delta_2,\delta_3),\qquad
\delta_1\delta_2\delta_3\in\mathbb Q^{*2},
\]
where r_1=-A, r_2=2, r_3=-2, and p|delta_j means v_p(x-r_j) is odd. Thus each odd prime gives an even-parity three-bit vector:
\[
d_1(p)+d_2(p)+d_3(p)=0\pmod2.
\]
There are four formal local patterns: 000, 110, 101, 011.

Two proved restrictions are:
- If delta_3=1, then f(P) is congruent to 2 modulo rational squares, so f(P) is not a rational square.
- If an odd prime p divides delta_3, then p divides delta_1 or delta_2.

The paper's Remark 6.3 reports a stronger parity pattern computationally when both delta_2 and delta_3 are nontrivial, but explicitly says a full p-adic proof is missing. It is not entered as a theorem.

**Matrix crosswalk:** the three-bit descent vector has one linear relation, so its formal dimension is two. M-22 reconstructs six physical atom parities, while M-23–M-25 attach a torsion index to a physical prime support and M-32 supplies a valuation magnitude. A future combined model could append a 2-by-6 descent-pullback matrix D to the atom vector:
\[
\omega_p=(u,v,e,q_A,q_B,q_C)^T,\qquad d_p=D\omega_p.
\]
But no such D is currently justified: x-r_j valuations belong to a point on Peschmann's quotient elliptic curve, not directly to the six physical gcds. Finding or disproving this linear pullback is a concrete research problem.

### 2.2 Gaussian norm filter and the physical diagonal atoms

Peschmann notes that the relevant f_i are norms from Z[i]. A prime p congruent to 3 modulo 4 therefore occurs in each such norm to even exponent automatically; only split primes p congruent to 1 modulo 4 can obstruct a rational square, with the condition expressed through the two conjugate Gaussian-prime valuations.

This meets M-43 at a precise support boundary:
\[
p\mid q_A\text{ or }p\mid q_C\quad\Longrightarrow\quad p\equiv1\pmod4.
\]
So every odd prime in either of these physical diagonal atoms lies in the potentially obstructive split-prime class for a Gaussian norm. This does not say that the same Gaussian integer or norm is involved. M-41–M-44 already give the exact master-tuple Gaussian channels and their q_A torsion-sign allocation; Peschmann's elliptic-quotient Gaussian norms are a separate construction. The new literature question is whether the explicit crossed-triangle roots of -1 from M-43 can be identified with Gaussian prime orientation data in the genus-three quotient after pulling both to master-tuple parameters.

A prime congruent to 3 modulo 4 cannot occur in q_A or q_C, but may occur in other physical atoms; do not extend M-43 to e,q_B,q_C indiscriminately.

## 3. Asiryan's degree-12 polynomial: a separate local square-class machine

Asiryan writes the third Sharipov polynomial as
\[
P_{a,b,u}(t)=F_{a^2,b^2,u^2}(t^2),
\]
where F is a sextic given by a signed sum of three squared cubic expressions. Its root equation can be rewritten
\[
R_A(x)^2+R_B(x)^2=R_U(x)^2,\qquad
R_V(x)=\frac{x-V}{x+V}.
\]
For every prime p and every p-adic root theta of F, the paper proves
\[
v_p(\theta)\in\{2v_p(a),2v_p(b),2v_p(u)\}.
\]
It follows that every monic rational divisor g of F has
\[
g(0)\in\mathbb Q^{*2}\cup-\mathbb Q^{*2}.
\]
This is a global signed-square conclusion assembled from all finite primes, not merely a 2-adic observation.

The Q_2 analysis then splits into three valuation configurations for a,b,u. Depending on the pattern, Newton polygons and Hensel lifting force an even irreducible local factor of degree six or eight, or an even quartic with square constant term. In the equal-valuation cases the paper uses the norm obstruction that -1 is not a norm from Q_2(i) to Q_2. Global reflection symmetry descends the local even factor to an even rational irreducible factor. Combined with a real-root count and signed-square restrictions, this excludes 54 of the 76 nontrivial complete degree partitions of degree 12.

The exact status is important:
- The 54 degree patterns are excluded.
- 22 patterns remain formally compatible with the necessary conditions; their occurrence is not asserted.
- The paper does not exclude rational roots and does not prove full irreducibility of P_a,b,u.
- The local parameters a,b,u and roots of F are not the repository's six gcd atoms or half-angle parameters.

**Repository connection:** M-22–M-25 and M-32 solve a physical-prime support/index/magnitude problem, while Asiryan's argument solves a parameter-side root-valuation/factor-degree problem. The transferable idea is to keep a weighted valuation signature rather than only a parity vector: local root clusters, their field degrees, and norm classes can carry information invisible to an F_2 incidence matrix. A legitimate synthesis would need an explicit polynomial root or factor whose coefficients are rational functions of the master tuple and whose root valuations can be expressed in physical atom variables. No such pullback has been established.

The particularly sharp local case split is:
- If v_2(u) differs from both v_2(a) and v_2(b), a biquadratic root field Q_2(i,sqrt(2)) supplies an even quartic with square constant.
- If v_2(a)=v_2(u) differs from v_2(b), set r=v_2(a^2-u^2)>=3: the local factor has degree eight for r=3, degree six for r>3 and 3 not dividing r, and degree four with square constant for r>3 and 3 dividing r.
- If all three parameter valuations agree, a separate four-root-cluster and norm argument supplies the required factor.

The occurrence of 3|r is a local ramification/degree phenomenon in Q_2. It is not the same as the repository's 3-adic torsion asymmetry. The two uses of the prime 3 must not be conflated.

## 4. Asiryan's degree-10 polynomial: 3-adic Chabauty is not 3-adic atom support

For the second Sharipov polynomial, Asiryan reduces possible linear and quadratic factors to rational points and horizontal conjugate pairs on a fixed genus-two curve. A certified rank upper bound for its Jacobian, plus a rank-one annihilating differential at p=3, reduces the rational-point problem to six smooth residue disks. The six rational points are determined completely; their coordinates exclude all admissible parameter values. A negative real root then supplies the final degree argument.

This proves irreducibility of the degree-10 polynomial Q_p,q for coprime positive p!=q, and of the associated normalized quintic for the stated rational parameter range. It is not a proof that no perfect cuboid exists.

The method is potentially useful for repository auxiliary curves: if an outstanding square condition can be represented as rational points on a fixed low-genus curve, a certified rank bound and a residue-disk differential may give a complete rational-point exclusion. But the repository's 3-adic torsion results concern valuations of t_i in a Kummer branch; they do not furnish a Chabauty differential or a rank bound for Asiryan's genus-two Jacobian. This is a methodological analogy, not a shared local theorem.

## 5. First Sharipov polynomial as a control case

Asiryan's degree-eight first-polynomial paper splits over Q(sqrt(2)), reduces a further factorization to rational points on
\[
v^2=16y^4+136y^2+1,
\]
and identifies its elliptic model with
\[
Y^2=X(X-8)(X-9),
\]
of rank zero and torsion Z/2Z x Z/4Z. This is a complete irreducibility theorem for that two-parameter polynomial under its hypotheses, not for the general degree-12 polynomial or the perfect-cuboid problem. It is a control example of how a fixed genus-one curve can eliminate a polynomial factorization branch.

## 6. Concrete research tasks produced by this search

1. **Construct the missing descent pullback.** Express Peschmann's delta_j valuations v_p(x-r_j), if possible, as rational functions of master-tuple parameters and then expand them through the physical gcd atoms. Test whether a fixed linear map D:F_2^6 to F_2^2 exists on admissible prime-support strata. If not, identify the additional orientation/valuation data required.
2. **Compare the two torsion characters without conflating them.** Derive the action of the master-tuple involutions M-37 and Gaussian channel M-41 on Peschmann's function f. Determine whether they induce a character on the same quotient of the Jacobian, or prove that the constructions live on non-isogenous curves.
3. **Use M-43 split support as a Gaussian-prime filter.** For q_A and q_C primes, express the primitive-triangle roots of -1 as explicit Gaussian factors and compare their orientations with Peschmann's conjugate-prime valuations. q_A already has the exact M-41/M-42 signed-channel dictionary; q_C is the natural missing symmetric case.
4. **Build a weighted local signature, not another parity-only matrix.** The Asiryan degree-12 paper shows how valuation clusters, ramification denominators, residue fields, and norm classes can force global factor degrees. Seek a master-tuple polynomial/cover whose Newton polygon is controlled by exact valuation magnitudes in M-32 and whose factor fields can be compared with genus-five Kummer quotients.
5. **Keep the two uses of p=3 separate.** One is the repository's prime-local Kummer/torsion allocation; the other is a Chabauty good-reduction prime for a fixed genus-two Jacobian. A bridge would require an actual curve morphism or specialization theorem.

## 7. Source-quality and scope ledger

| Source | Primary result read | Repository use | Not established |
|---|---|---|---|
| Peschmann, 2604.09328 | Genus-3/Kummer character, 2-descent, Gaussian norm filter | Character and split-prime crosswalk to M-35–M-44 | No atom-to-delta map; residual descent classes remain |
| Asiryan, 2611.10012 | All-prime root valuations; Q_2 factor alternative; 54/76 degree exclusions | Weighted local-signature research template | No full irreducibility; 22 patterns remain |
| Asiryan, 2610.25319 | Genus-2 rank-one Chabauty at 3; six residue disks | Low-genus auxiliary-curve method template | No connection to physical 3-adic atom valuations |
| Asiryan, 2510.11768 | Fixed genus-1 quartic and rank-zero elliptic curve | Control example for polynomial irreducibility | Not a full cuboid obstruction |

## 8. Crosslinks

- MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md — M-22.
- TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md — M-23.
- ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md — M-24.
- DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md — M-25.
- EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md — M-32.
- TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md — M-35.
- GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md — M-41.
- GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md — M-42.
- CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md — M-43.
- BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md — M-44.
- E1_COPRIME_PARAMETER_DESCENT_ATTEMPT_2026-12-10.md — M-45.
