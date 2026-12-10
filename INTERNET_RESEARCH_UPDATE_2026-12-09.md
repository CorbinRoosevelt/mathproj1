> **HISTORICAL LITERATURE/ARCHIVE SWEEP.** This long memo contains multiple dated priority recommendations and is retained for provenance. Current literature status and priorities are consolidated in [research/STATUS.md](research/STATUS.md), [research/CLAIM_LEDGER.md](research/CLAIM_LEDGER.md), and [LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md](LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md).

# Internet research update — perfect cuboid project

**Date:** 2026-12-09  
**Repository base:** `CorbinRoosevelt/mathproj1`, `main` at `b0ac989002db502a2d5d0c7ee3bfea12f18d95c3`  
**Purpose:** record a fresh web/literature sweep, source-quality distinctions, corrections to research priorities, and concrete follow-up tasks.  
**Status:** research memo, not a proof of the perfect-cuboid conjecture.

This memo supplements (and does not replace) the existing dated handoff, direction review, literature audit, rank-two Kummer note, and GitHub landscape audit. It is intentionally conservative: a theorem stated in a preprint is distinguished from a result independently replayed in Lean or reproduced from source. Search-index summaries are discovery aids, not proof certificates.

## 1. Executive result

The global perfect-cuboid problem remains open. The fresh search found useful new partial work, but no global nonexistence proof.

The most actionable additions are:

1. **A recent prime–cofactor restriction on edges** (Yi Yu, Zenodo 24702719 / aiXiv 2612.00398, dated 2026-12-01): if $a$ is an edge of a primitive perfect cuboid and $N=a$ for odd $a$, $N=a/2$ for even $a$, then every factorization $N=p^k m$, with $p\nmid m$, satisfies $p\le m^2$. In particular, an edge $4p^k$ with $p\ge5$ is impossible. This is a promising arithmetic filter, but the paper self-identifies as AI-assisted, not Lean-formalized, and not human peer-reviewed; its proof has not been independently audited here.
2. **A new mod-77 family for Sharipov's third cuboid polynomial** (Yi Yu, Zenodo 24700459 / aiXiv 2612.00435, dated 2026-11-30): irreducibility is claimed under (gcd(c,77)=1), (a^2\equiv58c^2\pmod{77}), (b^2\equiv4c^2\pmod{77}). The paper says the full problem remains open and discloses AI derivation/review with no human peer review. Treat it as a family-specific candidate lemma pending proof audit.
3. **A detailed normal form for factorization of the degree-12 third cuboid polynomial** (Valery Asiryan, arXiv:2611.10012, 2026-11-04): 54 of 76 nontrivial complete irreducible degree patterns are excluded; 22 remain. Crucially, the paper explicitly says it does **not** exclude rational roots. Since the cuboid-relevant positive rational root is a square, the relevant residual target is the subset of those 22 patterns containing a reflected pair of rational linear factors. Existing project notes enumerate 12 such patterns. This is a sharper target than attempting all 22 indiscriminately.
4. **An independently recomputed AMRAL research archive** (overview version 0.1, 2026-11-08): it reports 123 source files and 22 independent recomputation runs plus two searches. It states bounded exclusions including body diagonal \(\le10^{12}\), odd edge \(\le10^9\), body diagonal not (p^e) or (pq), and one fixed ratio slice; it leaves 22 open (p^2q) orbits and explicitly says it establishes nothing about global existence. Its account also records that errors were found in the last steps of the fixed-ratio slice. This is valuable as a reproducibility/negative-result index, not as a global theorem.
5. **A conditional Lean “proof framework” repository** (`umpolungfish/perfect_cuboid`) appeared in the wider GitHub search. Its own README says 22 lemmas are proved and three descent axioms remain. The final nonexistence theorem is conditional on those axioms. It is not a proof; the axioms isolate the missing descent step.

The previously identified strongest global arithmetic route remains the congruent-number curve/configuration approach: every cuboid gives a positive configuration on (E_N:y^2=x^3-N^2x), and Asiryan proves that the three configuration points generate a subgroup of rank at least two. This is necessary, not sufficient. Rank-three configurations remain possible and must not be silently excluded.

## 2. Fresh source-by-source findings

### 2.1 Yi Yu: prime–cofactor bound on edges (2026-12-01)

Source:
- https://aixiv.online/abs/2612.00398
- https://zenodo.org/records/24702719

Claim as stated in the abstract: for a primitive perfect cuboid edge (a), put (N=a) if (a) is odd and (N=a/2) if (a) is even. For every factorization
[
N=p^k m,\qquad p\text{ prime},\quad k\ge1,\quad p\nmid m,
]
one has (p\le m^2). In particular, no primitive perfect cuboid has an edge (a=4p^k) for (p\ge5).

**Status and caution.** The public aiXiv record says the paper is AI-assisted (Claude Opus 5.5 and GPT-6.2 variants), written proof, AI-reviewed, not formalized in Lean, and not human peer-reviewed. The Zenodo PDF link was not accessible through the web reader in this audit, so the proof itself has not been checked. Record the statement as a new *claimed partial result*, not as an established project lemma.

