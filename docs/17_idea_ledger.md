# 17. Idea ledger (one row per idea; the feedback loop)

**Rules.**
- Every idea gets a row **before** any computation, with the filter verdicts and a prediction.
- Fill in the outcome afterwards.
- A "Surprise?" mark of yes means the prediction was wrong. That is the learning signal: the
  retrospective must explain it.
- Mode column codes:
  - F1–F6 as in docs/16;
  - L = already in the literature;
  - "new" = a failure mode not yet in docs/16, which must then be added there;
  - S = survived (still open).

| # | Date | Idea | Filter (F1/F3/F5) | Prediction (conf.) | Outcome | Mode | Surprise? | Cost |
|---|---|---|---|---|---|---|---|---|
| 1 | Dec 6 | Near-cuboids have 2-adic depth exactly 4; a Q-cuboid needs ≥ 5 | F1 fail (Colman = cuboid over F) | not recorded | depth is exactly 5, and "level 16" was an artifact | F1 (+ B3 artifact) | — | medium |
| 2 | Dec 6 | Odd-ℓ congruences of near-cuboid pairs | F1 fail | not recorded | at control level | F1 | — | low |
| 3 | Dec 6 | Brick surface double cover explains B2 | — (framing) | — | B6 recorded | F2 | — | low |
| 4 | Dec 6 | Primes of sqf(D) restricted mod 16 | F2 fail (d = 1 passes) | not recorded | only ≡ 1 mod 4, which is forced | F2 | — | low |
| 5 | Dec 6 | Rank-uniform unit equations (ESS) | F3 fail (self-generated group) | not recorded | dead on reflection | F3 (B7) | — | low |
| 6 | Dec 6 | No cuboids over odd-degree fields | F1 at risk | not recorded | Bremner 2017: cuboids in every degree ≥ 2 | L / F1 | — | low |
| 7 | Dec 6 | RZB-type 2-adic image classification for Res E over Q | F4 fail | not recorded | moduli space = B | F4 / F5 | — | low |
| 8 | Dec 6 | Derived-brick involution lifts to X | F5 fail (Kobayashi–Ochiai: finite Aut) | not recorded | does not lift | F5 | — | low |
| 9 | Dec 6 | Cuboid over Q(i) (Heegner probe) | passes F1 as a *probe* | (should have been) null, uninformative | 0 found, 0.11 expected | expected hits ≪ 1 (rule added) | — | low |
| 10 | Dec 6 | Survey of unconditional finiteness/height methods (stall-trigger work) | n/a (survey) | all need π₁ / 1-forms / fixed S (70%) | confirmed; all reduce to one statement SC (bounded twist support) | F3 core; new F7 | partly: the unification was not predicted | medium |
| 11 | Dec 6–7 | Does abc/Szpiro imply SC, hence decidability? | F1 pass (uses Q-size); F3 pass; F5 pass (needs no structure on X) | open (40% that a clean implication exists) | No. abc over Q(i) gives \|c₁c₂c₃\| ≫ H^{2−ε}, a *lower* bound, vacuous (random s has ≈ H⁶). The cuboid condition is that c is *rational* (Galois-fixed), which abc cannot see | **new F8** (size-blind) | yes: the filter passed it, but the idea died in 10 minutes of algebra | low |
| 12 | Dec 7 | BL ⇒ finiteness via classifying genus ≤ 1 curves on X (Stoll–Testa Q7.5): a genuine conditional *reduction*, passes the equivalence check | F1: geometric, so conditional only | known ground (80%) | already pursued in docs/11 and docs/03 and stopped: needs a hyperbolicity input (orbifold Miyaoka–Yau / effective Bakker–Tsimerman at level 8) | L (repo) | no | low |
| 13 | Dec 7 | Filter spot-check: re-open row 5 (unit equations) one step | — | kill stands (85%) | the cuboid gives ≤ ~100 solutions in one group of rank ≤ 6; the ESS bound is ~exp((6n)^{3n}) | F3 confirmed | no | low |
| 14 | Dec 7 | Transfer Kani's (*) to the quasi-étale S₄-quotients Z_{8,r} (rational, K3, κ = 1); rigidity via covering-family argument | F1: geometric (conditional route) ✓; F3 ✓; F5 ✓; F4 exception (imports K3 and rational deformation theory) | prediction: a real reduction to a finite lattice enumeration (55%); risk: the explicit model is hard to get | Props 1–2 proved; **Prop 3 refuted by the control (row 15)** | F9 (new) | yes | medium |
| 15 | Dec 7 | Control for row 14: genera of Hecke-graph images on Z_{8,r} | — | Kani reproduces; no elliptic D has a genus-1 K3 image (75%) | Kani ✓; **96 violations**, so Prop 3 is false (genericity fallacy) | F9 | yes | low |
| 16 | Dec 7 | Option A: enumerate curves on Z̃_{8,1} to settle Stoll–Testa Q7.5 | goal check: it gives only *conditional* finiteness and cannot decide existence | — | **parked** as a side result: misaligned with the goal and large (degree bound 176) | goal-misaligned | — | — |
| 17 | Dec 7 | Uniformly close all twist classes supported on {2, p} | F8-direction: a *lower* bound on supp(c), while SC needs an upper bound | dead (80%) | killed before computing. Data: no rational mirror point with odd support of size ≤ 1 up to height 400 (consistent with Fermat descent) | F8 | no | low |
| 18 | Dec 7 | Dictionary: supp(c₁) ⊂ primes of 2·gcd(A, D)·gcd(B, C) | equivalence: a reformulation | — | proved for c₁. The twist primes are the primes at which the cuboid's right sub-triangles are non-primitive | reformulation | — | low |

## Retrospectives (one per run, written at the end of the run)
**R1 (Dec 6, 2026, ~5:05 PM MST), rows 1–9.**
- **Tally:** F1 ×4, F2 ×1, F3 ×1, F4 ×1, F5 ×2, literature ×1. There are **0 survivors**.
- 8 of the 9 were killable by the filter before computing. The only exception was row 9, a probe whose
  null result was predictable.
- **Pattern:** every idea attacked the problem through *properties of solutions* (congruences,
  residues, symmetries, Galois images). None attacked it through *how points are counted or bounded*
  (heights). docs/16 says the heights region is the only one the filter leaves alive, and it was never
  entered.
- **Rule change:** the stall trigger below. The next run must work inside the surviving region:
  a literature survey of unconditional height and gap results for rational points on surfaces
  (Mumford gap, uniform Mordell of Dimitrov–Gao–Habegger, Vojta's method, Corvaja–Zannier, Faltings'
  product theorem). For each result, ask what it needs that X lacks. That turns "no tool exists" into a
  precise list of the missing ingredients.

**R2 (Dec 6, 2026, ~5:30 PM MST), row 10.**
- **Prediction:** right in substance. Underpredicted: the survey did more than list missing
  ingredients. It **unified** them: every method needs SC (bounded support of the twist class).
- **Tally:** F5 ×2, F3 ×3, F7 (new) ×1, conditional ×1.
- **Lesson:** stall-trigger work (studying the surviving region) produced the most structural
  insight of the session, more than nine random ideas did.
- **Rule change:**
  - F7 added to docs/16.
  - Future ideas are judged by one extra question: **"does this say anything about supp(c)?"** If not,
    it cannot settle the problem.
  - Row 11 is the first idea to pass all of F1, F3 and F5 before any computation.

