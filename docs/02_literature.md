# Literature check (arXiv, December 2026; first pass 2026-12-05, 3:45 PM MST)

Recent work on perfect cuboids that bears on this project. None of it uses the
Q(i) twist-class funnel of `01_verification_report.md`.

| arXiv | Author | Content | Relation to this project |
|---|---|---|---|
| 2604.09328, 2604.28072 | R. Peschmann | genus-3 reduction C_A: w^2 = l^8 + A l^4 + 1; nonexistence on 1,072 "master-tuple" fibres (m, n <= 100) by rank-0 + torsion intersection | **Exists** (the prior document's reference is genuine). Different parametrisation (Euler-brick fibres) |
| 2609.14526 | R. Cipollini | eliminates the other 968 fibres: all 2,040 admissible fibres with m <= 100 are closed | bounded-fibre theorem, Euclid-pair parametrisation |
| 2605.00573 | R. Peschmann | "exponent-one blockers", Mordell-Weil generation of 1.28M Euler bricks | data / heuristics |
| 2609.38650 | V. Asiryan | for each squarefree N = sf(abcg/2), finitely many cuboids, <= C_0^{1+rank E_N}, E_N: y^2 = x^3 - N^2 x; density zero on average | per-square-class finiteness via quantitative Mordell-Lang (our per-c finiteness is just Faltings on D_c) |
| 2610.10643 | V. Asiryan | repairs Paulsen-West: the 3 points of a cuboid configuration on E_N generate rank >= 2 | possible extra filter if N can be tied to our classes (it cannot directly: N is not a function of c) |
| 2510.11768, 2610.25319 | V. Asiryan | irreducibility of Sharipov's cuboid polynomials (Chabauty-Coleman) | Sharipov's programme |
| 1009.0388 | Stoll-Testa | the cuboid surface; known low-genus curves | section 8 |
| 1303.6495 | Freitag-Salvati Manni | box variety via theta functions | section 8 |
| 2401.06784 | de Grey-Gibbs-Helm | fast searches, excluded aspect ratios | search side |

Takeaways:
- Bounded-family eliminations are where the field currently is; ours (twist classes with
  c_j <= B) is a different, complementary family.
- Our "Fermat layer" uses the same congruent-number curves E_n that Paulsen-West use, but
  with n = 2c1c2, c1c3, c2c3 instead of N = sf(abcg/2).

## Second check (2026-12-05, 4:40 PM MST, Idaho): prior work on the next directions

Sources read directly: Stoll–Testa v3 (PDF text, sections 4 and 7). Sources read only through
summaries: Freitag–Salvati Manni and Garcia-Fritz–Urzúa (arXiv HTML), and the yachi/lean-playground README and PRs.

| Source | What it proves about curves on the surface | Relation to `03_unramified_rational_curves.md` |
|---|---|---|
| Stoll–Testa 1009.0388v3 (Math. Comp. 2026), Lemma 7.6–7.7 | Lifts a curve to the double cover Y=(X(8)xX(8))/G0+, which fibres over a genus-2 curve. Genus-2 curves on Y are the 32 conic lifts (centraliser of G0 in Aut X(8) has order 32). A non-conic rational curve has C.E >= 8. All curves of degree <= 6 are classified. Question 7.5 (are all genus <= 1 curves in the known 140?) is **open**. | Their argument excludes only the case M = 6. Ours excludes every M = 2a+4 with both projections étale, a >= 2. **Not implied.** The last step (graph of an automorphism) is the same idea as their centraliser count. |
| Freitag–Salvati Manni 1303.6495, Thm 3.1 | B = (H x H)/Δ(4,8) with Γ[8] in SL2(Z). Unibranch curves have degree d <= 176 + 16g. The proof counts zeros of theta tensors; no Hecke correspondences. | Different method. They use the cusped SL2(Z) uniformisation; we need the cocompact Δ(2,3,8) one, because p_2 need not send p_1-cusps to cusps. |
| Garcia-Fritz–Urzúa 1804.07671 | Vojta/ω-integral curves. Genus <= 1 curves meet >= 2 singular points; deg C <= 4g + 44 if C is smooth at the nodes; rational C.E >= 8. | Different method, weaker for our case. |
| yachi/lean-playground (Lean, Oct–Nov 2026, Claude-generated) | Elementary Lean proofs, using ξ=(a+g)/(b−ic): λ ≠ 1, three distinct X(8) characters, congruent-number links, fibre descents; 2-descent on E_N reduced to an open "QuarterFree" condition. | Same square-class starting point. **No** twist-class funnel, no Selmer sets over Q(i), no rational-curve or non-isogeny results. |
| Ramsden–Sharipov 1303.0765 | 2- and 3-descent on two parametric families of elliptic curves | Body not readable; different families (Sharipov's programme). |

Conclusions:
- I found no prior use of the Hecke/commensurator argument on Δ(2,3,8). The unramified-case theorem appears new, but it still needs review.
- The general (ramified) case is equivalent to part of Stoll–Testa Question 7.5, which is open.
- The searches for the odd-degree isogeny gap found nothing relevant. A targeted check (e.g. Q-curves / CM twists over Q(i)) is still to do.

## Third literature check (Dec 5, 2026, about 8:10 PM MST)
Searches: perfect cuboid + Chabauty / Mordell–Weil sieve / covering curves; perfect cuboid arXiv 2025–2026; restriction-of-scalars Chabauty over Q(i).
- **Peschmann, arXiv:2604.28072 (Apr 2026).** Uses a different slicing: the "master-tuple fibers" indexed by (m,n). Each fiber is a genus-3 curve H_{m,n}: v² = P(t²)Q(t²) over Q, with J ~ E_PQ × E_uV × E3. A fiber is proved to have only its 8 degenerate points when some quotient has rank 0 over Q and the torsion points lift to exactly 8 points ("torsion intersection"). This settles 1072 of the 2040 fibers with m ≤ 100. No Chabauty.
- **Cipollini, arXiv:2609.14526 (Sep 2026; per its acknowledgements, largely AI-generated).** Settles the remaining 968 fibers with m ≤ 100. Tools: a genus-5 curve C_{U,V,W}; full 2-descent; a Q(i)-trace argument; Ono-type rank-zero arguments; bielliptic quadratic Chabauty on 15 fibers; a p-adic height sieve; higher 2-isogeny descent; L-value enclosures. Both papers explicitly say they are bounded-fiber theorems; the general problem remains open.
- **Asiryan, arXiv:2610.10643.** Points out a gap in the Paulsen–West rank condition and repairs it. The result excludes only rank-1 configurations.
- **Yelle, arXiv:2602.00239.** An elementary "obstruction" whose own text does not claim a full nonexistence proof.
- **Unverified claims.** A Zenodo "formal proof" and other secondary claims of full proofs are unreviewed. Not relied on.
- **Method sources.** Siksek, "Explicit Chabauty over number fields" (restriction of scalars); Rayor Hast, two-cover descent for genus 2 (genus-5 covers handled by elliptic Chabauty over extensions); Bruin–Stoll for the MW sieve.

**Relation to this project.** Our slicing is by Gaussian twist class c (one genus-5 curve D_c over Q(i), covers Y_k of genus 17), not by (m,n), so neither the results nor the fiber lists overlap directly. Methodologically, their "only degenerate points" step (a rank-0 or low-rank quotient plus torsion/Chabauty) is exactly what our remaining open classes need; see `docs/07_cover_chabauty.md`.

## Fourth literature check (Dec 5, 2026, ~9:45 PM MST): uniform approaches
- Freitag–Salvati Manni arXiv:1303.6495; Horie–Yamauchi arXiv:2512.22520: B ≅ (X(8) × X(8))/ΔG over Q(i). Points ↔ 8-congruent pairs with level-4 structure (Kani–Schanz modular diagonal quotient surfaces).
- **Simply connected:** arXiv:2310.12710, "The fundamental group of surfaces parametrizing cuboids". The cuboid surface and its minimal resolution are simply connected. This rules out étale-cover/Albanese/Faltings strategies.
- Chen, arXiv:1405.6385: infinitely many non-isogenous pairs over Q with the same mod-8 representation.
- No literature found on "elliptic curve over Q(i) 8-congruent to its Galois conjugate" or on the rational-distance form |s|, |s²±1| ∈ Q.
- No literature on Frey-curve/modular-method attacks on cuboids found.
- Kani's cuboid talk (queensu.ca) could not be fetched: host blocked from this session.

## Fifth literature check (Dec 5, 2026, ~10:30 PM MST): 16-congruences, conjugate pairs
Search: non-isogenous 16-congruent elliptic curves; curves congruent to their Galois conjugate.
- Fisher arXiv:1105.1706 and "Explicit moduli spaces for congruences of elliptic curves": infinitely many non-isogenous N-congruent pairs over Q(T) for N ≤ 12. No 2-power level beyond 8.
- Billerey arXiv:1605.09205 (17-congruences); arXiv:2501.01315 (curves conjugate mod N, N ≥ 7); arXiv:2111.05813; arXiv:2409.00881 ("Near coincidences and nilpotent division fields").
- **Nothing specific to 16-congruences, nor to E/K being 16-congruent to its conjugate.** Colman's Gaussian cuboid (docs/08, LS1) is already an example of such a pair over a quadratic field, so no uniform "16-congruent conjugates are isogenous" statement exists. Queue item (a) cannot be a theorem over all quadratic fields; it needs Q-specific input.

## Sixth literature check (Dec 5, 2026, ~10:45 PM MST): gluing a curve with its conjugate
Search: genus-2 Jacobians split over a quadratic field into conjugate curves; Frey–Kani (N,N) gluing; Weil restriction.
- Fité–Guitart arXiv:2212.11102; Hanselman–Schiavone–Sijsling arXiv:2005.03587 (gluing along 2-torsion); Bruin–Doerksen arXiv:0902.3480 ((4,4)-split); arXiv:2502.09753 (ℓ-torsion gluing).
- None addresses level-8/16 gluing of Q(i)-conjugate pairs or cuboids. Outcome: docs/08, queue item (c) killed.

## Seventh literature check (Dec 5, 2026, ~11:10 PM MST): rational distances, new 2026 claims
- Rational distances from collinear centres: arXiv:2103.14932 (integer distances from collinear lattice points; genus-1 reduction). Love arXiv:2310.02534 and arXiv:1502.07312 (points at rational distance from the vertices of polygons). None treats reformulation 2.2 (s ∈ Q(i) with |s|, |s²±1| rational).
- New 2026 claims re-checked: Yelle arXiv:2602.00239 (v2 is explicitly partial); Peschmann arXiv:2604.28072 (fibres); a Zenodo "complete solution" (unreviewed, not relied on). De Grey–Gibbs–Helm arXiv:2401.06784 (search algorithms, no proof). The problem is still open.

## Eighth literature check (Dec 5, 2026, ~11:30 PM MST): Q-curves and split Cartan curves
- Bilu–Parent–Rebolledo arXiv:1104.4641: quadratic Q-curves of degree N ↔ X_0^+(N); no non-CM points on X_sp(p) for p ≥ 11, p ≠ 13.
- Balakrishnan–Dogra–Müller–Tuitman–Vonk (Annals 2019): X_s(13).
- arXiv:1212.4713 (surjectivity for quadratic Q-curves); Ellenberg math/0311497.
- Zywina, "possible images of mod ℓ representations": N_sp(5) j-map.
- None applies these results to cuboids. Used in docs/10.

## Ninth literature check (Dec 6, 2026, ~12:30 AM MST): density of cuboid classes
- Asiryan arXiv:2609.38650: finiteness in square classes and weighted zero density of perfect cuboids, via Smith's congruent-number theorems.
- Smith (arXiv:1702.02325 and follow-ups): 100% of n ≡ 1, 2, 3 mod 8 are non-congruent.
- Stoll–Testa arXiv:1009.0388: rational curves on B have degree ≤ 176; the genus ≤ 1 classification is complete up to degree 4; 140 known curves (80 rational, 60 elliptic).

## Tenth literature check (Dec 6, 2026, ~4:50 AM MST): function-field Frey–Mazur at level 8
Question: does a known function-field Frey–Mazur theorem settle genus-0 Stoll–Testa
(level 8 over C(x), with full 4-torsion)? Papers checked:
- Bakker–Tsimerman arXiv:1403.7168: prime p only, bound M(gonality) non-explicit.
- Cojocaru–Saia, appendix with Bakker, arXiv:2510.20910: prime powers, non-explicit bound.
- Sajadi arXiv:2610.21529: composite N, non-explicit C(genus), semistable curves only;
  Legendre curves are not semistable.

None of them covers level 8. Details are in `docs/11_rational_curves_search.md`.

## Eleventh literature check (Dec 6, 2026, ~12:55 PM MST): Stoll–Testa's genus-2 quotient Z; Pakovich
- Stoll–Testa arXiv:1009.0388v3 already know my Y (their Z = S̄/G₀⁺), the degree a + b, the
  classification for a + b ≤ 6, Lemma 7.7 (C·E ≥ 8), and the automorphism-graph curves.
  They do **not** state the reduction to Z.
- Pakovich arXiv:2503.14413: the finite-K case of shared preimages is open.

Details are in `docs/11_rational_curves_search.md`.

## Twelfth literature check (Dec 6, 2026, ~3:30 PM MST): new finiteness and counting methods for rational points
The question was whether any 2025–2026 method gives non-density or finiteness for a fixed surface of
general type such as B. Papers checked:
- **Fan–von Känel, arXiv:2501.17155**, "Rational points and rational moduli spaces".
  - Method: a non-degeneracy criterion. If a projective model of X in the minimal compactification
    M̄ of a moduli space of abelian varieties misses the singular boundary, a Parshin construction
    gives U(Q) finite by Faltings.
  - Not applicable to B. B meets the boundary: the degenerate boxes are the cusp curves, and by
    Lemma 1 (docs/04) every cuboid point reduces into the boundary at 3.
- **Chiu, arXiv:2610.06166** (Oct 2026). Rational points of height ≤ H on varieties with suitable
  towers of étale covers are covered by polylog(H) proper subvarieties.
  - It is proved only for abelian varieties; the Shimura case is deferred to later work.
  - It needs étale towers, and B is simply connected. It gives counting, not finiteness.
- **Memariansorkhabi, arXiv:2609.30033** (Sep 2026). Sparsity of rational points (count ≤ B^δ, with
  δ → 0) on torsion-level covers of Hilbert modular varieties.
  - It is a counting result, and it is for Hilbert modular varieties, not for products of modular
    curves. In any case density statements are already known for cuboids (Asiryan).
- Also seen: arXiv:2403.02030 ("Rational distances from given points in the plane") has a simply
  connected general-type surface with the same obstacle, and treats it only conditionally.

**Verdict.** No method in the literature gives unconditional non-density on a surface like B.
Details and the common failure mode are in docs/14 (addendum 2).

## Thirteenth literature check (Dec 6, 2026, ~2:10 PM MST): 2-adic depth of near-cuboids
Search: mod-8 congruent elliptic curves with full 4-torsion, trace congruences mod 32. Found only Chen
(arXiv:1405.6385, families with the same mod-8 representation) and generic 2-adic image papers. The
trace lemma a_P = N(P)+1−16 det N is elementary. Near-cuboid depth data appears nowhere. Result: docs/15
(dead end of a new type; "level 16 automatic" corrected).

## Fourteenth literature check (Dec 6, 2026, ~3:00 PM MST): unit equations, direction cosines, recent claims
- **Direction-cosine / angle form** (cuboid ⇔ unit vector with three "Heron" direction cosines): known,
  Sharipov arXiv:1104.1716 and arXiv:1704.00165. Not new.
- **Unit-equation form** (Σ_j (w_j + w_j⁻¹) = −2, w_j in the norm-1 torus of Q(i)/Q): no prior source
  found. It is dead on arrival, though (docs/14 addendum 4).
- **Yelle, arXiv:2602.00239.** v1 (Jan 30, 2026) claims an elementary nonexistence proof.
  - The descent never derives its starting divisibility p | a₁.
  - It identifies face diagonals with legs of the space-diagonal triangles without justification. One
    identity, d_bc = d_sp − a, is false for every cuboid.
  - It never shows p divides a, b, d_ab, d_bc.
  - v2 (Feb 9, 2026) drops the claim ("does not claim to resolve the existence problem").
  - **Not a proof; problem still open.**

## Fifteenth literature check (Dec 6, 2026, ~3:30 PM MST): cuboids over odd-degree fields
Search: perfect cuboids over cubic / odd-degree number fields. **Found: Bremner, "On perfect K-rational
cuboids", Bull. Austral. Math. Soc. 2017.**
- Perfect cuboids exist over infinitely many cubic fields (from a genus-3 curve) and over some field of
  every degree n ≥ 2.
- This kills hypothesis OD ("no cuboids over odd-degree fields") before any computation. See docs/14
  addendum 5.

## Sixteenth literature check (Dec 6, 2026, ~3:50 PM MST): 2-adic images of abelian surfaces over Q
Search: classification of 2-adic / mod-8 images of abelian surfaces (GSp₄) over Q; Weil restrictions of
elliptic curves over imaginary quadratic fields; (N,N)-split genus-2 Jacobians.
- **No RZB-type classification for abelian surfaces exists.** Partial results:
  - Brumer–Kramer, arXiv:1701.01890: large 2-adic image; non-existence of abelian surfaces over Q of
    small conductor, via discriminant bounds;
  - Vasiu, math/0307097: surjectivity criteria;
  - Hennessey–Kermorgant–Zhu, arXiv:2510.06423: mod-5 images of LMFDB genus-2 curves;
  - Bruin–Doerksen, arXiv:0902.3480: arithmetic of (4,4)-split genus-2 Jacobians;
  - Fité–Guitart, arXiv:1511.02322: Weil restrictions of CM curves;
  - Archiv Math. 2019 (doi 10.1007/s00013-019-01383-w): BSD over Q(⁴√5) via genus-2 curves. Not relevant.
- The Brumer–Kramer method needs bounded conductor, so it is B1. Verdict in docs/14 addendum 6.

## Seventeenth literature check (Dec 6, 2026, ~4:50 PM MST): cuboids over Q(i)
Search: perfect cuboids with Gaussian-integer edges and diagonals. Found Colman (Fibonacci Quart. 32,
1994): a Gaussian cuboid with some zero diagonal, plus the open question of an all-nonzero one. Nothing
later. Our search (docs/16 addendum) finds none with coordinates ≤ 200, where ≈ 0.11 are expected.

## Eighteenth literature check (Dec 6, 2026, ~5:30 PM MST): finiteness methods for surfaces
Lawrence–Venkatesh and its descendants:
- Betts–Stix arXiv:2204.13674;
- Baldi–Klingler–Ullmo arXiv:2112.13040;
- Lawrence–Sawin (Shafarevich for hypersurfaces in abelian varieties);
- Javanpeykar et al.;
- arXiv:1907.13536, arXiv:2401.04981.

No unconditional non-density result for rational points on simply connected surfaces of general type
was found. All the methods need S-integrality with S fixed, plus big monodromy. Analysis in docs/18.

## Nineteenth literature check (Dec 7, 2026, ~1:00 AM MST): Kani's slides and Colman's paper (now read)
**Kani, "Perfect Cuboids and the Box Variety"** (CMS, McMaster, Dec 7, 2014; queensu.ca slides).
- History:
  - Korec (1992): max(a, b, c) > 4·10⁹ for any perfect cuboid.
  - van Luijk (2000 thesis): B has 48 singularities, B̃ is of general type, and there are 92 curves
    of genus ≤ 1: 24 over Q (abc = 0), 8 rational curves over Q(i), 60 elliptic curves over Q(√2, i).
- Stoll–Testa (2010): |Aut| = 1536; Pic ≅ Z⁶⁴, generated by those 92 curves + 48 exceptional curves.
  Conjecture [ST]: the exceptional set E(B) is exactly these 92 curves.
- **[ST] + Lang ⇒ finitely many perfect cuboids.** This is our row 12, stated in 2014.
- Kani's Theorem 3: every *modular* curve of genus ≤ 1 on B (image of a Hecke graph T(α), or cuspidal)
  is among the 92.
  - Proof: det α ≥ 3 gives genus ≥ 3 via X₀(4, n); det α = 1 gives genus ≤ 1 ⇔ ord(α) | 8;
    det α = 2 gives genus ≥ 3 via X₀(8, 2), which has genus 17.
  - Hence **[ST] ⇔ (*): every genus ≤ 1 curve on B is modular or cuspidal.**
- Kani's suggested route: refine Bakker–Tsimerman (hyperbolicity of Z_p for p ≫ 0, not effective) to
  prove (*) at level 8.
- Relation to our work:
  - docs/03 (unramified rational curves = the 32 conics) proves the unramified case of (*) for genus 0.
  - docs/11 (Y ⇒ R) is the octahedral case.
  - **The next depth target (R5) = Kani's (*).**

**Colman, Fibonacci Quart. 32 (1994) 266–268.**
- A parametric family (2.4) with integer x, y and all diagonals integer, but z² a binary form of degree 16
  in (α, β).
  - (α, β) = (1, 1) gives 576, 520, z² = 618849 (the smallest real one).
  - (1, 3) gives 63, 60, z² = −3344.
- Setting 25α⁴ − 6α²β² + β⁴ = 0 gives a Gaussian cuboid (4, 3, 5i) with **space diagonal 0**, i.e.
  degenerate.
- Closing question, verbatim: "It would be interesting to know if it is possible to have a solution in
  Gaussian integers such that xyzuvwt ≠ 0." This confirms that the Q(i) probe of docs/16 is Colman's open
  question.

## Twentieth literature check (Dec 7, 2026): Kani–Schanz quotients and the box variety
- Kani–Schanz 1998, Thm 4, via Frengley arXiv:2408.09830, Thm 1.2: Z_{8,1} rational; Z_{8,3}, Z_{8,5}
  elliptic K3; Z_{8,7} elliptic with κ = 1.
- Chen arXiv:1405.6385: equations for the level-8 twists and their link to the Kani–Schanz surfaces.
- No source uses B → Z_{8,r} (a quasi-étale S₄-cover) to study curves on the box variety. The transfer
  in docs/19 appears to be new.


## Twenty-first literature check (Dec 8, 2026): body-diagonal prime factors and common hypotenuses

Triggered by the three-scaled-hypotenuse calculation in docs/24. The archive check found direct prior art:

- **Roberts (2010), “Some constraints on the existence of a perfect cuboid,” AustMS Gazette 37, 29–31, Theorem 3.** Proves every prime factor of the primitive space diagonal is 1 mod 4, using the three common-hypotenuse identities
  `g²=a²+d_bc²=b²+d_ac²=c²+d_ab²`.
  Source: https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- **Korec (1992), “Lower bounds for perfect rational cuboids,” Mathematica Slovaca 42, Theorem 5.1.** The space diagonal is neither a prime power nor a product of two primes.
  Source: https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- **yachi/lean-playground.** The Lean formalization includes `IsPerfectCuboid.prime_dvd_space_diagonal` and formalizes Korec's two factorization exclusions:
  https://github.com/yachi/lean-playground
- **AMRAL, “Which body diagonals a perfect cuboid can have” (2026-11-08, v0.1).** Directly works in a common-hypotenuse framework, re-derives Korec's p^e and pq cases, and studies the p²q frontier (22 orbits left open). It explicitly says it does not solve the perfect-cuboid problem:
  https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

**Impact on our work.** The conclusion that all prime divisors of g are 1 mod 4 is emphatically not new. The exact gcd/lcm identities for h_i=g/r_i follow immediately from the pairwise-coprime scale lemma; this search did not locate those formulas verbatim, but they are elementary repackaging and are not to be presented as a research advance. More importantly, the AMRAL common-hypotenuse programme is a close, recent neighbouring line and must be checked before further work on fixed-g factorization, Gaussian prime representations, or leg-state relations. We should inspect its precursor archive and compare exact variables before entering that territory.


## Twenty-second literature/archive check (Dec 8, 2026): Gaussian sources and common hypotenuses

A broad archive sweep found a substantial neighbouring AMRAL perfect-cuboid programme that was absent from our prior literature file:
- PC–GSC GSC-00 through GSC-10 (Nov 23, 2026), on shared hypotenuses, square relations, Gaussian sources, and (p^2q)/(p^3q) orbit reductions. Hub: https://amral.evemisslab.com/en/research-packages/pc-gsc/
- Perfect Cuboid × PITC R23 (Nov 21): Gaussian source completeness and exact gcd profiles for (g=p^2q^2).
- R24: finite Gaussian source-index formalization and common-hypotenuse transfer.
- R25: dual Gaussian–Euclid source certificates and gcd-stratified coverage.
- R26: parity normalization and 2-adic separation.
- Hub and index: https://amral.evemisslab.com/en/perfect-cuboid/ and https://amral.evemisslab.com/en/links/

The AMRAL overview explicitly states that the site has not reviewed packages one by one; its replay-level labels are draft metadata. These are therefore important prior-art leads, not independently verified theorems. Nonetheless, the titles and stated scopes overlap our docs/21–24 line closely enough that the latter's novelty is unresolved and the Gaussian/common-hypotenuse branch is paused pending line-by-line comparison.

Also found:
- Wongpradit–Sangwisut, *The group of primitive Pythagorean triples over Gaussian integers*, Heliyon 9 (2023), e16747: group structure and fixed-hypotenuse enumeration. https://doi.org/10.1016/j.heliyon.2023.e16747
- Yuan Si, *Arithmetic constraints and covering curves for rational distances in a square* (Zenodo, Oct 25 2026), and *Gaussian-Field Reduction, Exact p-Adic Logarithms, and Unconditional Kernel Exclusions for the Rational-Distance Square Problem* (Zenodo v2, Nov 20 2026). These develop opposite-corner squareclasses, Gaussian models, congruent-number elliptic curves and p-adic restrictions. https://zenodo.org/records/23638745 ; https://zenodo.org/records/24410304

Our condition (|s|in Q), (|s^2pm1|in Q) corresponds to rational products of opposite distances from (s) to ({pm1,pm i}), weaker than four individually rational distances. The relationship is adjacent, not yet shown equivalent. See docs/25 for the scope and novelty audit.


## Twenty-third literature/archive check (Dec 8, 2026): finite-proof candidates

### Yelle, arXiv:2602.00239v2

Read the full 8-page PDF, not just the abstract. The triangular-remainder substitution
\[
r=a+b-c,\quad x=c-a,\quad y=c-b
\]
does correctly give \(r^2=2xy\). The three face-gluing equations are also correctly written as linear edge identifications. But the proposed flexible descent (§7.2) does not specify a forced divisibility recurrence or a strictly decreasing positive integer; the assertion that a maximal propagated gcd can be factored out to obtain a smaller configuration is not proved. The rigid subcase assumes primitive face triples and is not general. The Euler brick (44,117,240) explicitly satisfies the unrestricted face-gluing equations with triangular-remainder data
\[
(40,4,200),\quad(90,27,150),\quad(36,81,8).
\]
Thus local face gluing alone cannot be the obstruction; the body-diagonal condition must enter a valid descent. The v2 paper itself says it does not claim to resolve the problem.
Source: https://arxiv.org/pdf/2602.00239

### Peschmann, arXiv:2605.00573v1

Read the full PDF. For the restricted Master-Hit family, the exact decomposition
\[
f_1=g_0^2(\xi^2+\eta^2),\quad
g_0=\gcd(W_1U_2,U_1V_2),\quad
\gcd(\xi,\eta)=1
\]
reduces the existence of a blocker to Conjecture E1: \(\xi^2+\eta^2\) is never a square. The stronger exponent-one blocker outside 29 canonical parameter expressions is Conjecture 4.1. Both remain conjectural; the exponent-one version is computationally verified on 151,575 fully factored Master-Hits. The paper explicitly says it does not prove the Master-Hit parametrization is exhaustive for all body cuboids (Remark 2.3). It also identifies the bottleneck for E1 as a height/discriminant estimate on the elliptic fibres (lines 727–764 of the PDF).
Source: https://arxiv.org/pdf/2605.00573

**Route assessment.** Conjecture E1 is a finite-dimensional Diophantine subproblem and worth retaining as a possible bounded algebraic route, but it is not yet a global route: (i) E1 is open, and (ii) Master-Hit coverage of all primitive cuboids is not established. Fixed-(m,n) Mordell–Weil enumeration is rejected as a global strategy because it leaves infinitely many fibres. The next admissible step would be a uniform height/discriminant theorem or a finite reduction to a fixed list of curves, together with a coverage theorem.


## Twenty-fourth literature/archive check (Dec 8, 2026): master-tuple coverage correction and global tail

### Peschmann, arXiv:2604.28072v1 — structural reduction

Read the full HTML text, especially Theorem 2.4 and its proof. It proves that every primitive Euler brick is represented by a unique master tuple up to swapping the two even edges, with the primitive brick obtained by dividing the master-tuple edge triple by
\[
g=\gcd(U_1,U_2).
\]
For odd edge \(X\), let \(d=\gcd(X,Y)\), \(e=\gcd(X,Z)\). The two primitive Pythagorean triples give
\[
U_1=X/d,\quad V_1=Y/d,\qquad U_2=X/e,\quad V_2=Z/e.
\]
Then \(\gcd(d,e)=1\), \(d=U_2/g\), \(e=U_1/g\), and
\[
(X,Y,Z)=g^{-1}(U_1U_2,V_1U_2,U_1V_2).
\]
This corrects the prior statement below that coverage was not established. The odd-edge gcd-product condition \(X=de\) is only the special case \(g=1\), not a necessary condition. For the Euler brick (44,117,240), the master tuple (11,2,8,5) has \(g=39\).

Source: https://arxiv.org/html/2604.28072v1

### Peschmann, arXiv:2605.00573v1 — Conjecture E1 is global after coverage

The decomposition \(f_1=g_0^2(\xi^2+\eta^2)\) and Conjecture E1 remain as stated. With Theorem 2.4 coverage, E1 is a single global obstruction for all primitive perfect cuboids, not a restricted-family conjecture. The exponent-one refinement is stronger than necessary; it is enough to prove that \(\xi^2+\eta^2\) is nonsquare for every master tuple. The paper's own proof discussion (§4.6) identifies a height/discriminant estimate on the elliptic fibres as the unresolved step.

Source: https://arxiv.org/html/2605.00573v1

### Cipollini, arXiv:2609.14526v1 — all 2,040 fibres with m≤100

The paper claims to eliminate the remaining 968 fibres after Peschmann's 1,072, completing all admissible master fibres with \(m\le100\). It explicitly states this remains a bounded-fibre theorem. The tail estimate is now supported on the specific fibre (71,64): an external independent audit rebuilt its p-adic inputs, and the coefficient proof extends from Bianchi–Padurariu Prop. 3.12 because the two degree-eight maps have only simple ramification. The recorded hypotheses (ordinary, non-anomalous primes and v_p(alpha_i)=-1) yield a stronger all-order bound there; see `docs/26` §2.39. This does not certify the other p-adic fibres or the full 968-fibre computation.

Source: https://arxiv.org/abs/2609.14526

### Yi Yu, Zenodo 10.5281/zenodo.24702719 (Dec 1, 2026) — prime/cofactor edge bound

The indexed abstract claims that for each edge \(a\) of a primitive perfect cuboid, with \(N=a\) if odd and \(N=a/2\) if even, every exact prime-power factor \(p^k\parallel N\) with cofactor \(m=N/p^k\) satisfies \(p\le m^2\). In particular no edge is \(4p^k\) for \(p\ge5\). The preprint declares itself AI-produced, not Lean-formalized, and not human peer-reviewed. We have checked only the indexed statement, not the proof. The inequality is global but does not bound the cofactor, so alone it does not yield a finite prime-support or height bound.

Source: https://zenodo.org/records/24702719


### Condition-D elliptic-fibration attempt (AtomGit archive, Dec 4, 2026)

A public AI-generated research archive proposes a finite global route through an elliptic fibration \(E_\lambda\), claiming uniform rank zero and no 8-torsion. The fixed-curve architecture is worth noting, but the rank-zero claim is not established by its detailed 2-descent note.

For the transformed curve \(E_a:W^2=(X^2-1)(2X+a)\), \(a=k^2-2\), the note writes
\[
(e_1-e_2)(e_1-e_3)=2(1+a/2)=k^2,
\]
then immediately refers to the squarefree part of \(2k^2\), an arithmetic mismatch. In standard 2-isogeny coordinates the curve is
\[
y^2=x(x^2+(k^2+4)x+4k^2),
\]
and its 2-isogenous partner has constant term \((k^2-4)^2\). The descent candidate classes are squarefree divisors of these coefficients (subject to quartic and local conditions), so their prime supports involve the unbounded factors of \(k\) and \(k^2-4\). A fixed squarefree part does not give a four-class bound. The detailed note itself says its Selmer calculation is simplified, checks only finitely many primes on 40 fibres, and leaves complete local solubility open. Its README's later “rank zero for all \(\lambda\)” assertion is not justified.

The same archive leaves a fixed octic factor O0 without a rigorous normalization/Jacobian-rank or complete rational-point determination; bounded point searches are not a proof. Therefore this is a finite-length architecture only conditionally on two missing results (uniform full 2-descent and O0 arithmetic), not a current proof.

Sources:
- https://gitcode.com/2401_87097737/perfect-cuboid-studperfect-cuboid-studyy
- https://gitcode.com/2401_87097737/perfect-cuboid-studperfect-cuboid-studyy/blob/main/notes/2026-12-04-2descent-E-lambda.md
- https://gitcode.com/2401_87097737/perfect-cuboid-studperfect-cuboid-studyy/blob/main/notes/2026-12-03-8torsion-final-archive.md


### Withdrawn: the earlier no-\(T_2\)-lift calculation

The earlier statement that \(F(P+T_2)/F(P)=F(P)^{-3}\), and hence that translation by \(T_2\) does not lift, is **wrong and withdrawn**. The correct identity for \(2T=T_2\) is
\[
F(P+T_2)=F(P)^{-1},
\]
so
\[
\upsilon(P,z)=(P+T_2,1/z)
\]
is a valid automorphism. The previous argument tested only square-multiplier lifts and missed the reciprocal lift. Do not cite the no-lift conclusion or any result depending on it.

### Correct translation lifts and the free \(V_4\) action

For the actual rational order-four point \(T\) with \(2T=T_2\), the translation identities give
\[
F(P+T_1)=F(P),\qquad F(P+T_2)=F(P)^{-1}.
\]
Thus \(\sigma(P,z)=(P+T_1,z)\) and \(\upsilon(P,z)=(P+T_2,1/z)\) generate a free \(V_4\)-action. The quotient has genus two by Riemann–Hurwitz. This action is distinct from the non-étale \(V_4\) generated by the deck involution and \(\sigma\), which gives the two Prym surfaces \(A_+,A_-\). See docs/26 §2.12.

**Torsion-label audit:** Peschmann §5.4(c) states \(2T_4=T_1=(-A,0)\) for a rational point \(T_4\) of order four. But the halving equation is \(x^2+2Ax+4=0\), with discriminant \(4(A^2-4)=-64c^2\kappa^2<0\) in the nondegenerate real family. The rational 4-torsion points instead halve \(T_2=(2,0)\); for example \(T=(2+4\kappa,8\kappa(1+\kappa))\). This appears to be a \(T_1/T_2\) label error in that line of the source. The genus-five cover used in the following calculations is the one associated with the actual rational \(T\).

### Corrected genus-five symmetry and Prym decomposition

The inversion lift
\[
\rho(P,z)=\left(-P,\frac{iz}{f(P+T)}\right)
\]
satisfies \(\rho^2=\delta\), \(\rho\sigma\rho^{-1}=\delta\sigma\), and commutes with \(\upsilon\). Thus the generated group is \(D_8\times C_2\). The quotient \(G=C_T/\langle\rho\sigma\rangle\) is genus two and has the model
\[
W^2=-i\,q(q^2-4)(q^2+4i\kappa q-4).
\]
It is bielliptic, with elliptic quotients
\[
E_1:Y^2=X(X+4\kappa)(X-4),\qquad
E_2:Y^2=X(X+4\kappa)(X+4).
\]
The Prym surface satisfies \(A_{+,\mathbb Q(i)}\sim E_{1,\mathbb Q(i)}\times E_{2,\mathbb Q(i)}\), and the two rational Prym surfaces are quadratic twists by \(-1\). Therefore
\[
J(C_T)\sim_{\mathbb Q}
E_A\times E_1\times E_1^{(-1)}\times E_2\times E_2^{(-1)}.
\]
This is an explicit five-elliptic decomposition up to \(\mathbb Q\)-isogeny. It answers the structural decomposition gap in Peschmann §8 for the rational \(2T=T_2\) cover, but does not bound the sum of the five ranks uniformly.

**Prior art:** AMRAL Radical-FDRS R4 gives a five-elliptic decomposition for a different fixed-\(n\) genus-five fiber. No isomorphism with this Peschmann cover has been established. Kani–Rosen and bielliptic genus-two decomposition are standard; the exact application to this family is potentially new, not claimed novel.

Sources:
- Peschmann, arXiv:2604.09328v1, §§5 and 8: https://arxiv.org/html/2604.09328v1
- AMRAL Radical-FDRS R4: https://amral.evemisslab.com/en/perfect-cuboid/radical-fdrs/files/Perfect_Cuboid_Radical_FDRS_R4_Conic_Elliptic_FiveFactor_Decomposition.md
- AMRAL Radical-FDRS overview: https://amral.evemisslab.com/en/perfect-cuboid/radical-fdrs/



### Genus-five decomposition prior art and elliptic-Chabauty methods

The five-elliptic decomposition is a known phenomenon, not a new general theorem.

- Andrew Bremner, “Some special curves of genus 5,” *Acta Arithmetica* 79 (1997), 41–51, DOI [10.4064/aa-79-1-41-51](https://doi.org/10.4064/aa-79-1-41-51). For curves that are intersections of three diagonal quadrics in \(\mathbb P^4\), the Jacobian is isogenous to a product of five elliptic curves. The present \(C_T\) has a different explicitly exhibited \(D_8\times C_2\)-type and order-32 symmetry structure, but §§2.18–2.19 of docs/26 now show that it is itself a diagonal genus-five curve over \(\mathbb Q\), with five rational branch values. Bremner's result is prior art for the general diagonal-curve/Jacobian splitting phenomenon, not evidence that our particular branch-coordinate calculation is new.
- Michael Stoll, “Diagonal genus 5 curves, elliptic curves over \(\mathbb Q(t)\), and rational diophantine quintuples” (2018), https://www.mathe2.uni-bayreuth.de/stoll/papers/dioph5.pdf. Stoll uses the five-elliptic isogeny, a large rational 2-torsion subgroup, étale double covers, and elliptic-curve Chabauty. He notes that for a typical rational point on a diagonal genus-five curve, the five elliptic factors acquire positive rank, so ordinary Chabauty is often unavailable. This is a promising methodological analogue, not a direct theorem for \(C_T\).
- A separate AI-generated archive, https://github.com/weiqi-kids/perfect-cuboid-problem, studies a different joint genus-five system \(e^2=5q^4-16q^2+20,\ g^2=5q^4+20\) and related genus-two quotients. No birational equivalence with \(C_T\) was found; its calculations are a lead, not independent certification.

The rational \(G_8=(\mathbb Z/2)^3\)-action in docs/26 §2.17 gives a five-elliptic character decomposition of \(J(C_T)\). The immediate comparison with Stoll is therefore the exact kernel of the isogeny to the five elliptic factors and the associated covering collection. The fact that the factors are elliptic is not sufficient by itself to import Stoll's method.


- David Swinarski, “Finding equations of a 1-parameter family of genus 5 Riemann surfaces with 32 automorphisms,” https://faculty.fordham.edu/dswinarski/RiemannSurfaceAutomorphisms/Genus-5/Genus-5-32-27.htm. This gives the SmallGroups-library group \((32,27)\), signature \((2,2,2,4)\), and the canonical three-quadric family above. The group and signature derived for \(C_T\) match exactly. The quotient elliptic invariant suggests \(c_8=\pm4(1-\kappa)/(1+\kappa)\) up to Legendre transformations, but the isomorphism of marked Galois covers has not yet been established.


**Stoll-method status for \(C_T\).** The explicit quotient coordinate and branch set in docs/26 §2.19 verify the diagonal genus-five hypotheses. The rational point above \(O\in E_A(\mathbb Q)\) ensures the ten conics in Stoll's construction have rational points. The remaining work is to determine the four twist classes in the diagonal equations and carry out the covering/Selmer calculations uniformly in the Pythagorean parameter; per-fiber application is not a global cuboid exclusion.


### Legendre elliptic surfaces and specialization caveat

- Jerson Caro and Hector Pasten, “On the fibres of an elliptic surface where the rank does not jump,” *Bull. Austral. Math. Soc.* 108 (2023), 276–282, DOI [10.1017/S0004972722001368](https://doi.org/10.1017/S0004972722001368). They record the standard Legendre elliptic surface \(y^2=x(x+1)(x+\lambda)\), with fibers \(I_2,I_2,I_2^*\) at \(0,-1,\infty\), and show that infinitely many rank-nonjumping fibers would follow conditionally from infinitely many Mersenne primes. This is relevant background for the Legendre pullbacks in docs/26 §2.20; it does not give a bound for every rational specialization.
- The \(I_2^4I_4^4\) K3 configuration in §2.20 is obtained here by a specific degree-four ramified base change of the standard Legendre surface. The Shioda–Tate bound \(\operatorname{rk}E_i(\overline{\mathbb Q}(r))\le2\) is an application of standard elliptic-surface theory, not a novelty claim. The targeted search did not establish whether this exact base change or its Mordell–Weil group has appeared previously.



**Local normalization technique.** In docs/26 §2.22, the four quadratic-character twists are recovered from a single rational branch point: expand the quotient coordinate and a rational uniformizer on the original double cover, then use the rationality of the pulled-back canonical differentials \(dt/Y_i\). This avoids constructing each quotient map globally. It is a method-specific calculation here, not a general novelty claim.


**Common-field reduction for the Stoll covers.** Docs/26 §2.29 shows that the ten conic coefficient vectors have squareclasses in \(\langle-1,\kappa\rangle\), because \(1\pm\kappa\) are squares for the Pythagorean parameter. Thus all 90 Stoll quartic algebras lie in \(\mathbb Q(i,\sqrt\kappa)\). This is a special simplification of the present family; it does not imply uniform rank bounds.


**Stoll Case-2 rank audit for the cuboid diagonal curve.** Docs/26 §2.30 derives the genus-one model for \(T=[D_{01}-D_{02}]\). Its quartic étale algebra splits completely; the four factors are two copies each of two elliptic curves of generic rank one over \(\mathbb Q(q)\). The total rank is four, so the strict elliptic-Chabauty rank bound fails generically for this cover. This is a case-specific negative result, not an obstruction to the other 29 kernel classes.


**Case-1 Stoll cover and its rank.** Docs/26 §2.31 shows that the P0-normalized twist for the degree-four étale algebra for \(T=[D_{01}-D_{23}]\) is \(\mathbb Q(i)(r)\times\mathbb Q(i)(r)\), with rank one on each component and total Weil-restriction rank two. The calculation uses the standard quadratic-twist decomposition in a quadratic function-field extension. Prior art includes Stoll's diagonal-genus-five covering method (2019) and Dujella–Gusić–Lasić, *On quadratic twists of elliptic curves \(y^2=x(x-1)(x-\lambda)\)* (2014), which constructs rank-two twists over quadratic function-field extensions. The precise cuboid specialization and Galois-eigenspace calculation are not identified in those sources; treat this as a targeted-search result, not a novelty claim.


### Biquadratic Legendre twists and the extremal \(E_A\) surface (Dec 8, 2026)

- The decomposition of Mordell–Weil rank under a biquadratic extension into the four quadratic-twist eigenspaces is standard Galois representation theory. The Legendre surface with fibers \(I_2,I_2,I_2^*\) and geometric rank zero is also standard; see Caro–Pasten (2023), DOI 10.1017/S0004972722001368, already cited above, and the Legendre-surface discussion in the literature on elliptic modular surfaces.
- A targeted search for the exact configuration \(I_2^4I_4^4\) together with the parameter \(\kappa=4r(1-r^2)/(1+r^2)^2\) did not locate the same pullback or its \(V_4\)-twist decomposition. This is only a limited search result; no novelty claim is made.
- Docs/26 §2.35 applies the standard \(V_4\) decomposition to this degree-four map. The two nontrivial rank-one geometric twist eigenspaces are explicit, but their generators transform by nontrivial quadratic characters, giving arithmetic rank zero over both \(\mathbb Q(\kappa)\) and \(\mathbb Q(i)(\kappa)\). The finite-field checks are reproducible in scripts/legendre_v4_twist_checks.py.
- Docs/26 §2.36 gives the \(E_A\) surface the configuration \(I_4^8I_8^2\). Its trivial lattice already has rank \(40=h^{1,1}\), so its geometric Mordell–Weil rank is zero. A targeted exact-configuration search did not locate this particular surface; Shioda–Tate and the fiber calculations are standard tools, and the result is not presented as a novelty claim.
- Together these calculations prove \(\operatorname{rk}J(C_T)(\mathbb Q(r))=0\), while the geometric rank is eight. This is a generic function-field statement only. No source found in this search provides a uniform upper bound for the ranks of all rational specializations \(J(C_{T,r_0})(\mathbb Q)\); the specialization gap remains open.


### Dem'yanenko–Manin and the rank-jump obstruction (Dec 8, 2026)

- Roberto Hernández, “Rational points on a family of genus 3 hyperelliptic curves,” *Journal of Number Theory* 286 (2026), 67–90, DOI 10.1016/j.jnt.2026.02.008; arXiv:2510.17791. The paper uses two independent maps from a genus-three curve to the same elliptic curve when that target has rank one, then derives explicit bounds for the difference of the canonical heights of the two images. Its Dem'yanenko–Manin setup is directly relevant to the genus-five curve, although the equations and maps differ. Primary source: https://escholarship.org/content/qt9kr5b2m2/qt9kr5b2m2_noSplash_c97b85e7c8271a37adf6fae1742a56ec.pdf, especially §§2 and 5.
- Docs/26 §2.37 observes that over \(\mathbb Q(i)\), \(J(C_T)\) is isogenous to \(E_A\times E_1^2\times E_2^2\), giving at least nine independent endomorphisms and nine independent maps \(C_T\to J(C_T)\). Thus the Dem'yanenko–Manin rank threshold for a fixed fiber can be raised from \(5\) to \(9\). This is an application of the established theorem, not a new theorem.
- Caro–Pasten, “On the fibres of an elliptic surface where the rank does not jump,” *Bull. Austral. Math. Soc.* 108 (2023), 276–282, DOI 10.1017/S0004972722001368. Silverman's specialization theorem gives a lower bound on specialized ranks from the generic section rank outside finitely many fibers, not an upper bound. Caro–Pasten note that even equality with the generic rank for infinitely many fibers is not known unconditionally in general; for the Legendre surface they prove it conditionally on infinitely many Mersenne primes. This confirms that our generic rank-zero calculation cannot be used as a uniform upper bound on rational fibers.
- Caro–Pasten's Theorem 2.3 gives \(\operatorname{rk}E(\mathbb Q)\le 2\alpha+\mu-1\) for an elliptic curve admitting a rational 2-isogeny, where \(\alpha,\mu\) count additive and multiplicative places. For our specialized elliptic factors the bad primes divide parameter-dependent discriminants, so \(\alpha+\mu\) is not uniformly bounded by this theorem. It is a useful per-fiber bound, not a global rank bound.


- Stoll (2019), §2, p. 4, explicitly qualifies the orbit-rank observation: for a rational point \(P_0\), the sign-change orbit differences “usually” generate rank one on each elliptic factor, leading to the generic lower bound \(\operatorname{rk}J(\mathbb Q)\ge5\). This is a heuristic/generic observation, not a theorem for every non-branch point. It is exactly why the rank-nine Dem'yanenko–Manin threshold in docs/26 §2.37 needs an adversarial torsion-projection audit before it can be treated as useful for cuboid exclusion. Primary source: https://www.mathe2.uni-bayreuth.de/stoll/papers/dioph5.pdf, §2, p. 4.


### Consolidated route-map audit and late-2026 master-fiber literature (Dec 8, 2026)

- `docs/28_route_map.md` consolidates the failure mechanisms already established in `docs/16` and the detailed audits in `docs/21`–`docs/26`. It deliberately classifies mechanisms rather than whole subjects: e.g. several Gaussian norm identities are tautological, but Gaussian arithmetic itself is not ruled out; generic function-field rank zero is proved, but does not bound specialized ranks.
- Ricky Cipollini, “Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem,” arXiv:2609.14526v1 (13 Sep 2026), https://arxiv.org/abs/2609.14526. The abstract explicitly claims elimination of the remaining 968 admissible master-tuple fibers in the (m\le100) range, completing the 2,040 fibers in that bounded range when combined with Peschmann's 1,072-fiber paper. The abstract also explicitly says this remains a bounded-fiber theorem, not a proof of the full conjecture. It therefore does not close the unbounded master-parameter tail. Our project has now independently checked the local-analytic derivation of the all-order tail estimate for (71,64), using Bianchi–Padurariu Prop. 3.12 and the external audit's recorded hypotheses; see `docs/26` §2.39. The remaining p-adic fibres and the full companion package are not independently certified here. Record the 968-fibre result as a substantial claimed bounded-range advance, not as a global theorem. The earlier machine-generated review at https://pith.science/paper/2609.14526 was an audit lead, not mathematical evidence. A subsequent external audit for (71,64) is available at https://github.com/ProjectThreefold/cuboid-71-64-audit; its analytic tail argument is checked in `docs/26` §2.39, but its computational work has not had specialist review. A public issue reports missing closure-manifest files for (87,40) and (99,28) in the companion package: https://github.com/mrricky22/968-fibers/issues/1.
- Michael Stoll and Damiano Testa, “Curves on the surface of cuboids,” *Mathematics of Computation* (2026), DOI 10.1090/mcom/4238, https://wrap.warwick.ac.uk/id/eprint/48790/. The published abstract reports an explicit determination of the Picard group of the desingularized cuboid surface and a classification of integral curves of degree at most six. This is important surface geometry, but the stated result is not a classification of all rational points and does not by itself decide the perfect-cuboid problem. Do not confuse low-degree curve classification with global rational-point finiteness or nonexistence.


### Congruent-number rank and quarter-triangle developments (Dec 8, 2026)

- Valery Asiryan, “On the Rank Condition for Perfect Cuboids,” arXiv:2610.10643v1 (7 Oct 2026), https://arxiv.org/abs/2610.10643. The abstract claims an unconditional theorem: the three points associated to any positive cuboid configuration on (E_N:y^2=x^3-N^2x) generate a subgroup of rank at least two, even if the ambient curve has higher rank. It repairs a parity gap in Paulsen–West and uses division polynomials, Ingram's primitive-divisor theorem, and a positivity lemma. This is a necessary condition, not an exclusion of rank-two configurations.
- The independent Lean 4/Mathlib project https://github.com/yachi/lean-playground develops a Kummer/2-descent alternative. In a rank-one pattern, one configuration point lies in (U+2E_N(mathbb Q)), forcing (-Nx) and (-2N(x-N)) to be rational squares. It translates this into two square conditions on one of the three derived Pythagorean triangles. The quarter-free hypothesis is not proved there; the project explicitly leaves it open.
- The same project proves a precise quarter-triangle parametrization: for coprime opposite-parity (m>n>0), the quarter condition is equivalent to (m,m-n,m+n) all being squares. It gives the explicit quarter triangle ((49,1200,1201)), so the quarter condition is not impossible for an arbitrary Pythagorean triangle. For a cuboid, the three derived triples are ((ag,bc,de),(bg,ac,df),(cg,ab,ef)). The project's open “Theorem K” asks whether any of these can be a quarter triangle. No claim is made that this is necessary for solving the cuboid problem.
- Our new audit in `docs/29_quarter_triangle_external_audit.md` derives the exact gcd profile of the three derived triangles. If all three are quarter triangles, their three square conditions force (abcg) to be a square, hence (N=2), contradicting that (N) is a congruent number. Thus all three cannot simultaneously be quarter triangles. This does not rule out the rank-one pattern, which currently forces at least one quarter condition, not all three. The combined Kummer relations may contain additional information and remain to be inspected.
- Valery Asiryan, “Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids,” arXiv:2609.38650v2 (29 Sep 2026; v2 listed 1 Oct), https://arxiv.org/abs/2609.38650. The abstract claims that for each fixed positive squarefree invariant (N=\operatorname{sf}(abcg/2)), the number (M(N)) of rational cuboid similarity classes is finite, with (M(N)\le C_0^{1+r_N}), and proves weighted zero density over (N) using a compatibility surface, a real abelian-coset obstruction, quantitative Mordell–Lang, and rank statistics for quadratic twists. This is a substantial per-invariant finiteness theorem if the argument checks; it does **not** imply total finiteness or nonexistence, since (N) is unbounded. A machine-generated review of v1 flags a scope question in the cited quantitative Mordell–Lang theorem and a repair needed in one counting argument; v2 is newer, and we have not checked whether those issues were resolved. Treat the paper's statements as claims pending a primary-text audit, not as independently certified by this project.
- The external Lean repository has not been cloned or built by this project. Its formalization is a valuable source of exact candidate lemmas, not independent certification until we reproduce the relevant Lean build and inspect theorem dependencies. The full quarter-triangle and type-A audit is in `docs/29_quarter_triangle_external_audit.md`.

- **Primary-text scope clarification (Dec 8, 2026).** Asiryan's paper itself is unconditional: Theorem 1 states that the three points in every positive cuboid configuration generate a subgroup of rank at least two. In §§5–6, it specializes Ingram, *A quantitative primitive divisor result for points on elliptic curves*, Lemma 7, to squarefree \(N>0\), non-torsion \(G\) with \(X(G)<0\), and every index \(m\ge3\); it then derives the additive relation among the indices and contradicts the positivity lemma. The external Lean repository currently leaves this primitive-divisor step as a hypothesis in one branch (and leaves a separate QuarterFree hypothesis in its Kummer branch). This is an incomplete formalization, not a reason to downgrade the published theorem to conditional. Our audit has not independently re-proved Ingram's lemma.
- Docs/29 §3.6 rewrites the known positive-configuration compatibility in the \(T_3\)-quarter Euclid parameters. It yields the necessary rational-square condition \(Z\in\mathbb Q^2\) displayed there. This is an exact parameter expression of Asiryan's compatibility equation, not a novelty claim. The bounded diagnostic is reproducible with scripts/quarter_triangle_rank1_search.py; its nine matches are finite exploratory data only.


Late-2026 follow-up: the two elliptic quotients in the genus-five master fibre have additional uniform rank information (see docs/26 §2.42). The E_A curve always has positive rank: after shifting X by W^2, the point (0,UVW) is the known non-torsion point (W^2,UVW) on y^2=x(x-U^2)(x-V^2); this exact statement is posed in Hellegouarch–Schneps (2001), Exercise II(7). For E_UV:y^2=x(x+U^2)(x+V^2), the rational order-four point (UV,UV(U+V)) and the order-eight criterion of Knaf–Selder–Spindler (2020), Theorem 2, imply universal torsion C2 x C4: order eight would force U=a^2,V=b^2 and a^2+b^2 square, contradicting W^2=a^4+b^4 by Fermat. This is a direct corollary of their published criterion, not a new torsion classification. A nondegenerate point on the master curve then gives a non-torsion point in 2E_UV(Q), forcing rank(E_UV(Q)) at least one.


Specific twist-family audit: Naskrecki (Acta Arith. 160 (2013), Lemma 6.5 and Remark 6.6) gives the full geometric Mordell–Weil lattice of the minus-minus family y^2=x(x-(t^2-1)^2)(x-4t^2), with generators P1,P2. Applying the quadratic twist by -1 gives the plus-plus family E_UV. The Galois action on P1 is -1 under both i-conjugation and sqrt(2)-conjugation (the latter follows from the exact group-law identity P1+sigma_{sqrt(2)}(P1)=(4t^2,0)); P2 is rational. Hence the -1 twist has generic rank zero over Q(t), while the -2 twist carries the rank-one direction. This is a deduction from Naskrecki's published lattice, and it addresses the specific (-1,-1,1) sign case in his open Remark 6.6. It does not bound rank jumps in rational specializations; see docs/26 §2.43.


Naskrecki follow-up audit: the 2016 paper “Mordell-Weil ranks of families of elliptic curves parametrized by binary quadratic forms” (arXiv:1609.04715) studies exactly y^2=x(x-alpha a^2)(x-beta b^2) with alpha a^2+beta b^2=gamma c^2. For the master-fibre plus-plus quotient, (alpha,beta,gamma)=(-1,-1,-1); the 2016 Theorem 3.2 lower-bound hypotheses (-2 gamma square or alpha beta gamma square) both fail over Q. Combining the full geometric rank-two lattice and explicit generators from Naskrecki's 2013/2016 work with the extra sqrt(2)-conjugation identity in docs/26 §2.43 gives generic rank zero over Q(t) for this exact sign case. This does not bound ranks of rational specializations and does not close the route.


The twist-character computation in docs/26 §2.43 also determines all four quadratic twists of the Pythagorean function-field curve: the untwisted family and its (-2)-twist have rank one over Q(t), while the (-1)- and 2-twists have rank zero. The (-1)-twist is precisely the master-fibre E_UV quotient. After extending constants to Q(i) or Q(sqrt(2)) it has rank one, and over Q(i,sqrt(2)) rank two; this agrees with Naskrecki 2016, Theorem 3.2, whose squareclass hypotheses become exact once combined with the geometric rank-two lattice.


Master-curve five-factor audit (Dec 8, 2026): Cipollini, arXiv:2609.14526v1, explicitly uses the three pair elliptic quotients \(E_{UV},E_{UW},E_{VW}\) and the triple-product quotient \(E_A\); its negative-branch genus-two analysis also uses the second elliptic quotient \(E_B\), which after a shift is \(y^2=x(x+U^4)(x+V^4)\). Thus the five-factor decomposition is not claimed new. The additional calculation in docs/26 §2.44 is the generic surface-rank audit: \(E_{UW},E_{VW}\) have six \(I_4\) fibers and geometric Mordell–Weil rank zero; \(E_B\) has fibers \(I_8^4I_4^2I_2^4\), \(\chi=4\), and geometric rank zero; \(E_{UV}\) has arithmetic generic rank zero by the Naskrecki twist-character calculation; \(E_A\) has generic rank one. The Kummer and torsion arguments show that a nondegenerate rational point projects non-torsionly to the four factors E_UV, E_UW, E_VW, and E_B. The fifth factor E_A has an independent known non-torsion point on every primitive fiber, so the Jacobian rank is at least five; no claim is made that the candidate's own E_A projection is non-torsion. This gives a simultaneous rank-jump condition and explains why classical Chabauty cannot apply on a candidate fiber. The possible multi-elliptic p-adic height extension remains open; no novelty claim is made for the quotient construction.


Torsion criterion audit: Knaf, Selder, and Spindler, “Four rational squares in arithmetic progressions and a family of elliptic curves with positive Mordell-Weil rank,” Mathematische Semesterberichte 67 (2020), Theorem 2, give exact order-4, order-8, and order-3 criteria for \(y^2=x(x+r)(x+s)\) with positive integer \(r<s\). In particular, order eight occurs iff \(r=a^4,s=b^4\) and \(a^2+b^2\) is a square. This makes the \(E_{UV}\) universal \(C_2\times C_4\) statement a direct corollary after Fermat's \(a^4+b^4=W^2\) obstruction; it is not a standalone novelty claim. The same theorem, plus Fermat's no-square-area-right-triangle result, gives \(C_2\times C_4\) for \(E_{UW}\) and \(E_{VW}\). For \(E_B:y^2=x(x+U^4)(x+V^4)\), the criterion immediately gives order eight because \(U^2+V^2=W^2\), hence torsion \(C_2\times C_8\); this too is known from the general criterion. The candidate's \(E_A\)-projection has not been shown non-torsion; the five-factor rank lower bound instead uses the independent, known positive-rank point on \(E_A\).


Prior-art clarification for the genus-five rank lower bound: Stoll, “Diagonal genus 5 curves, elliptic curves over Q(t), and rational Diophantine quintuples” (2018), §2, already observes that for a rational point on a diagonal genus-five curve, the sign-orbit differences will *usually* give positive rank on each of the five elliptic factors, and hence rank at least five; he explicitly qualifies this as “usually.” Cipollini (arXiv:2609.14526v1), pp. 2 and 6, uses the same master curve, constructs the three pair quotients and \(E_A\), gives explicit halves \(2Q_{ij}=P_{ij}\), \(2Q_A=P_A\), and applies the Kummer parity lemma and rank-one quotient height equations. His negative-branch discussion also uses the second elliptic quotient \(E_B\). Our argument's potentially stronger point is a uniform, pointwise verification for the four factors \(E_{UV},E_{UW},E_{VW},E_B\), using Knaf–Selder–Spindler's torsion criterion, plus the independent positive rank of \(E_A\). This is a candidate strengthening of Stoll's “usually” statement, not a new general genus-five principle. Its novelty and usefulness require further comparison with Cipollini's full companion package and Stoll's detailed orbit calculations.


A further prior-art search found yachi/lean-playground (public GitHub repository). Commit d83f0c5071c4c89dbffae8e82c6f938420d0bbaf dated 2026-10-28 adds LeanPlayground/PerfectCuboid/Kubert.lean: it identifies the fifth quotient \(E''=(X+V^2W^2)(X+U^2W^2)(X+U^2V^2)\) with Kubert's \(C_2\times C_8\) family, explicitly lists its 16 torsion points, and proves that no torsion point with \(X>0\) has \(X+U^2V^2\) square. This is the same cuboid-specific non-torsion fact as the \(E_B\) projection after translation. The same repository's FermatTriangle.lean gives a Lean proof of Fermat's right-triangle square-area theorem and the corollary that \(a^2+b^2\) and \(a^2-b^2\) cannot both be squares. These are public, machine-checkable prior-art artifacts (not a peer-reviewed paper); we have inspected the source but not independently run the build. Therefore the fifth-factor torsion classification/non-torsion argument is not novel here. The remaining possible new statement is a uniform rank-five lower bound for every nondegenerate rational point on this particular genus-five curve, which should be compared against Stoll's “usually rank five” discussion and the full Cipollini companion package before any novelty claim.


### Naskręcki–Verzobio: precise scope of the division-polynomial valuation theorem (Dec 8, 2026)

Naskręcki and Verzobio, “Common valuations of division polynomials,” *Proceedings of the Royal Society of Edinburgh A* 155 (2025), 1646–1660, DOI 10.1017/prm.2024.7, Theorem 1.1, prove that for a minimal model and a point singular modulo a discrete valuation \(v\),
\[
k_{v,n}:=\min\{v(\psi_n(P)^2),v(\phi_n(P))\}
=n^2c_v(P)-c_v(nP),
\]
with the nonsingular-reduction formula \(k_{v,n}=\min\{0,n^2v(x(P))\}\). Their Lemma 3.3 gives
\[
\widehat\lambda_v(nP)=n^2\widehat\lambda_v(P)+v(\psi_n(P))-\frac{n^2-1}{12}v(\Delta)
\]
when \(nP\ne O\). This is directly relevant background for the division-polynomial/local-height part of Cipollini's p-adic height argument. It is not, without an additional analytic argument, a theorem bounding Taylor coefficients of a varying point \(P(T)\) uniformly on p-adic charts. Do not cite it as if it alone proves the all-order coefficient estimate in arXiv:2609.14526v1. The precise distinction and audit checklist are recorded in docs/31.


### Bianchi and Mazur–Tate: local elliptic heights via sigma functions (Dec 8, 2026)

Francesca Bianchi, “Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture,” arXiv:1904.04622v2 (2020), Proposition 2.5 and §2.1.2, gives the ordinary local-height identity
\[
\lambda_p(P)=-2\log_p(\sigma_p(P))
\]
on the formal group and the multiplication relation
\[
\lambda_p([m]P)=m^2\lambda_p(P)-2\log_p(f_m(P)).
\]
In §4.1 she explains that the local expansions of \(\sigma_p([m]Q)\) and the division polynomial \(f_m(Q)\) have the same zeros with the same multiplicities, allowing local-height computations to be expressed through their quotient. Mazur–Stein–Tate, “Computation of p-adic heights and log convergence,” *Documenta Mathematica*, Extra Volume (2006), gives the integral normalization \(\sigma(t)=t+\cdots\in t\mathbb Z_p[[t]]\) at good ordinary primes. These results supply the local analytic input for the sigma/division-polynomial route in docs/34. They do not by themselves prove chart-uniform integrality after pullback to the genus-five curve; that remains an explicit obligation.


### Bianchi's exact residue-disk sigma identity (Dec 8, 2026)

The most directly applicable statement is Bianchi, *Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture*, §4.1, equation (11). For a good ordinary prime, a residue disk represented by \(Q\), and \(m\) prime to \(p\) with \(m\overline Q=O\), it gives
\[
\lambda_p(Q)=-\frac{2}{m^2}\log_p\left(
\frac{\sigma_p^{(\gamma)}(mQ)}{f_m(Q)}
\right).
\]
Here \(\sigma_p^{(\gamma)}\) is the sigma function associated to the local height splitting; in the ordinary case \(\gamma\) is the unit-root Frobenius constant and the function is the Mazur–Tate sigma function. The numerator and division polynomial have the same simple zeros, so the quotient extends analytically across the entire disk. Footnote 7 explicitly says one can take \(m\) to be the order of the reduced point, allowing different \(m\)'s on different disks.

This is stronger and more exact than citing only the formal-group identity \(\lambda_p=-2\log\sigma_p\): it gives the local height on an arbitrary residue disk after prime-to-\(p\) multiplication. It is the key literature input for the finite-disk part of the (38,29) audit. Integrality of the cancelled quotient after pullback, and the exact model/differential normalization, must still be checked for the particular quotient curves.


### Two-rotation genus-five fibration: prior-art boundary (2026-12-13)

A separate two-rotation slice of the Master-Hit plus E1 square conditions yields the genus-five family \(C_r\) and genus-two quotient \(D_r\) recorded in TWO_ROTATION_GENUS5_NO_SECTION_AND_RANK1_2026-12-13.md. The displayed \(D_r\) has a bielliptic involution and maps to a Legendre elliptic surface with six \(I_4\) fibers; torsion-preimage analysis proves that its only \(\mathbb Q(r)\)-points are the six degenerate points in the note.

Prior-art checks:
- The repository's docs/26 family \(C_T\) is a different displayed genus-five cover; its elliptic factors are not obtained from this model by the naive parameter identification \(\kappa=2z/(1+z^2)\).
- AMRAL Radical-FDRS R4/R5--R7 studies a fixed-\(n\) Twin-\(\Psi\) genus-five fiber with a five-elliptic decomposition. One quotient \(j\)-function agrees with \(j(1+z^2)\) under \(z=2n/(1-n^2)\), while the other displayed factors differ at the same parameter in the checks made here. A complete birational/isogeny comparison is unresolved; do not claim the five-factor decomposition itself as novel. [AMRAL R4 note](https://amral.evemisslab.com/en/perfect-cuboid/radical-fdrs/files/Perfect_Cuboid_Radical_FDRS_R4_Conic_Elliptic_FiveFactor_Decomposition.md).
- Ando's genus-five/Prym fibration is another relevant route; no birational identification with the displayed \(C_r\) has been established.

The result claimed here is the explicit function-field no-section classification for the displayed \(D_r\), together with the rank calculation and its exact scope. It does not control isolated rational points on specialized fibers and is not a proof of the universal E1 obstruction.



### Follow-up comparison: AMRAL R5--R7 (2026-12-13)

A more exact comparison with the AMRAL R5--R7 decomposition shows that the elliptic quotient \(E_{1+z^2}\) in the two-rotation genus-two curve is not merely equal in \(j\): after \(z=2n/(1-n^2)\), it is \(\mathbb Q(n)\)-isomorphic to the AMRAL \(E_f(n^2)\) model. The short-Weierstrass \(c_4,c_6\) ratios are \(d^2,d^3\) with \(d=1/[9(1-n^2)^2]\). This is an existing factor, not a novelty claim.

The other displayed factors do not match the AMRAL \(E_0,E_-\) factors by the same-parameter \(j\)-identification checked here. The two-rotation genus-two quotient \(D_r\) has not been identified with the canonical genus-two quotient \(G_n\) in R6/R7. Those notes explicitly state that they do not classify \(G_n(\mathbb Q)\); the torsion-preimage classification in the two-rotation note is therefore a candidate complementary result, but the quotient comparison must be completed before asserting that it fills that exact gap.