**Why it may matter.** It gives a local restriction on the prime-power part of each normalized edge. It could interact with:
- the formal result in `yachi/lean-playground` that every edge has at least three distinct prime factors;
- Gaussian-integer and (p^2q/p^3q) restrictions on the body diagonal;
- the three-parameter product-only reduction in `Kantharr/PerfectCuboidResearch`;
- the prime-support restrictions in the existing `GITHUB_LANDSCAPE_AUDIT_2026-12-09.md`.

Do not combine these statements until the normalizations (primitive edge versus (N=a) or (a/2)), parity conventions, and the precise prime-power factorization are aligned. The immediate audit should reconstruct the argument from the PDF or author source and test its claimed inequality against all known necessary conditions. A finite search can find counterexamples to a proposed corollary, but cannot prove the theorem.

### 2.2 Yi Yu: mod-77 family for the third cuboid polynomial (2026-11-30)

Source:
- https://aixiv.online/abs/2612.00435
- https://zenodo.org/records/24700459

Claim: Sharipov's degree-12 polynomial (F_{a,b,c}) is irreducible over (ℚ) for integer triples satisfying
[
\gcd(c,77)=1,\qquad
a^2\equiv58c^2\pmod{77},\qquad
b^2\equiv4c^2\pmod{77}.
]
The record says the family contains infinitely many triples satisfying the stated conjecture hypotheses, while the full third conjecture remains open.

**Status and caution.** The aiXiv record labels it AI-derived, not Lean-formalized, and not human peer-reviewed. It says the proof uses reductions modulo 7 and 11. This is not a universal irreducibility result, and it is not directly a global perfect-cuboid exclusion until the cuboid parameter map and all exceptional conditions are checked.

**Follow-up.** Compare the congruence family with:
- the existing mod-77 and residue-class notes in the project;
- Asiryan's 22 remaining degree patterns;
- the exact rational-root implication for a cuboid-derived positive root;
- the parameter restrictions (a,b,c>0), pairwise distinct, primitive, and exclusion of the exceptional equal-square relations.

The key question is not simply whether this family is infinite, but whether it covers any of the 12 PCP-relevant retained patterns after the rational-root constraint is imposed.

### 2.3 Asiryan: 54 of 76 factorization patterns excluded (2026-11-04)

Primary source:
- https://arxiv.org/abs/2611.10012
- https://aixiv.online/abs/2611.01009

I opened the full 24-page arXiv PDF. The main normal-form theorem writes the even degree-12 polynomial as a product of:
- at most two factors (t^2+s_i^2);
- even irreducible factors (g_j(t^2)), with signed-square constant terms;
- reflected pairs (H(t)H^\dagger(t)) of non-even irreducible factors.

The proof uses a root-valuation argument, a real-root count, and a uniform 2-adic construction involving Newton polygons, Hensel lifting, and a norm obstruction over (ℚ_2(i)). The resulting conditions leave 22 of 76 nontrivial complete irreducible degree patterns; 54 are ruled out. The paper supplies an exact verification script for the algebraic identities and partition enumeration.

**Important scope statement from the paper:** it does not exclude rational roots. It says the remaining 22 patterns are merely necessary possibilities; it does not assert that any is realized for allowed parameters. Thus this is a factorization-structure theorem, not a proof of Sharipov's third conjecture and not a proof of perfect-cuboid nonexistence.

**PCP-specific refinement already present in this repository.** A cuboid-derived positive rational root is forced by the existing rational-root descent to be a rational square. Therefore the cuboid-relevant cases among the 22 patterns must contain a reflected pair of rational linear factors. The current handoff's §§35–37 enumerate 12 such patterns:
- (10+1+1);
- (8+2+1+1,;8+1^4);
- (6+4+1+1,;6+2+2+1+1,;6+2+1^4,;6+1^6);
- (4+4+2+1+1,;4+4+1^4,;4+2^2+1^4,;4+3^2+1^2,;4+1^8).

This enumeration is a useful exact finite target. Do not conflate the 22 retained patterns with 22 PCP possibilities: ten have no linear factor and cannot encode the required rational root. Conversely, do not assume the 12 patterns are realized.

**Recommended next step.** For each of the 12 patterns, write the factor degrees, reflection pairing, signed constant-term equation, and the positive-square rational-root substitution explicitly. Then test whether the mod-77 family, local residue conditions, prime-cofactor bound, and (p^2q/p^3q) exclusions eliminate any complete pattern or parameter subfamily. Keep a machine-checkable table of hypotheses and conclusions.

### 2.4 AMRAL: 123-file programme and independent recomputation (2026-11-08)

Source:
- https://amral.evemisslab.com/en/perfect-cuboid/papers/overview/
- Evidence is pinned in the page to repository `agent/perfect-cuboid-verification-xuanheng`, commit `ca8c7407d83bc384ebd6dc7fc81da6dbea2cb8ee`; the precursor tree is also referenced at commit `6821ca7`.

The overview describes 123 files (83 packages and 40 standalone documents), with 22 independent recomputation runs and two searches. It reports that the runs used independently written code and planted 135 defects, all caught by their named checks. The overview says:
- no perfect cuboid with body diagonal at most (10^{12});
- no perfect cuboid with odd edge at most (10^9);
- the body diagonal is not (p^e) or (pq), while the (p^2q) case remains at 22 open orbits;
- a fixed edge/body-diagonal ratio (448:1073) slice was closed as a slice, but errors in its last steps were found and corrected in the recomputation.