**R3 (Dec 7, 2026, ~MST), row 11.**
- **Wrong prediction:** row 11 passed F1, F3 and F5 but died anyway. The filter had no test for it.
- **New mode F8 (size-blind):** SC and the cuboid condition are *Galois* conditions (the classes c_j
  are rational, and their support is bounded). Size and radical inequalities (abc, Szpiro, determinant
  method) only see magnitude, and random points already satisfy them with room to spare.
- **Rule change:**
  - F8 added to docs/16.
  - Before trusting any "conditional on X" route, do the **two-line scaling check**: compare what X
    bounds with what a random point achieves. If random points pass easily, the route is dead.
- **Process note:** the Kani slides (Queen's, "cuboids2-b.pdf") may already contain the
  Bombieri–Lang/abc implication. Fetching was blocked: the host is now allowed, but the subagent's DNS
  still failed, and a direct download was refused by the permission system. This is pending the user.

**R4 (Dec 7), method review (prompted by the user).**
- docs/18 overclaimed: SC is equivalent to finiteness, so it is a reformulation.
- Added "Balance principles" to CLAUDE.md:
  - the reformulation-vs-reduction check;
  - the filter as a prior (spot-check killed ideas);
  - a depth/breadth mix;
  - controls before claims;
  - process serving the mathematics.
- These are explicitly **not** metrics.

**R5 (Dec 7), rows 12–13.**
- The repo memory worked: row 12 was caught as known before any recomputation.
- The filter spot-check (row 13) found the filter correct this time. One check is no calibration, so
  keep spot-checking occasionally.
- **State of the frontier, stated honestly:**
  - Unconditional finiteness ⇔ SC (a reformulation).
  - Conditional finiteness (BL) reduces to Q7.5, which needs new hyperbolicity input.
  - Both routes need techniques that do not yet exist.
- **Change:** none to the rules. The next run should pick **one** of the two missing techniques and
  study what a level-8 effective version would need, rather than generating new ideas. That is depth,
  balanced against the breadth of the last runs.

**R6 (Dec 7), literature now read (Kani 2014, Colman 1994).**
- Kani independently reaches row 12's conclusion: [ST] + Lang ⇒ finitely many perfect cuboids.
- He reduces [ST] to (*), "every genus ≤ 1 curve on B is modular or cuspidal", via his Theorem 3.
- This externally confirms R5's choice of depth target: effective hyperbolicity at level 8, i.e.
  proving (*).
- **Change:** docs/11 and docs/03 are to be read as partial progress on Kani's (*). The next run states
  precisely which genus ≤ 1 curves (*) still leaves open (the ramified ones), and what would have to be
  shown about them.

**R7 (Dec 7), row 14.**
- **Built on docs/11 instead of following it.** I kept its target, Kani's (*), and dropped its
  mechanism, the curve-branched ψ-cover, which was the dead end. The new tool is the covering-family
  rigidity argument.
- **The control passed:** the e_orb and K² scalings match Kani's c₁² = 16.
- **Change:** when a line stalls, ask *which choice of auxiliary object* caused the stall (here, the
  cover), before abandoning the target. Added to the balance principles.

**R8 (Dec 7), rows 14–15.**
- **Wrong prediction:** Proposition 3 died. It was caught by the built-in control *before* any
  enumeration was built on it. "Controls before claims" paid off directly.
- **New mode F9 (genericity fallacy):** "it moves, so contradiction" needs an *open* property.
- **Could it have been killed earlier?** Yes. I had flagged the K3 cusp case but not the openness of
  the signature itself. Checking that is now the F9 kill test.
- **Change:** F9 added to docs/16. docs/19 has been downgraded to "a reformulation with a computational
  advantage".

**R9 (Dec 7), rows 16–18.**
- No wrong predictions. Row 17 was killed by the filter at one line of cost, which is the intended
  behaviour.
- **Framing check:**
  - The unconditional route is at the frontier: every route needs an upper bound on supp(c), i.e. on
    the primes at which the cuboid's sub-triangles are non-primitive, and no known technique gives one.
  - The conditional route (Q7.5) is well-defined and finite but does not decide existence.
- **Change:** none to the rules. The next step is a **decision for the user**:
  - (i) a consolidated write-up of what is proved, reduced and excluded (docs/09 refresh), as a stable
    deliverable;
  - (ii) the Q7.5 enumeration as a side result;
  - (iii) continued idea search aimed specifically at an upper bound on supp(c).


| 19 | Dec 8 | Three body-triangle primitive hypotenuses: gcd/lcm and Gaussian source coupling | Literature-first audit was late | expected elementary consequence | gcd/lcm formulas proved; (p\mid g\Rightarrow p\equiv1\pmod4) is known (Roberts 2010); Gaussian source/gcd-profile territory overlaps AMRAL GSC-00–10 and PITC R23–R25 | L / reformulation; novelty unresolved for internal gcd formulas | yes: apparent new direction was already a crowded research area | low |

**R10 (Dec 8), archive audit prompted by the user.**
- The previous three-triangle branch was not checked against a sufficiently broad archive before development.
- A direct search found the 2023 Gaussian Pythagorean-triple group paper and AMRAL's extensive common-hypotenuse/Gaussian-source packages (GSC-00–10; PITC R23–R26). R23 explicitly advertises Gaussian source completeness and exact gcd profiles; R24 common-hypotenuse transfer; R25 Gaussian–Euclid certificates and gcd-stratified coverage.
- This is not evidence that every AMRAL claim is correct: the site says it has not reviewed packages individually, and the Lean kernel is unverified in R23. It is evidence that our line is not safe to call novel.
- Yuan Si's 2026 square-distance work is another close neighbouring line: opposite-corner squareclasses, Gaussian models and congruent-number curves.
- **Rule change:** no extension of docs/21–24 without first comparing their exact statements against these archives. Search equivalent constructions and theorem statements, not only the names used in our notes.


| 20 | Dec 8 | Finite-length route audit: multivariate Chebyshev, triangular-remainder descent, Master-Hit blocker | expected that three face constraints might provide independent equations | face constraints collapse to one equation; Yelle's flexible descent has no decreasing invariant; Peschmann's E1 is a global obstruction on the complete master-tuple parametrization; prior coverage objection was false (Euler brick is represented up to scale) | L / finite-dimensional subproblem retained, global routes rejected | yes: three seemingly promising routes fail the finite-global-compression test | medium |

**R11 (Dec 8), finite-length proof filter.**
- New explicit rule: no fixed-prime, fixed-factorization, or fixed-fibre casework unless the number of cases is uniformly bounded.
- The prime-power Chebyshev argument is a model of genuine compression; the p²q 22-orbit frontier is not a global reduction.
- Yelle's triangular-remainder identity is correct, but the claimed flexible descent does not supply a decreasing invariant. The Euler brick explicitly satisfies the local face-gluing equations.
- Peschmann's Theorem 2.4 (arXiv:2604.28072) proves every primitive Euler brick is represented by a master tuple up to scale. The earlier claim that coverage was open was false. The condition X=gcd(X,Y)gcd(X,Z) is only the special case g=gcd(U1,U2)=1; the Euler brick has g=39 and is still represented.
- **Selection rule for the next run:** pursue only a uniform twist-support/height bound or a fixed-dimensional algebraic reduction with a separately proved coverage theorem. No further local orientation or fixed-(m,n) enumeration as a primary route.


**R12 (Dec 8), correction after primary-source audit.**
- Read Peschmann arXiv:2604.28072v1, Theorem 2.4 and proof. Master-tuple coverage is proved, not open.
- For primitive brick (44,117,240), the master tuple (11,2,8,5) has U1=14625, U2=3471, g=gcd(U1,U2)=39; the primitive brick is (U1U2/g,V1U2/g,U1V2/g). This explicitly corrects our prior false assertion that the Euler brick was outside the parametrization.
- Therefore Conjecture E1, if proved for all master tuples, would be a global obstruction to every perfect cuboid. The exponent-one refinement is unnecessary; the basis blocker/E1 statement suffices.
- The odd-edge gcd-product identity is not a global coverage target; it forces the special subcase g=1 and is false for general primitive Euler bricks.
- New Dec 1 preprint Yi Yu, Zenodo 10.5281/zenodo.24702719, claims a prime-cofactor inequality p≤m² for every prime-power divisor p^k||N of each edge (N=a for odd edge, a/2 for even). This is a global necessary condition but not a uniform bound; full proof not yet audited.
- Cipollini arXiv:2609.14526 claims all 2,040 master fibres with m≤100 eliminated, but still leaves m unbounded; p-adic tail-bound proof requires audit.


| 21 | Dec 8 | Exact gcd of Brahmagupta factors L,R in the Master-Hit identity | expected gcd(L,R) to be controlled by the two cross-gcds | proved gcd(L,R)=gcd(W1W2,V1V2)=gcd(W1,V2)gcd(W2,V1), with coprime cross factors; f1 square iff L/h and R/h are coprime squares | L / exact reformulation of E1; targeted phrase search found no exact statement, novelty not claimed | no: it gives a cleaner simultaneous-square system but h1,h2 remain unbounded and no contradiction with M=□ yet | medium |


| 22 | Dec 8 | Audit of external Condition-D elliptic-fibration proof chain | expected a fixed-curve global route might close the problem | finite architecture exists in principle, but the claimed rank-zero family theorem uses a nonuniform/incomplete 2-descent: root-difference identity is misread (k² called 2k²), and 2-isogeny candidate divisors involve primes of k and k²−4; O0 rank also open | L / reject current proof claim, retain architecture only if full uniform descent is proved | yes: archive's later README overstates what its detailed note proves | medium |


| 23 | Dec 8 | Paired primitive representations of f1 and cross-gcd divisibility | expected second representation might couple E1 to M more tightly | proved f1=(W1U2)^2+(U1V2)^2=(W2U1)^2+(U2V1)^2; gcds are g h1 and g h2; if f1=S² then g h1 h2 divides S | L / exact divisibility refinement; Peschmann's Gaussian alternatives are prior art, no novelty claim | no contradiction: h1,h2 are unbounded split-prime gcds; both representations are the same norm | medium |


| 24 | Dec 8 | Symmetry preflight on Peschmann genus-five cover | expected a rational V4 action might split the fourfold Prym | **Withdrawn in part:** the claimed failure of the \(T_2\)-lift was false; the correct reciprocal lift is recorded in R14. The deck/\(T_1\) non-étale V4 action and its two-surface Prym decomposition remain valid | N / valid two-surface splitting; the no-lift argument was an error caused by testing only square-multiplier lifts | no rank bound from this two-surface splitting alone | yes: \(F(P+T_2)/F(P)=F^{-3}\) and the no-lift conclusion are withdrawn | high |


| 25 | Dec 8 | Inversion lift and twist relation for Peschmann's genus-five Kummer cover | expected the two Prym surfaces to be unrelated; test whether the deck/T1 symmetry has a larger normalizer | derived \(\rho(P,z)=(-P,iz/f(P+T))\), \(\rho^2=\delta\), \(\rho\sigma\rho^{-1}=\delta\sigma\); the two Pryms are quadratic twists by \(-1\), so \(\operatorname{Prym}_4\sim_Q\operatorname{Res}_{Q(i)/Q}(A_{+,Q(i)})\) | N / exact structural identity; Peschmann §8 leaves Prym undecomposed; AMRAL R4 is close but a different fixed-fibre genus-five curve; no novelty claim | no rank reduction: the rank sum becomes \(\operatorname{rk}A_+(Q(i))\); no uniform Chabauty bound | medium-high |

**R13 (Dec 8), inversion lift and archive comparison.**
- The deck/(T_1) Klein-four action has a dihedral normalizer over (mathbb Q(i)). The inversion lift makes the two genus-three quotients isomorphic over (mathbb Q(i)), with conjugate isomorphism differing by the deck involution; on Pryms this is the sign cocycle, hence a quadratic twist by (-1).
- R14 corrects the missed reciprocal (T_2)-lift and extends this to (D_8\times C_2) and a five-elliptic decomposition.
- **Process adjustment:** compare covering diagrams and branch data, and test reciprocal transformations of the covering coordinate; when retracting, supersede the false statement in place as well as appending the correction.


| 26 | Dec 8 | Reciprocal \(T_2\)-lift and five-elliptic Prym decomposition | re-audit the no-\(T_2\)-lift conclusion by testing all birational lifts, not just square multipliers | \(F(P+T_2)=F(P)^{-1}\), so \(\upsilon(P,z)=(P+T_2,1/z)\) is an automorphism; with \(\rho,\sigma,\delta\) it gives \(D_8\times C_2\); genus-two quotient is bielliptic and yields \(E_1,E_2\); \(J(C_T)\sim_{\mathbb Q}E_A\times E_1\times E_1^{(-1)}\times E_2\times E_2^{(-1)}\) | N / exact quotient and isogeny derivation; Peschmann §8 leaves Prym undecomposed; AMRAL R4 is a related but different fixed-slice genus-five decomposition | no uniform bound on the five elliptic ranks; Peschmann's \(2T_4=T_1\) label conflicts with the actual rational 4-torsion, which halves \(T_2\) | high |

**R14 (Dec 8), reciprocal lift and complete elliptic factorization.**
- Corrected the earlier erroneous claim \(F(P+T_2)/F(P)=F^{-3}\). The correct formula is \(F(P+T_2)=F(P)^{-1}\), so \(z\mapsto1/z\) supplies a lift.
- The extra lift commutes with the inversion lift \(\rho\), enlarging the symmetry to \(D_8\times C_2\). A genus-two quotient is bielliptic and gives two explicit elliptic curves \(E_1,E_2\) over \(\mathbb Q\).
- Together with the rational elliptic factor \(E_A\) and the two \(-1\)-twists, this gives a five-elliptic decomposition up to \(\mathbb Q\)-isogeny.
- This is structural progress, not a solution: the required uniform bound on the five elliptic ranks remains open.
- Process correction: when testing lifts of a double cover, include reciprocal transformations \(z\mapsto1/z\), not only multipliers \(z\mapsto h(P)z\).


| 27 | Dec 8 | Order-four translation symmetry of the genus-five cover | test whether the branch divisor stabilizer is larger than \(E_A[2]\) | \(S=E_A[2]\cup(T+E_A[2])\) is preserved by translation by \(T\); the lift \(\lambda(P,z)=(P+T,iz/f(P+T))\) satisfies \(\lambda^2=\upsilon\) and, with \(\rho,\sigma\), generates an order-32 subgroup over \(\mathbb Q(i)\) with quotient signature \((4,2,2,2)\) | N / exact lift and group order from base projection; full automorphism group not claimed | no new rank bound yet; investigate quotient correspondences and possible simplification of intermediate genus-two curves | high |



| 28 | Dec 8 | Rational \(G_8\) character decomposition and Stoll-method preflight | exploit the rational \((\mathbb Z/2)^3\) subgroup rather than relying only on the \(\mathbb Q(i)\) quotient | \(C_T/G_8=E_{\rm base}\) elliptic; four index-two quotients are genus two with elliptic Pryms; three other quotients are elliptic and 2-isogenous to \(E_{\rm base}\); Kani–Rosen gives five elliptic factors over \(\mathbb Q\) | N / exact quotient genera and character dimensions; kernel later computed in R38 | superseded by the explicit rational diagonal model and full kernel proof in R38 | high |



| 29 | Dec 8 | Match the genus-five cover to the known \((32,27)\) family | test whether the order-32 signature identifies a known canonical family | group presentation matches SmallGroup \((32,27)\); Swinarski's canonical three-quadric family has signature \((2,2,2,4)\); quotient elliptic Legendre parameters suggest \(c_8=\pm4(1-\kappa)/(1+\kappa)\) up to S3 transforms | K / strong invariant match, but marked Galois-cover isomorphism not yet proved | derive Nielsen/branch-cycle identification or explicit canonical coordinate change; if confirmed, use the canonical model to compute the isogeny kernel | high |



| 30 | Dec 8 | Rational diagonal genus-five structure and Stoll method | find a rational \((C_2)^4\) subgroup with genus-zero quotient | quotient coordinate \(t=x_E(2P+T)\); branch values \(\infty,-A,2,-2,2+4\kappa\); corrected inertia \(\delta B,C,\upsilon B,\upsilon C,\delta\); diagonal canonical equations in docs/26 §2.19; twist classes later fixed in R34 and kernel in R38 | P / explicit branch set, inertia fixed-point checks and Legendre parameters; twist and kernel gaps subsequently closed | superseded: see R34, R38–R40 for twists, conics, kernel, covers and common field | very high |



| 31 | Dec 8 | Audit inertia elements over the five branch values | distinguish base stabilizers from actual stabilizers on the double cover | at a fixed base point, \(B\) has \(F=-1\), so \(\delta B\), not \(B\), fixes the lifted points; similarly \(\upsilon B\), not \(\delta\upsilon B\), is inertia over \(t=2\) | P / explicit fiber-coordinate fixed-point check; previous inertia list withdrawn | use the corrected inertia vectors in all character and diagonal-model calculations | high |



| 32 | Dec 8 | Function-field rank of the elliptic factors | use the Pythagorean parameter to turn the variable elliptic factors into explicit elliptic surfaces | \(E_1,E_2\) are Legendre pullbacks over \(\mathbb Q(r)\); their K3 surfaces have fibers \(I_2^4I_4^4\), so Shioda–Tate gives geometric generic rank \(\le2\); 2-descent classes lie in \(\langle-1,\kappa\rangle\) | P / fiber configuration and rank bound; generic MW groups not determined | apply Stoll's specialization-injectivity method to determine exact \(E_i(\mathbb Q(r))\); do not infer bounds on all specializations | high |



| 33 | Dec 8 | Stoll orbit-rank preflight | check whether the known rational point forces the genus-five Jacobian rank to be at least five | the distinguished point above \(O\) has an 8-point \(A_{\rm diag}\)-orbit equal to the branch divisor; its images on four character elliptics are branch 2-torsion and on \(E_A\) are \(\pm T\) of order four; hence all five elliptic-factor images are torsion | P / orbit and torsion images determined | exploit the absence of Stoll's usual automatic rank lower bound, while recognizing that non-torsion Mordell–Weil generators must be obtained separately | high |



| 34 | Dec 8 | Determine the four diagonal twist classes | use the rational branch point to normalize the character quotient functions | local parameters \(s=-x/y\) at \(O\), \(u=1/z\) at \(P_0\) give \(t-t_*=-2y(T)u^2+O(u^4)\); rationality of \(dt/Y_i\) forces \(d_i\equiv-8y(T)/F_i'(t_*)\), hence \((d_0,d_1,d_2,d_3,d_4)=(-\kappa,-1,-1,-\kappa,1)\) in squareclasses | P / explicit local expansion and all five twists; canonical model fully explicit | now verify the canonical model independently from the group action and use its conics to build Stoll's étale double covers | very high |



| 35 | Dec 8 | Identify the five character elliptics and justify isogeny with repeated j | avoid relying on pairwise geometric non-isogeny, which fails for the two quadratic-twist pairs | local twist calculation plus explicit Möbius changes identifies \(E_2,E_1,E_2^{(-1)},E_1^{(-1)},E_A\); distinct \(A_{\rm diag}\)-characters force off-diagonal quotient correspondences to vanish; the product map has degree \(2^5\) | P / explicit equations and character-orthogonality argument | verify the nine conic divisor classes span the full 5-dimensional kernel | very high |



| 36 | Dec 8 | Explicit rational points on the diagonal model and conics | make the Stoll covering equations concretely constructible | \(P_0=[1/(\kappa\rho_+):2:2/\rho_+:2/\kappa:0]\) lies on the canonical model; its ten coordinate projections give rational points on every \(Q_{ij}\) | P / direct substitution in all three quadrics and conic projections | write the tangent-line forms and construct the 31 étale double-cover families | high |



| 37 | Dec 8 | Tangent-line equations and Stoll double covers | turn the diagonal model and rational conics into explicit étale covers | ten rational tangent forms and 30 normalized pair-difference covers computed; actual kernel distinctness and exceptional normalization subsequently proved in R38–R39 | P / tangent equations and cover models; superseded by the full kernel and 31-cover results | derive Stoll genus-one curves and audit their rank conditions | very high |



| 38 | Dec 8 | Prove conic divisor classes span the full isogeny kernel | close the remaining gap in the diagonal genus-five covering collection | branch-divisor parity lemma gives a 3D independent subgroup from (D_{ij}) with (i,j<4); differences (D_{i4}-D_{j4}=pi^*E_A[2]) generate an independent 2D subgroup; total dimension five equals (|kerarphi|=2^5) | P / explicit divisor-orbit description and (delta)-eigenfunction argument | completed; see R39 for exceptional normalization and R41 for the next arithmetic obstruction | very high |



| 39 | Dec 8 | Normalize the exceptional 31st étale cover | complete the covering collection for the rational 2-isogeny kernel | local expansion to order (u^{28}) gives leading coefficient (2^{20}kappa^{13}ho_+^{13}(kappa-1)^3); its inverse is (gamma_Theta), giving a rational point above (P_0) | P / exact local expansion and normalization | completed; R41 gives the first explicit genus-one model and shows its generic rank condition fails | very high |



| 40 | Dec 8 | Collapse all Stoll quartic étale algebras to one common extension | avoid treating 90 coordinate choices as unrelated number fields | every conic coefficient has squareclass in ({1,-1,kappa,-kappa}); all Stoll parameters are coefficient ratios, so every quartic étale algebra is split by (L=mathbb Q(i,sqrtkappa)) | P / exact coefficient-squareclass table and Pythagorean identities | completed; R41 shows one especially simple algebra splits already over (mathbb Q(q)) but still has rank sum four | very high |



| 41 | Dec 8 | Audit the actual Stoll rank threshold on a representative Case-2 cover | determine whether the common-field simplification yields an effective Chabauty curve | for (T=D_{01}-D_{02}), (K=mathbb Q(r)^4), already split over (mathbb Q(q)); each component has a non-torsion section from a rank-one quartic Jacobian over (mathbb Q(q)), so total rank over (mathbb Q(r)) is at least 4 | P / explicit quartic, elliptic surfaces, Shioda–Tate and non-torsion sections | classify the remaining 29 classes by the rank sum of their four components; prioritize a class whose generic sum is below 4 | very high |



| 42 | Dec 8 | Compute the generic rank of the P0-normalized Case-1 Stoll cover (T=D_{01}-D_{23}) | test whether a disjoint-pair covering class meets elliptic Chabauty’s strict rank threshold | the degree-four étale algebra is (mathbb Q(i)(r)^2); for the P0-normalized twist, each component has rank 1, so the full Weil-restriction rank is 2<4; other Selmer-coset twists remain unranked, proved by a quadratic-tower decomposition and Galois eigenspaces | P / Shioda–Tate upper bounds, two independent geometric sections, Galois eigenspaces, and modular non-torsion certificates | determine whether rational cuboid specializations can have rank jumps; seek a uniform specialization or Selmer bound and compute local images for the relevant covering cosets | very high |



**R15 (Dec 8), Stoll prior-art and uniformity correction.**
- Primary-source audit of Stoll (2019), §§2 Steps 1–4, confirms that the proposed \(H_0,H_1,H'_0/H_1\) local-Selmer computation, the Case-1/Case-2 genus-one covers, Weil-restriction Pryms, and rank-\(<4\) elliptic-Chabauty criterion are all established method. Do not present these as new ideas.
- Dujella–Gusić–Lasić (2014) already construct rank-two twists of Legendre curves over quadratic function-field extensions. Our nonconstant parameter \(\lambda=\mu^2\) and twist \(2(\mu^2+1)\) were not located in the targeted search; retain only as a parameter-specific calculation, with no novelty claim.
- **Correction to R42's proposed next step:** computing local images for a selected rational specialization is only a per-fiber calculation. The specialized five elliptic curves, their 2-Selmer groups, local images, and \(H'_0/H_1\) vary with \(r_0\). The generic function-field rank in R42 does not upper-bound specialized ranks and does not rank other Selmer twists.
- Before spending on more individual fibers, require a uniform statement controlling the specialized Selmer data over all cuboid parameters, or identify a fixed finite reduction of those parameters. No such result is presently known in the project. Until a credible route to that uniformity is identified, classify the Stoll branch as a potentially useful per-fiber method, not a global finite-length route.
- Details and primary-source citations are in docs/26 §2.32.


**R16 (Dec 8), cross-paper coverage audit and E1 scope.**
- The companion papers contain an explicit inconsistency: arXiv:2604.28072v1, Theorem 1.2 / §2.3 proves every primitive Euler brick is represented by a Master-Hit; arXiv:2605.00573v1, Remark 2.3 says the converse is not claimed. The reduction proof checks out directly from primitive face triangles, coprime gcd scales, and Euclid parametrization. Treat the latter remark as stale/editorially inconsistent pending author clarification.
- Therefore E1/basis-form blocker conjecture remains a genuinely global obstruction, subject to Theorem 2.4: every putative perfect cuboid scales to a primitive brick, then to a Master-Hit, and its space-diagonal condition is exactly f1 square.
- The often-repeated “height/discriminant estimate” in §4.6 of arXiv:2605.00573 is not a stated theorem or explicit inequality. It is the authors' proposed direction: combine the Master quartic M=□ with the hypothetical Pythagorean condition xi²+eta²=□; discriminant factor control is said to be unavailable for general (m,n).
- Next valid task: derive the exact simultaneous Diophantine locus for E1 failure, determine its geometry over the (m,n)-base, and only then search for a uniform theorem. Do not jump straight to vague height-bound brainstorming or fixed-fibre computations. See docs/26 §2.33.


**R17 (Dec 8), E1 equivalence audit.**
- Derived with \(g=\gcd(U_1,U_2)\), \(d=U_2/g\), \(e=U_1/g\), \(h=\gcd(W_1,V_2)\), \(w=W_1/h\), \(v=V_2/h\): \(g_0=gh\), \(\xi=dw\), \(\eta=ev\), with \(\gcd(d,e)=\gcd(w,v)=1\).
- Hence E1 failure \(\xi^2+\eta^2=\square\) is exactly \(f_1=\square\), i.e. the space-diagonal condition after gcd normalization. Combining it with \(M=\square\) yields \(q^2+(gde)^2=(ht)^2\), where \(gde,Y=dV_1,Z=ehv\) are the original primitive brick edges and \(q^2=Y^2+Z^2\). This is the original space-diagonal equation, not an additional independent constraint.
- Classification: E1 is a globally scoped and useful normalized reformulation, but not finite compression or a reduction in difficulty by itself. The “height/discriminant estimate” proposed in §4.6 of arXiv:2605.00573 would need to prove the equivalent global assertion; no explicit inequality is supplied.
- This is a correction to the overly optimistic strategic framing of E1 as a promising single obstruction. Retain it only if the gcd-normalized formulation yields a genuinely new uniform lemma. Full derivation: docs/26 §2.34.



| 43 | Dec 8 | Biquadratic twist decomposition of the \(E_1\) surface and extremal \(E_A\) surface | follow the degree-four map \(r\mapsto\kappa\) behind the \(I_2^4I_4^4\) K3; compare arithmetic and geometric ranks | \(\mathbb Q(r)/\mathbb Q(\kappa)\) is Galois \(V_4\); the four twist eigenspaces have geometric ranks \(0,0,1,1\), but both rank-one lines are anti-invariant over \(\mathbb Q(i)(\kappa)\), so \(E_1(\mathbb Q(i)(r))=0\); the \(E_A\) surface has eight \(I_4\) and two \(I_8\) fibers, \(h^{1,1}=40\), root rank 38, hence geometric rank 0; therefore \(J(C_T)(\mathbb Q(r))=0\) | N / exact generic function-field rank calculation; standard V4 descent and Shioda–Tate mechanisms, no novelty claim | yes: the earlier K3 rank bound \(\le2\) concealed an arithmetic rank-zero result; the Hodge-number formula was also corrected from the erroneous \(10\chi+2\) to \(10\chi\) | high |

**R18 (Dec 8), generic rank-zero audit of the genus-five family.**
- This was developed while auditing the already-recorded \(I_2^4I_4^4\) surface, rather than being pre-registered as a new ledger idea. Preserve that process lapse; do not retrofit a prediction.
- The degree-four map \(r\mapsto\kappa\) is a \(V_4\)-cover with character squareclasses \(1+\kappa,1-\kappa,1-\kappa^2\). The untwisted and \(1+\kappa\) terms have geometric rank zero; the other two twists have geometric rank one, with explicit non-torsion sections and nontrivial quadratic Galois characters. Hence \(E_1(\mathbb Q(r))=E_1(\mathbb Q(i)(r))=0\), and likewise for \(E_2\) and their \(-1\)-twists.
- The \(E_A\) surface has fiber configuration \(I_4^8I_8^2\), Euler number 48, \(h^{1,1}=40\), and trivial-lattice rank 40. Shioda–Tate forces geometric MW rank zero. Thus \(J(C_T)(\mathbb Q(r))\) and \(J(C_T)(\mathbb Q(i)(r))\) both have rank zero, although the geometric MW rank over the algebraic closure is eight.
- **Important boundary:** this concerns the generic function field only. It does not bound \(J(C_{T,r_0})(\mathbb Q)\) for every rational \(r_0\); specializations can gain rank. No cuboid is excluded by this calculation alone.
- **Correction caught during the audit:** for an elliptic surface over \(\mathbb P^1\), \(h^{1,1}=10\chi(\mathcal O)\), not \(10\chi+2\). The corrected value \(40\), not \(42\), is decisive: the \(E_A\) surface is extremal and has rank zero.
- Next useful work is not more individual fibers. Investigate whether the generic rank-zero family and the explicit extremal elliptic surface yield a relative Chabauty or uniform rank-jump theorem for the restricted rational parameter set; first audit the literature on such uniform specialization results.


| 44 | Dec 8 | Endomorphism-algebra amplification of Demyanenko-Manin for genus-five fibers | use the two quadratic-twist pairs after base change to Q(i) to obtain more independent maps than the genus | J over Q(i) is isogenous to E_A x E_1^2 x E_2^2, so its endomorphism algebra has dimension at least 9; nine independent endomorphisms composed with the Abel-Jacobi embedding give nine independent maps C to J; Demyanenko-Manin applies when rank J(Q(i)) is less than 9 | N / exact per-fiber criterion, using established Demyanenko-Manin theorem; Hernandez (2026) is close methodology but not this curve | not uniform: specialized ranks may jump, and the height constant must be controlled as r0 varies | medium-high |

**R19 (Dec 8), endomorphism amplification and Demyanenko-Manin.**
- Over Q(i), the two -1-twist pairs become isomorphic, giving J isogenous to E_A x E_1^2 x E_2^2. This supplies at least nine independent endomorphisms and therefore nine independent maps from the genus-five curve to its Jacobian.
- For a fixed rational fiber, rank J(Q(i)) < 9 implies effective finiteness of C(Q(i)) by Demyanenko-Manin. This extends the Chabauty rank range from below 5 to ranks 5 through 8.
- Hernandez (2026), DOI 10.1016/j.jnt.2026.02.008, is relevant prior art: two independent maps to a rank-one elliptic curve and explicit height-difference estimates. Our use of nine endomorphisms is a distinct application of the same established theorem, not a novelty claim.
- The criterion remains per-fiber. Neither the generic rank-zero calculation nor Silverman specialization supplies a uniform upper bound for specialized ranks; the Demyanenko-Manin height constants also depend on the fiber. The next useful question is whether the family-level endomorphisms yield a height-difference bound with controlled dependence on r0, and whether a rank-at-least-nine cuboid fiber can be excluded by another argument.

- **Adversarial caveat added after the initial entry:** Stoll says the five-factor rank contribution occurs “usually,” not for every point. If a non-branch cuboid point has non-torsion images on all five rational elliptic factors, then after base change to Q(i) the two twist pairs contribute at least rank two each and E_A contributes at least one, forcing rank J(Q(i)) >= 9. The rank-<9 DM criterion would then be unavailable on that very fiber. The next test is to analyze torsion exceptions for the five quotient maps at a nondegenerate cuboid point; do not promote the DM route until this is settled.


| 45 | Dec 8 | 3-adic torsion exclusion for the \(E_1\)-projection | test whether the rank-nine DM caveat can be sharpened by ruling out torsion images on a quotient factor | for \(0<r<1\), \(v_3(\kappa)>0\); \(E_1\) has nonsplit multiplicative reduction at 3 and \(E_1(\mathbb Q)_{\rm tors}\cong C_4\times C_2\); the two order-four \(x\)-coordinates have no rational preimage on the non-branch diagonal curve (one by sign, one by a \(\mathbb Q_3\) obstruction); hence every non-branch \(C_T(\mathbb Q)\)-point has non-torsion \(E_1\)-image | N / exact local torsion argument | new specific application; no broad novelty claim; only one of five factors audited | medium-high |

| 46 | Dec 13 | Two-rotation fixed-first-triangle fibration of the Master-Hit+E1 locus | derive the simultaneous square conditions as a genus-five family; test whether a genus-two quotient has a low-rank elliptic map | \(C_r\) has genus 5; its quotient \(D_r\) maps to a Legendre \(E_r\) with six \(I_4\) fibers, so rank zero over \(\overline{\mathbb Q}(r)\); exact torsion-preimage calculation gives only six degenerate \(D_r(\mathbb Q(r))\)-points and no nondegenerate \(C_r\)-section; \(\operatorname{rank}J(C_r)(\mathbb Q(r))=1\), geometric rank 4 | S / exact function-field no-section theorem; finite-field certificates committed; AMRAL R4 overlap and full specialization problem remain | yes: the genus-two quotient collapsed to a rank-zero elliptic curve and all function-field points could be classified | control rational specializations where elliptic rank jumps; compare the fibration birationally/isogenously with AMRAL R4 and the existing \(C_T\) family | high |

**R20 (Dec 8), non-torsion of the \(E_1\)-projection.**
- For rational \(r\in(0,1)\), the square identities \(1\pm\kappa=\rho_\pm^2\) force \(v_3(\kappa)>0\). The reduction of \(E_1:y^2=x(x+4\kappa)(x-4)\) is nonsplit multiplicative at 3; its rational 3-adic torsion has order at most 8. The explicit full 2-torsion and order-four section \(P_1\) give a subgroup of order 8, so \(E_1(\mathbb Q)_{\rm tors}=C_4\times C_2\).
- The non-branch condition excludes the 2-torsion images. The two possible order-four \(x\)-coordinates are \(4(1+\rho_+)\) and \(-4(\rho_+-1)\). The first contradicts the real square condition \(X_2^2=-\kappa x\); the second forces \(v^2=u^2+1\) and \(w^2=2-u^4\), which has no \(\mathbb Q_3\)-solution.
- Thus the \(E_1\)-image of every rational point in the non-branch locus is non-torsion. This is stronger than Stoll's generic “usually” statement for this one quotient factor, but it does not yet establish non-torsion on the other four factors. Since \(E_1^{(-1)}\cong E_1\) over \(\mathbb Q(i)\), this one non-torsion rational point also forces the \(E_1\)-isotypic pair to contribute rank at least \(2\) to \(J(C_T)(\mathbb Q(i))\).
- Check explicitly that the original seven-nonzero-length cuboid locus maps into this non-branch locus, then repeat the torsion audit for \(E_1^{(-1)},E_2,E_2^{(-1)},E_A\). Do not infer the rank-nine lower bound until all five factors are handled.


**R21 (Dec 8), Kummer pair constraints coupled to a quarter derived triangle.**
- External lead: https://github.com/yachi/lean-playground, especially KummerAddition.lean, KummerDescent.lean, RankOneReduction.lean, CongruentRank.lean, and QuarterTriangle.lean. The inspected files contain no literal sorry/admit/axiom tokens in the relevant modules, but this project has not run the external Lean build or checked every dependency.
- A quarter primitive Pythagorean triangle has Euclid parameters \(m=\tau^2,n=2rs\), where \(r^2+s^2=\tau^2\), \(\gcd(r,s)=1\), and \(r,s\) have opposite parity. Quarter triangles exist; for example \((49,1200,1201)\). A one-triangle impossibility claim is false.
- For \(k_a=\gcd(ag,bc)\), \(k_b=\gcd(bg,ac)\), \(k_c=\gcd(cg,ab)\), the exact gcd profile is
  \[
  \begin{aligned}
  k_a&=\gcd(a,b)\gcd(a,c)\gcd(b,g)\gcd(c,g),\\
  k_b&=\gcd(a,b)\gcd(b,c)\gcd(a,g)\gcd(c,g),\\
  k_c&=\gcd(a,c)\gcd(b,c)\gcd(a,g)\gcd(b,g).
  \end{aligned}
  \]
  The six pairwise gcd factors are pairwise coprime, so \(k_ak_bk_c\) is a square.
- In the \(T_3\)-quarter orientation, the two pair-Kummer conditions and equal areas reduce to
  \[
  A_1\sim A_2,\quad B_1\sim B_2,\quad A_1B_1\sim2rs,
  \]
  where \(A_i=m_i(m_i+n_i)\), \(B_i=n_i(m_i-n_i)\). Full derivation is in docs/29 §§3.3–3.4.
- Cross-triangle reconstruction gives a common edge squareclass
  \[
  D=[(m_1^2-n_1^2)(m_2^2-n_2^2)].
  \]
  Rational edge reconstruction requires \(D=1\). The primitive cuboid parity and shared gcds give the exact 2-adic conditions \(B=C+1\), \(A-C=2v_2(c)+1\ge3\), with \(A=v_2(m_1n_1)\), \(B=v_2(m_2n_2)\), \(C=v_2(rs)\).
- A control example with \((m_1,n_1)=(128,7)\), \((m_2,n_2)=(8,7)\), and \((r,s,\tau)=(21,20,29)\) satisfies the parameter squareclasses, \(D=1\), the exact 2-adic conditions, and reconstructs integer edge products with the correct primitive parity:
  \[
  (a,b,c,g)=(14355,12992,164,1353).
  \]
  It is not a cuboid because \(g^2\ne a^2+b^2+c^2\). This is a concrete warning that the squareclass, quarter, and edge-product conditions do not enforce the space diagonal.
- The additional rank-one configuration compatibility in the external formalization is
  \[
  t_1t_2+t_1t_3+t_2t_3=1,\quad
  t_1=\frac{m_1-n_1}{m_1+n_1},\quad
  t_2=\frac{n_2}{m_2},\quad
  t_3=\left(\frac{r-s}{r+s}\right)^2.
  \]
  It forces
  \[
  Z=\frac{m_2(m_1+n_1)-n_2(m_1-n_1)}
          {m_2(m_1-n_1)+n_2(m_1+n_1)}
  \]
  to be a rational square. See docs/29 §3.6.
- A bounded exploratory search with \(m_i\le500\) and quarter-pair Euclid parameters below \(150\) found nine ordered parameter matches satisfying the reduced squareclasses and the exact 2-adic conditions: six had \(D=1\), three had \(D=697\). The four distinct values of \(Z\) found were \(233/1913\), \(797/11885\), \(100801/15121\), and \(131897/191369\); none was a square. This is a finite diagnostic only, not a theorem.
- **Formalization caveat:** the inspected Lean repository still assumes PrimitiveDivisorStep in its RankOneReduction branch, and a separate KummerDescent branch leaves QuarterFree open. This is a gap in the inspected formalization, not in the published theorem's stated status: Asiryan arXiv:2610.10643v1 states an unconditional rank-one exclusion and explicitly applies Ingram's Lemma 7 to the remaining parity pattern. I have not independently run the Lean build or re-proved Ingram's lemma, but the paper states the specialization and its hypotheses. Do not mistake an incomplete formalization for a conditional published result.
- **Correction log:** the first parameter calculation had the \(T_2\) leg orientation wrong and produced an invalid single-factor square condition; it is withdrawn. A subsequent bounded-search report also treated the two non-quarter parameter pairs as unordered. Since the exact 2-adic conditions distinguish their roles, both orderings must be checked. The corrected ordered search finds six \(D=1\) cases as well as three \(D=697\) cases. The earlier claim that no \(D=1\) case meets the 2-adic conditions is withdrawn.
- Next task: investigate whether the rational-square condition \(Z\in\mathbb Q^2\), together with the paired squareclasses and the exact cross-gcd restrictions, can be ruled out uniformly or transformed into a tractable curve/descent. Do not treat the bounded search as evidence of impossibility.



- **R18 — Master-fiber torsion proof correction and prior-art classification (Dec 8, 2026).** The earlier argument excluding \(C_2\times C_8\) from \(R\notin2E\) was invalid; \(C_2\times C_8\) has nondivisible order-four elements. Replaced by Knaf–Selder–Spindler (2020), Theorem 2, order-eight criterion plus Fermat descent. This establishes \(E_{UV},E_{UW},E_{VW}\) torsion \(C_2\times C_4\) in the primitive Pythagorean setting; these are corollaries of known criteria, not new classifications. \(E_B\) torsion \(C_2\times C_8\) is likewise an immediate known criterion application. Also withdrew the unsupported assertion that the candidate's \(E_A\)-projection is non-torsion. The rank-five implication is retained for a different reason: \(E_A\) has a separate explicit non-torsion point on every primitive fiber, while the candidate forces non-torsion points on the other four factors. Details and corrected proof in docs/26 §2.44.


- **R19 — Check of the \(E_B\) doubling image (Dec 8, 2026).** A subsequent review caught an overcorrection in §2.44: in \(C_2\times C_8\), the doubling image is cyclic \(C_4\), not \(C_2\times C_4\). Since \(R\) is an order-four point and has a rational half \(S\), it generates that image. Thus \(2E_B(\mathbb Q)_{\rm tors}=\{O,(0,0),R,-R\}\), whose only finite nonzero \(x\)-coordinate is \(+U^2V^2\). The negative-\(x\) order-four point is not in the doubling image. The original positive-\(x\) comparison for \(P_B\) was correct; the interim claim that the negative coordinate also lay in the image was withdrawn.


- **R20 — External Lean prior art for the fifth quotient (Dec 8, 2026).** Inspected yachi/lean-playground, commit d83f0c5071c4c89dbffae8e82c6f938420d0bbaf (2026-10-28). Its Kubert.lean formalizes the exact fifth quotient \(E''\), its Kubert \(C_2\times C_8\) torsion, all 16 torsion points, and the uniform no-torsion-positive-\(X\)-with-\(X+U^2V^2\)-square lemma. Its FermatTriangle.lean formalizes Fermat's square-area descent. The \(E_B\) torsion/non-torsion component of §2.44 is therefore prior art, not novel. Source inspected; full Lean build not independently run. The pointwise rank-five synthesis remains a candidate strengthening, subject to Stoll/Cipollini/package comparison.


- **R22 — Common pullback divisor for the five elliptic maps (Dec 8, 2026).** On the master genus-five curve \(C_{U,V,W}\), let \(D_0\) and \(D_\infty\) be the sums of the eight points above \(T=0\) and \(T=\infty\). The three pair maps and the \(E_A\) map pull back the elliptic identity to \(D_\infty\); the fifth map \(E_B\) pulls it back to \(D_0\). Since \(\operatorname{div}(T)=D_0-D_\infty\), all five pullback divisors are linearly equivalent. Hence their pulled-back elliptic Weil/canonical heights differ by O(1) on each fixed fiber. This puts \(E_B\) into the same height-comparison framework as the other four quotients, with a local correction \(\pm\log|T|_v\). It does **not** prove that the fifth p-adic height equation is independent, and it gives no uniform bound as the Pythagorean triple varies. If \(E_B\) has rank one on a fiber, it is a candidate extra scalar equation; if its rank is at least two, a higher-dimensional treatment is needed. Full divisor calculation and caveats are in docs/26 §2.45. The linear-equivalence/height principle is standard; the explicit five-map identity is a direct calculation, not yet claimed as novel.


- **R23 — Double-angle pair model of the fifth quotient (Dec 8, 2026).** The fifth elliptic factor \(E_B:y^2=x(x+U^4)(x+V^4)\) is 2-isogenous over \(\mathbb Q\) to the pair curve \(E_*:y^2=x(x+(2UV)^2)(x+W^4)\) for the double-angle Pythagorean triple \((2UV,U^2-V^2,W^2)\). The isogeny image of the cuboid point has all three Kummer coordinates square, explicitly as in docs/26 §2.46. The target torsion is \(C_2\times C_4\): order 8 would force \(2UV\) square and hence the original primitive triangle to have square area; order 3 is excluded by the degree-two isogeny from \(E_B\), whose torsion is \(C_2\times C_8\). Thus the image is non-torsion. This is the same pair-curve descent target formalized in the external yachi/lean-playground Kubert.isSol_isogeny theorem. It is an isogenous model, not an independent sixth rank contribution; its value is that existing pair-curve rank-zero machinery can exclude a fiber. The common pullback divisor is doubled under this isogeny: \(2D_0\sim2D_\infty\).


- **R24 — Common-twist rigidity on the four cuboid sums (Dec 8, 2026).** Audited the external source-level proof in yachi/lean-playground, TwistRigidity.lean. If at least three of the four sums \(A^2+B^2,A^2+C^2,B^2+C^2,A^2+B^2+C^2\) have squareclass \(k>0\), and the fourth has squareclass \(1\) or \(k\), then \(k\) is a square. The prime-divisor descent is sound: odd primes are forced into all three edges by linear combinations; for \(p=2\), the three-face case uses the \(3\bmod8\) obstruction for the total sum; squarefreeness then forces divisibility of all four diagonal variables and gives a smaller solution. The rational clearing-denominators step is also valid. This gives an independent elementary proof of the known positive-configuration \(\leftrightarrow\) cuboid correspondence (Asiryan cites Paulsen–West for the converse), not a new equivalence. It also proves that a common twist of \(T^2+U^2,T^2+V^2,T^2+W^2\) on a Pythagorean fiber is trivial (docs/26 §2.47). **Formalization caveat:** the external source has no sorry/admit/axiom, but its introduction commit's CI was cancelled and later CI did not rebuild the unchanged file; we have manually audited the mathematics, not certified the Lean build. Three face sums alone only force \(k\in\{1,2\}\), so the space-sum hypothesis is essential. See docs/29 §4.


- **R25 — External fifth-quotient and fiber-descent data (Dec 8, 2026).** The yachi/lean-playground README reports PARI/GP rank zero for the Kubert/fifth quotient on 112 of 331 Pythagorean fibers with \(m\le40\). Its 91-fiber descent list uses 41 \((V,W)\)-pair descents, 21 \((U,W)\), 24 \((U,V)\), 2 descents through the fifth quotient's 2-isogenous pair \((2UV,W^2)\), and 3 through the fifth quotient itself. The 24 \((U,V)\) cases are those with \(\max(U,V)\le800\) not already reached by the other pairs. These are finite data, not a uniform theorem. The source has kernel-checkable certificates, but the commits adding the 91-list and the fifth-quotient isogeny had cancelled CI runs; the current main CI did not rebuild them. Overlap with Cipollini's 968 fibers is not yet checked. The double-angle isogeny is recorded in docs/26 §2.46; see docs/28 for the corrected scope and verification caveat.


- **R26 — Fifth quotient in Cipollini's terminal algebraic rows (Dec 8, 2026).** Corrected the prior-art assessment after reading arXiv:2609.14526v1 §3 directly. The paper explicitly maps \((80,33)\) and \((94,93)\) to \(E_B:y^2=R(R+U^4)(R+V^4)\), proves rank zero by higher \(2\)-isogeny descent, and excludes the torsion images by a \(3\)-adic valuation contradiction. Thus the fifth quotient is already used as a rank-zero fiber obstruction, not just mentioned as a genus-two quotient. It is not listed among the two rank-one height curves for any of the eight terminal height/Kummer fibers. Its exact rank on those eight rows remains uncomputed here. The fifth Kummer coordinates are squares identically on the genus-five curve, so their independence from Cipollini's stated full-five descent must be audited before treating them as extra sieve conditions. See docs/26 §2.48, docs/29 §6, and docs/28.


- **R27 — Audit of the “restart with three coupled Pythagorean parametrizations” direction (Dec 12, 2026).** Parametrizing the three odd-edge triangles by ((r,s),(p,q),(m,n)) gives the exact identities (rs=gb/d_b), (pq=gc/d_c), (mn=gk/d_k), hence their pairwise product gcds are all (g) and the quotients by (g) are pairwise coprime. This is recorded as M-191. The derivation is correct but is a direct corollary of M-188 and the primitive ((b,c,k)) triple; it is a compact organizational crosswalk, not a new obstruction. More importantly, Peschmann arXiv:2604.28072 Theorem 1.2 already gives a complete two-Euclid-pair master-tuple parametrization of every primitive Euler brick, with the third face condition as the master square. Thus the “restart” does not uncover a missing parametrization: the third odd-edge pair is constrained by, and can be appended to, the established master-tuple system. Cipollini arXiv:2609.14526 then claims elimination of all 2,040 admissible master fibres with (m\le100), while explicitly leaving the unbounded-(m) tail open. The direction is classified as L/reformulation; future work should target a genuinely new constraint on the unbounded master-tuple/E1 square-value condition, not further Euclid-pair bookkeeping.


- **R28 — Uniform local restrictions on the Peschmann minus-factor Kummer image (Dec 12, 2026).** For (d=a^2+b^2), (e=a^2-b^2) with coprime opposite-parity (a,b), the first 2-isogeny quartic has no soluble class divisible by an odd (p\equiv3\pmod4) dividing (e) (the local valuation proof works for every (v_p(e)\ge1)). M-192 adds the independent 2-adic condition (delta\equiv1\pmod4), strengthened to modulo eight if one quartic coordinate is even. These are necessary restrictions only: primes (1\pmod4) and the complementary isogeny image remain. The local obstruction does not apply to the dual curve (Y^2=X(X+4a^4)(X+4b^4)). See the local-obstruction note and M-192.