**Crucial limitations explicitly stated by the source itself.** The overview says the problem remains open, the archive does not bear on global existence, and it does not claim that perfect cuboids do not exist. It also distinguishes files that were not recomputed and says the companion papers contain the full arguments. The fixed-ratio slice review did not independently recompute every analytic component: the page specifically says the function (G), its series, and the subdivision were not recomputed by the proof-side reviewer. Therefore do not cite the overview as a blanket independent proof of every statement in the archive.

**Project use.**
- Use the 22 open (p^2q) orbits as a comparison target for the Rfishmio Lean (p^2q/p^3q) exclusions and the existing AMRAL orbit ledgers.
- Compare exact conventions before treating the 2,040 Peschmann/Cipollini fibers and the AMRAL finite-base orbits as identical.
- The (10^{12}) body-diagonal and (10^9) odd-edge bounds are finite verified ranges, not a proof for all integers.
- Keep the fixed (448:1073) ratio slice separate from the full three-parameter problem.

### 2.5 Conditional Lean framework: umpolungfish/perfect_cuboid

Source: https://github.com/umpolungfish/perfect_cuboid

The repository README describes 22 proved lemmas, three axioms at a proposed descent boundary, and a conditional nonexistence theorem. Its own explanation identifies the missing construction as a descent taking any hypothetical cuboid to a strictly smaller one. The final theorem follows from the well-foundedness of positive integers once that descent is assumed.

**Classification:** useful as an explicit map of a possible infinite-descent proof obligation; not a proof of nonexistence. The axioms are precisely where the global mathematical work remains. The self-modeling/criticality framework around them does not replace the missing descent map. No build was run in this audit.

## 3. Cross-check with the previously audited global and finite-fiber results

The fresh search does not change the main logical separation:

### Global congruent-number configuration

For squarefree (N=\operatorname{sf}(abcg/2)), the cuboid correspondence gives three rational points on
[
E_N:y^2=x^3-N^2x
]
or, in positive normalized coordinates,
[
N\eta_i^2=t_i-t_i^3,quad 0<t_i<1,quad
t_1t_2+t_1t_3+t_2t_3=1.
]
Asiryan's 2026-10-07 paper proves that the three points generate a subgroup of rank at least two, repairing a gap in the earlier Paulsen–West proof by a different argument. This is a necessary condition. It does not imply that the ambient rank is exactly two, and rank-three cases must remain in scope.

Asiryan's 2026-09-29 paper proves finiteness of the number (M(N)) of similarity classes for each fixed squarefree (N), with (M(N)\le C^{1+r_N}), and a weighted zero-density result over (N). Neither statement proves (M(N)=0) for every (N). The fixed-(N) finiteness theorem is useful for bounding the problem within a twist; zero density is an average statement, not a pointwise exclusion.

### Bounded master-tuple fibers

Peschmann's 1,072 and Cipollini's complementary 968 give a claimed exclusion of all 2,040 admissible fibers in the stated (max(m,n)\le100) range. This is still a bounded-fiber theorem. The current 968 branch has evolved since the earlier audit: its current tree contains method directories 09–16 and `proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md`. The old `docs/63` inventory is stale on that point. Nevertheless, the common full-five descent artifacts (`selmer_full2.py`, `full5_968_selmer_sieve.csv`, `full5_hardened_certificate_968.tsv`, `verify_full5_968_hardened.py`) remain absent from the current Cipollini branch tree, and the shared `00_COMMON` directory remains absent. The p-adic all-order height-tail bound and complete chart coverage remain audit gates; absence of the common artifacts is not itself a proof that the paper is false.

### Formal partial exclusions and edge restrictions

The existing external Lean source audit remains important:
- `yachi/lean-playground`: rank-one/Kummer and quarter-triangle reductions, prime-support/face-diagonal restrictions, 91 fiber certificates, and the fifth elliptic quotient; the global rank-two/rank-three problem remains.
- `Rfishmio/perfect-cuboid-p2q-p3q`: Lean theorems excluding body diagonal (p^2q) and (p^3q) families; source/build-log audit is positive, but this project has not independently rebuilt the pinned toolchain.
- `Kantharr/PerfectCuboidResearch`: three-parameter reduction to a square-product condition, with the (y^2=xz) subfamily eliminated and the (y^2\ne xz) product-only family open.
- `nkc-daiki/perfect-cuboid-chabauty`: finite Chabauty work for parameter values through 500; the uniform Jacobian-rank issue remains.
- `drew2apps/perfect-cuboid-census`: complementary finite-base census; the README itself marks some Gaussian two-step and bounded Mordell–Weil sieve work as not independently reviewed or not closed.

Do not add a new finite search count to the global proof ledger unless its search space, normalization, completeness, and certificate replay are explicit.

## 4. Consequences for the active proof programme

### Priority A — close the PCP-relevant degree-pattern subset

This is now a concrete finite subproblem:
1. Start from the 12 patterns in §2.3.
2. For each, impose the rational-square root pair (t\mapsto -t).
3. Impose the exact signed constant-term equation from Asiryan's normal form.
4. Intersect with the mod-77 family only where its hypotheses apply.
5. Add local congruence tests at 2, 7, 11 and primes dividing the parameters.
6. Record whether the result excludes a whole pattern, only a parameter congruence class, or nothing.

A proof table should have columns: pattern, factor degrees, reflection orbits, even factors, sign product, positive rational-root constraint, local conditions, resulting contradiction (if any), formal status, and source.

### Priority B — integrate the prime–cofactor inequality only after auditing it

The claimed (p\le m^2) inequality is potentially useful because the existing programme has strong restrictions on prime support. The safe sequence is:
1. obtain and read the complete PDF;
2. independently derive each valuation and gcd step;
3. formalize the exact primitive normalization;
4. test the theorem's edge cases and the (a=4p^k) corollary with exact arithmetic;
5. only then combine it with the three-distinct-prime-factor edge theorem and the Kantharr kernel reduction.

Avoid a tempting but invalid leap: a restriction on the largest prime-power factor of a single edge does not by itself bound the edge, the body diagonal, or the cuboid.

### Priority C — rank-two Kummer patterns plus rank-three branch

Continue the full three-coordinate Kummer audit already in `RANK_TWO_KUMMER_RESEARCH_2026-12-09.md` and `RANK_TWO_PARITY_AUDIT_2026-12-09.md`. Preserve these guardrails:
- the one-odd (S) Kummer condition alone is realizable for congruent-number triangles and is not a contradiction;
- the actual cuboid-derived quarter-triangle/quarter-pair constraints are stronger and must be applied with their exact parity hypotheses;
- the two-odd (O/T) and all-odd (S) patterns have not been excluded;
- rank-three configurations are not covered by a rank-two relation argument.

### Priority D — keep bounded fiber work as a separate proof track

For the Cipollini 968 branch, audit the uniform p-adic height-tail estimate and the completeness of all accepted charts/terminal root exclusions. For each finite base, compare the exact master-pair convention with Peschmann, the 968 list, and the independent census before counting it as covered. Do not spend cycles rechecking the eight already inspected fibers unless a new global lemma depends on them.

## 5. Research-quality and citation ledger

The following labels should be used in subsequent notes:

| Item | Claim type | Current confidence / handling |
|---|---|---|
| Asiryan rank obstruction, arXiv:2610.10643 | Unconditional theorem in a preprint; source read | Retain as necessary rank-≥2 condition; does not solve PCP |
| Asiryan fixed-(N) finiteness / weighted zero density, arXiv:2609.38650 | Unconditional theorem in a preprint; source read | Retain with exact pointwise-vs-average caveat |
| Asiryan third-polynomial normal form, arXiv:2611.10012 | Unconditional factorization theorem in a preprint; full PDF read | Retain 54/76 exclusion; explicitly does not rule out rational roots |
| Yi Yu prime–cofactor bound, aiXiv:2612.00398 / Zenodo 24702719 | AI-assisted preprint claim; PDF inaccessible in this audit | Lead only; proof not checked, no human peer review |
| Yi Yu mod-77 family, aiXiv:2612.00435 / Zenodo 24700459 | AI-derived preprint claim; PDF inaccessible in this audit | Lead only; family-specific, no human peer review |
| AMRAL crystallization overview, 2026-11-08 | Research-programme audit with pinned evidence and independent recomputation | Use for scope, finite bounds, open orbit inventory, and corrections; not a global theorem |
| Peschmann 1,072 + Cipollini 968 | Bounded-fiber papers | 2,040 bounded fibers only; not global |
| yachi / Rfishmio Lean results | Formalized partial theorems and finite certificates, source-level audited | Valuable exact partial exclusions; independent build status must be stated |
| umpolungfish conditional Lean framework | Theorem conditional on three descent axioms | Not a proof; axioms encode missing descent |

## 6. Immediate tasks and concrete deliverables

1. **Third-polynomial pattern matrix.** Produce a CSV/Markdown table for all 12 PCP-relevant patterns with the exact rational-root, reflection, and signed-constant constraints. The 22-pattern theorem and its verification script should be treated as the starting point, not reproved from scratch.
2. **Prime–cofactor proof audit.** Obtain the Zenodo PDF for 2612.00398, write a line-by-line proof map, and attempt a Lean formalization of the prime-power factor inequality. Include the exact derivation of the (4p^k) exclusion.
3. **Mod-77 verification.** Obtain the Zenodo PDF and independently verify the reductions modulo 7 and 11, including exceptional leading coefficients and gcd conditions. Determine whether any PCP-relevant parameter family is actually covered.
4. **AMRAL orbit crosswalk.** Compare its 22 open (p^2q) orbits with the Rfishmio (p^2q/p^3q) theorem's candidate classes and with the 2,040 bounded master tuples. Publish exact lists and a normalization map.
5. **Global Kummer continuation.** Finish the local-squareclass analysis for the two-odd and all-odd rank-two patterns, but keep rank three as a separate branch.
6. **Cipollini uniformity audit.** Read `PROOF_UNIFORM_HEIGHT_UPGRADES.md` and trace every dependency used by the 52 p-adic-tail-sensitive fibers. Verify all chart coverage and terminal root-exclusion certificates independently.
7. **Do not promote conditional frameworks.** For any Lean project with axioms, print the axiom dependencies of the final theorem and state them in the theorem name or report. A kernel-checked conditional theorem is not an unconditional PCP result.

## 7. Source links

- Asiryan, *On the Rank Condition for Perfect Cuboids*, https://arxiv.org/abs/2610.10643
- Asiryan, *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, https://arxiv.org/abs/2609.38650
- Asiryan, *Excluding 54 of the 76 Nontrivial Factorization Patterns of the Cuboid Polynomial*, https://arxiv.org/abs/2611.10012
- Yi Yu, *A Prime–Cofactor Bound on Edges*, https://aixiv.online/abs/2612.00398 and https://zenodo.org/records/24702719
- Yi Yu, *An Irreducibility Family Modulo 77*, https://aixiv.online/abs/2612.00435 and https://zenodo.org/records/24700459
- AMRAL, *The perfect cuboid at measured strength*, https://amral.evemisslab.com/en/perfect-cuboid/papers/overview/
- AMRAL, *Which body diagonals a perfect cuboid can have*, https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- AMRAL, *FDRS–XDG*, https://amral.evemisslab.com/en/research-packages/fdrs-xdg/
- AMRAL, *Perfect Cuboid × PITC*, https://amral.evemisslab.com/en/research-packages/perfect-cuboid-pitc/
- Peschmann, https://arxiv.org/abs/2604.28072
- Cipollini, https://arxiv.org/abs/2609.14526
- yachi/lean-playground, https://github.com/yachi/lean-playground
- Rfishmio/perfect-cuboid-p2q-p3q, https://github.com/Rfishmio/perfect-cuboid-p2q-p3q
- Kantharr/PerfectCuboidResearch, https://github.com/Kantharr/PerfectCuboidResearch
- nkc-daiki/perfect-cuboid-chabauty, https://github.com/nkc-daiki/perfect-cuboid-chabauty
- umpolungfish/perfect_cuboid, https://github.com/umpolungfish/perfect_cuboid

---

**Bottom line:** the best immediate global-facing targets are (i) the 12 PCP-relevant degree patterns left after the rational-root constraint, and (ii) the rank-two Kummer squareclass patterns with rank three handled separately. The prime–cofactor and mod-77 papers are fresh leads, but their AI-assisted/no-human-peer-review status makes independent proof audit mandatory before using them as established lemmas. The bounded 2,040-fiber programme and AMRAL finite searches remain valuable but cannot be promoted to a global proof.


## 8. Further AMRAL cross-check: the p²q frontier and adjacent packages

A deeper follow-up search opened the full body-diagonal factorization report and two adjacent archive collections.

### 8.1 Exact p²q orbit accounting

Source: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

The crystallized report is more precise than the short overview:
- For (g=p^2q), the seven leg states yield 105 relations.
- Conjugation of the Gaussian prime above (q) organizes these into 57 orbits.
- 15 orbits are closed by elementary arguments.
- 20 more are closed by a 2-adic valuation gate. The paper says the gate's model was tested on 23,562 prime samples, then upgraded to an elementary lemma in the independent review.
- 22 orbits remain open.
- An orbit is only closed if both conjugate relations are excluded. Three programme arguments initially treated only one conjugate; the recomputation checked that all three still hold after repairing the proof obligation.
- The paper explicitly does not claim (p^2q) is impossible. It also says other programme routes (Phases 1B, 1E, and a four-class route through a Pocklington quartic) were not recomputed.

This gives a sharply defined open frontier: **22 of 57 Gaussian-conjugation orbits**, not a blanket p²q exclusion. The 20 2-adic closures are more than a numerical observation according to the report's stated review, but the public overview also specifies what was and was not independently recomputed. Keep the scope attached to the exact 57-orbit reduction and its evidence.

### 8.2 XDG-12 necessary condition for (g=p^2q)

Source: https://amral.evemisslab.com/en/research-packages/fdrs-xdg/

The XDG-12 README claims that for primitive spatial-diagonal shape (g=p^2q), a cuboid would force
[
q\le9p^8.
]
It further claims that for the nine fixed primes
[
p\in\{5,13,17,29,37,41,53,61,73\},
]
the unbounded-(q) subfamily is excluded by certificates, while other (p) remain open.

**Status:** the archive says its site did not rerun these packages and the replay labels are inferred from filenames/README keywords, not a package-by-package review. XDG-01 also expressly says its regression tests are not a proof of nonexistence. Treat the (q\le9p^8) inequality and nine-prime exclusions as audit leads, not established project facts, until the underlying XDG-12 file, code, certificates, and hypotheses are independently checked.

### 8.3 PITC rounds are not a second verified proof line

Source: https://amral.evemisslab.com/en/research-packages/perfect-cuboid-pitc/

The PITC index lists 54 packages from 2026-11-20 to 2026-11-23. Its own page warns:
- R30 did not obtain a Lean kernel pass;
- R46's Lean items are proof candidates not compiled by the kernel;
- R47 is marked Draft / UNCOMPILED;
- the linked proof-gateway repository was internal, so public readers cannot inspect the draft PR or CI records;
- 31 files are downloadable as byte-identical copies, while 23 are withheld;
- replay levels/status labels are drafts inferred from README/file names, and the site did not rerun or review each package.

Thus, do not count the 54 PITC packages as 54 formalized theorems or as independent confirmation of the crystallized body-diagonal paper. They are a catalogue of necessary-condition and modular-obstruction leads with mixed proof status. In particular, an R-round title containing “certified”, “Lean”, or “complete” is not enough to establish a theorem.

### 8.4 Crosswalk deliverable

The next useful finite data artifact is a single orbit ledger with:
- AMRAL (p^2q) orbit ID and both conjugate relation IDs;
- status (elementary / 2-adic / open);
- exact source lemma and proof file;
- whether the orbit is covered by Rfishmio's Lean (p^2q) or (p^3q) theorem;
- whether it overlaps XDG-12's nine fixed-prime certificates;
- whether it appears in any GSC or PITC package;
- independent replay status and unresolved assumptions.

Do not assume that the 22 AMRAL open orbits, the 2,040 master-tuple fibers, and any of the fixed-(p) XDG subfamilies are the same parameter space. Prove the maps between their parameterizations before comparing counts.


## 9. Additional cross-check: perfect-cuboid-study mirror and PC–NTC archive

### 9.1 perfect-cuboid-study (AtomGit mirror)

Source: https://gitcode.com/2401_87097737/perfect-cuboid-studperfect-cuboid-studyy

This appears to be the same `perfect-cuboid-study` line already mentioned in the existing GitHub landscape audit (the README is dated 2026-12-04). The newly opened README is unusually explicit about its trust boundary:
- It says the work is mainly AI-generated (DeepSeek v4.1 flash MAX), the compiler is not a professional mathematician, and the document is not a paper, preprint, or formal proof.
- Its Condition-D route maps rational points on a three-quadric surface to a family (E_\lambda), claims a structural rank-zero result by 2-descent, then attempts to show all rational torsion points are degenerate.
- The remaining 8-torsion issue is reduced to an octic factor (O0). The README says the rational-point search up to height 10,000 matches the expected four singular/infinity points, but the Jacobian rank of (O0) has not been rigorously computed. It explicitly says this is strong numerical evidence, not a completed proof.
- The reported numerical work includes exact Sage `torsion_order` checks for 127,998 parameter values, all with torsion order 8 and no point of order 8, plus finite rational-root searches. These are finite parameter checks; they do not prove the universal absence of 8-torsion.

**Audit conclusion:** this is not a new proof. It is a useful, unusually well-documented example of the exact failure mode to guard against: a universal descent/rank claim followed by finite torsion searches, with the final division-curve Jacobian rank still open. Keep the O0 rank computation as the explicit blocker. Do not promote the 127,998-parameter scan to a universal theorem.

### 9.2 PC–NTC archive (64 rounds, 2026-11-23 to 2026-12-06)

Source: https://amral.evemisslab.com/en/research-packages/pc-ntc/

This is a separate 64-package archive from PITC. Its own page says:
- R01 is a finite replayable configuration search, not a proof, and has no Lean kernel check;
- later rounds embed parents and update an exclusion ledger;
- only five of 64 ZIP packages are downloadable through the site; the other 59 exceed the 5 MiB limit;
- the site did not rerun the packages, and status/replay labels are inferred rather than reviewed.

The archive is a lead index for finite configuration searches and exclusion ledgers, not an independently validated proof line. Keep it separate from the 123-file crystallization programme and from PITC. If a specific PC–NTC round becomes relevant, inspect its paper, parent chain, code, certificates, and checksums; do not infer correctness from the round number or a claimed replay level.


## 10. Final sweep: the three Sharipov conjectures, the latest Lean coverage, and an apparent global-proof claim

This final pass was deliberately aimed at finding a claimed complete proof, checking it against the source code, and identifying which of Sharipov's three polynomial conjectures now remain.

### 10.1 The three-conjecture programme has materially advanced

Sharipov's 2011 paper introduced three polynomial irreducibility conjectures whose combined truth would imply nonexistence of a perfect cuboid. The current landscape is:

| Sharipov component | Latest status found | Scope / caution |
|---|---|---|
| First, degree-8 polynomial | Formalized in Lean 4 in the Google DeepMind `formal-conjectures` project (2026-08-20); also an elementary descent proof is recorded | Machine-checked polynomial irreducibility theorem, not by itself PCP nonexistence |
| Second, degree-10 polynomial | Asiryan claims a proof for all coprime positive (p\ne q), arXiv:2610.25319 (2026-10-18) | Detailed genus-2 rank-one Chabauty–Coleman proof with a Magma rank-bound certificate and exact local arithmetic; not independently replayed in this audit and not Lean-formalized |
| Third, degree-12 polynomial | Still open in full generality | New unconditional factorization normal form excludes 54/76 patterns; project Lean code proves large congruence subfamilies, but no full irreducibility theorem |

Sources:
- Sharipov's original programme: https://arxiv.org/abs/1108.5348
- First-conjecture formalization: https://aixiv.online/abs/2609.01097 and https://github.com/google-deepmind/formal-conjectures
- Second-conjecture proof: https://arxiv.org/abs/2610.25319
- Third-conjecture normal form: https://arxiv.org/abs/2611.10012

**Strategic implication:** the Sharipov route is no longer a balanced three-frontier problem. If the first and second conjectures withstand independent review, the third degree-12 conjecture is the remaining polynomial gate in that route. The perfect-cuboid problem itself is not thereby solved today: the third conjecture is not proved in full, and the second-conjecture paper still deserves independent reproduction.

### 10.2 New second-conjecture proof: why it is more than a finite search

Asiryan's arXiv:2610.25319 reduces a rational linear or quadratic factor of a normalized quintic (P_s) to a rational point or a horizontal conjugate pair on a fixed genus-2 curve. The paper claims:
- a certified upper bound (operatorname{rank} J(mathbb Q)\le1), computed in Magma with class-group bounds set to full Minkowski bounds (the author says this makes the bound unconditional and GRH-free);
- an exact rank-one annihilating differential at 3;
- a complete six-point rational affine list for the auxiliary horizontal-pair model, with a 3-adic integrality argument ensuring every rational point lies in one of the six residue disks;
- exact divisor and local arithmetic certificates in an appendix;
- exclusion of both linear and quadratic factors, followed by a separate argument to show irreducibility survives composition (P_s(t^2)).

The paper explicitly distinguishes its finite-field/residue-disk completeness proof from a bounded-height rational-point search. This is a substantial proof architecture and a high-priority independent-reproduction target. However, this audit read the paper but did not run Magma or independently verify its rank certificate, divisor calculations, and 3-adic local uniqueness proof. Classify as **strong preprint theorem claim; not independently replayed here**, not as a Lean-checked result.

The theorem concerns the second polynomial only. It is not itself a proof of the perfect-cuboid conjecture.

### 10.3 New Lean progress on the third polynomial: 94.77% modular coverage

The current `yachi/lean-playground` main branch now contains a more extensive third-polynomial formalization than the earlier two-prime audit alone captured:
- `ThirdConjectureModP.lean` proves a general two-prime criterion and kernel-checks the modular irreducibility certificates.
- `ThirdConjecture1317.lean` gives a first explicit family covering about 2.73% of residue triples modulo 221.
- `ThirdConjectureMulti.lean` combines 17 primes (13\le p\le79), with 4,880 certified table entries, and states that the resulting criterion proves irreducibility on approximately 94.7728% of all parameter triples modulo their product.
- The coverage calculation is exact and multiplicative over the prime residue classes; the irreducibility certificates themselves are checked in Lean by `decide +kernel`.

This is genuine kernel-checked progress on large explicit congruence classes. It is still not the universal third conjecture: the remaining approximately 5.23% of residue classes are not covered by this check, and the README says these are mostly classes where every prime permits a (6+6) factor-degree split. Moreover, the PCP application has its own positivity, coprimality, distinctness, and non-exceptionality hypotheses; the Lean theorem is stated more broadly in some variables but only when its computed Boolean check succeeds.

Relevant source:
- https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/ThirdConjectureMulti.lean
- https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/ThirdConjecture1317.lean
- https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/ThirdConjectureModP.lean

**New concrete opportunity:** intersect the 94.7728%-coverage residue sieve with the 12 rational-root-compatible factorization patterns left by Asiryan's 54/76 theorem. This could eliminate some remaining PCP-relevant pattern/parameter combinations even if it does not close the full third conjecture. The intersection must be computed on the actual parameter map, not by multiplying percentages or assuming uniform independence.

### 10.4 A public “formal proof of nonexistence” was source-audited and does not prove the conjecture

A Zenodo record (19074228, March 11 2026) and linked repository advertise a Lean 4 formal proof of perfect-cuboid nonexistence:
- https://zenodo.org/records/19074228
- https://github.com/AEjonanonymous/Non-existence-of-Perfect-Cuboids

I inspected the repository README and the complete `NoPerfectCuboids.lean` source file. **The advertised global theorem is not established by that Lean file.** The actual source contains:
1. `parity_wall_consistency`, a valid modular contradiction under the explicitly assumed residues (x^2\equiv4), (y^2\equiv0), (z^2\equiv1\pmod8). It does not prove that every hypothetical perfect cuboid has that residue pattern; the code contains no cuboid structure or theorem deriving those hypotheses from a cuboid.
2. `is_torsion_point`, a definition that simply says (u\in\{0,1,-1\}).
3. `perfection_locus_empty`, which proves a hand-defined polynomial is nonzero on those three assumed values.
4. `no_perfect_cuboid_final`, which assumes both `h_rational_limit : is_torsion_point u` and `h_perfection_req : phi_perfection u = 0`, then combines the previous lemma to obtain False.

The crucial missing bridge is exactly the hard part: no theorem in the file constructs (u) from a cuboid, proves the alleged genus-3 Jacobian has rank zero, proves that every relevant rational point is one of the three hard-coded values, or derives the invented `phi_perfection` equation from the cuboid equations. The source does not define a perfect-cuboid structure at all. The README's numerical residual floor near (10^{-18}) is also not a proof of an exact algebraic nonvanishing statement.

**Verdict:** this is a conditional/vacuous formal contradiction from assumed premises, not a formal proof of perfect-cuboid nonexistence. This conclusion is based on direct source inspection; I did not run its Lean build. Do not cite or use this repository as a mathematical exclusion theorem. If useful, retain it only as an example of why a formal proof audit must inspect theorem hypotheses and the actual bridge from the original problem.

### 10.5 Yelle's “elementary obstruction” is explicitly exploratory, not a global proof

The January 2026 arXiv paper by Stéphane Yelle has an attention-grabbing title and abstract wording about infinite descent. Its own introduction says it is **not** claiming a definitive impossibility result; its conclusion says it does not resolve the perfect-cuboid existence problem and only identifies limitations of the particular cyclic face-gluing strategies considered. The flexible-gluing section describes divisibility propagation as a mechanism but does not supply a universally quantified, verified descent map for every cuboid. The paper should be categorized as exploratory obstruction analysis, not a nonexistence theorem.

Source: https://arxiv.org/abs/2602.00239

### 10.6 Independent current-status cross-check

The final status sweep found no accepted or independently verified global solution. The math.observer problem record reviewed 2026-11-22 still marks the problem open and explicitly says no perfect cuboid is known and no impossibility proof exists. The 2026 Stoll–Testa paper, *Curves on the surface of cuboids*, likewise describes rational cuboids as an open problem while determining the Picard group/Galois module of the desingularized surface. AMRAL's crystallized overview also expressly says its programme does not bear on global existence.

Sources:
- https://math.observer/problems/perfect-cuboid/
- https://wrap.warwick.ac.uk/id/eprint/48790/
- https://amral.evemisslab.com/en/perfect-cuboid/papers/overview/

### 10.7 Final priority order after the last sweep

1. **Third-polynomial residual intersection:** cross the 12 rational-root-compatible factorization patterns with the 94.7728% Lean modular coverage and the exact PCP parameter map. This is the most concrete newly identified finite target.
2. **Independent reproduction of Asiryan's second-conjecture proof:** rerun the Magma rank bound, validate the genus-2 model isomorphism, divisor certificate, exact 3-adic differential, and all six residue-disk arguments.
3. **Audit the AI-assisted prime–cofactor bound and mod-77 families** before using either as a theorem.
4. **Complete the global Kummer rank-two cases**, retaining rank three as a separate case.
5. **Keep bounded fibers and (p^2q) body-diagonal orbits as supporting tracks**, with their precise unresolved frontiers.

The final search did not find a valid global proof. It did find a better-defined route through Sharipov's third polynomial and a purported global Lean proof whose source code makes its missing hypotheses explicit.


### 10.8 New result: a rational-root-specific modular sieve (2026-12-09)

A more direct target than intersecting the 12 PCP-compatible factorization patterns is available: a hypothetical cuboid gives a **rational root** of Sharipov's degree-12 polynomial. Since the polynomial is monic with integer coefficients, that root is an integer, and it remains a linear factor modulo every prime.

Sharipov's Theorem 4.1 in [arXiv:1108.5348](https://arxiv.org/abs/1108.5348) says a perfect cuboid exists iff there are positive coprime integers (a,b,u) and rational t with t>a,b,u, (a+t)(b+t)>2t², and P_{a,b,u}(t)=0. The polynomial is exactly the third cuboid polynomial in the yachi Lean project with its third parameter c=u. The parameters are not the cuboid edges.

I therefore computed, for each prime p, the exact number of triples (a,b,u) in F_p³ for which P_{a,b,u}(T) has at least one root in F_p. Because P is even, write A=a², B=b², C=u² and test the sextic f_{A,B,C}(x²). The script THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py performs exact finite enumeration using only the Python standard library, weighting square classes by their exact numbers of preimages.

For p=13,17,...,79, the local root-allowing counts agree exactly with a separate extraction from the existing Lean factorization tables: a degree-one divisor is possible exactly when the certified factor-degree subset-sum set contains 1. The direct evaluation also reproduces the existing many-prime irreducibility coverage (94.7727673507%) when the full subset-sum sets, rather than just degree 1, are intersected. Additional direct exhaustive root tests were made at p=7,11,83,89,97,101,103,107,109,113,127; these additional counts are exact computations but are not yet Lean-kernel certificates.

Across all primes p≤127, the CRT density of parameter triples surviving every root-possible test is exactly
[
rac{249363848231057807818302960922816129435827070560709028268171008792869695887107962896293214079028125}{319146931220379356409311612904875455466584771988968236005754779580884490194584013578152376734515840932067389}
]
which is approximately 7.81344966337356×10⁻¹⁰ of all residue triples (about 0.0000000781345% survive; 99.9999999218655% are eliminated). For only the 17 Lean-table primes 13≤p≤79, the survival density is approximately 2.92109090416057×10⁻⁶.

This is a strong necessary condition, **not a proof**: every local allowed set is nonempty, so the CRT survivor set is nonempty and has positive density. A concrete coprime, positive, pairwise-distinct, non-exceptional triple (7,280,285) passes all 17 tests for 13≤p≤79; it also admits t=293 under Sharipov's inequalities, but P_{7,280,285}(t) is nonzero for all admissible integer t=286,...,293. Thus the sieve does not itself produce a cuboid.

The formal route is now clearer than the previous 12-pattern intersection: use natDegree_mem_lookupSums with the monic linear divisor X-C(t). Any integer root forces 1 into every prime's lookupSums; if one table omits 1, there is no rational root. Package this as a root-specific Lean Boolean check, then add small kernel-checkable tables for selected extra primes and combine the resulting thin residue restriction with Sharipov's inequalities and other Diophantine constraints.

Detailed derivation, local counts, exact CRT fraction, caveats, and formalization plan: [THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md](THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md). The computation is reproduced by [THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py](THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py).
