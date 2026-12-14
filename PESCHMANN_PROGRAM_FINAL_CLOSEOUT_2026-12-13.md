# Peschmann program: final closeout and dependency boundary

**Date:** 2026-12-13  
**Status:** literature/code audit consolidated; one Paper 1 companion-model error established; Paper 1's actual \(E_A'\) generic rank shown positive; the finite-fibre theorem chain and all remaining limitations classified. This is a closeout of the Peschmann-facing audit, not a proof of the perfect-cuboid conjecture.

## Executive conclusion

The Peschmann work contributes three distinct things and they must not be conflated:

1. **Paper 1:** a genus-three/Kummer/2-descent obstruction program, with a residual descent gap. Its unconditional arguments remain separate from its auxiliary elliptic-rank scan. The latter has a systematic model error for \(E_A'\): the companion script scans a quadratic twist, not the quotient Jacobian defined in the paper. The published count of 54 rank-zero specializations therefore does not describe the actual \(E_A'\) family. The actual family has an explicit non-torsion rational section, so its generic rank is at least one.
2. **Paper 2:** a substantial finite Master-Hit/Mordell-Weil database and an exponent-one blocker program. The universal blocker and E1 statements are conjectures in the paper, not theorems. The reported finite records do not prove those universal statements.
3. **Paper 3:** an unconditional exclusion of 1,072 entire master-tuple fibres with \(\max(m,n)\le100\). Cipollini's subsequent paper claims the complementary 968 fibres, so together the two papers cover all 2,040 admissible fibres in that bounded parameter range. This remains a bounded-fibre result. The all-order p-adic height-tail estimate in Cipollini's companion package is a load-bearing proof component and has not been independently re-derived in this repository.

Accordingly, the Peschmann-facing literature audit is now closed at the level of model identity, claim scope, data consistency, and project relevance. The external 968-fibre tail estimate and the exact generic rank of the actual \(E_A'\) family remain explicitly open audit questions; neither is silently treated as settled.

## 1. Paper-by-paper disposition

| Work | What is established | What is not established |
|---|---|---|
| Paper 1, *Quartic reductions and elliptic obstructions for perfect Euler bricks* (arXiv:2604.09328) | Genus-three quotient construction, Kummer-character obstruction, specified 2-descent exclusions; the paper's separate unconditional arguments remain intact. | The residual descent classes are not eliminated. The auxiliary \(E_A'\) rank-zero scan is not a valid scan of the paper's actual quotient. |
| Paper 2, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (arXiv:2605.00573) | Finite database claims and bounded Mordell-Weil generation, including the reported 1,284,670 Master-Hits and 151,575 fully factored records. | Universal exponent-one blocker and E1 assertions remain conjectures; finite data do not prove them. The full database/factorisation artifacts are hosted separately and were not rebuilt here. |
| Paper 3, *A torsion-intersection proof ... on 1,072 explicit master-tuple fibers* (arXiv:2604.28072) | The 1,072-fibre theorem and its public 2,040-row scan are internally consistent: 1,072 marked proven, split 827 via \(E_3\) and 245 via \(E_{uV}\). | It is bounded by \(\max(m,n)\le100\); it does not prove global nonexistence. Its genus-three fibres are not the repository's fixed genus-five \(s=4\) curve. |
| Cipollini, *Elimination ... of the 968 Remaining Hard Fibers* (arXiv:2609.14526) | Together with Paper 3, the stated theorem covers all 2,040 admissible fibres with \(\max(m,n)\le100\). | The deferred all-order p-adic height-tail derivation remains a load-bearing independent-audit target. Even if fully correct, the theorem is bounded in \((m,n)\), not global. |

### Paper 1: exact correction to the \(E_A'\) rank scan

The actual quotient in Paper 1 is
\[
u^2=\eta^4-4\eta^2+(A(s)+2),\qquad A(s)=2-4c(s)^2,
\]
where
\[
c(s)=\frac{s^4-6s^2+1}{(1+s^2)^2},\qquad
V(s)=\frac{8s(1-s^2)}{(1+s^2)^2},\qquad A(s)+2=V(s)^2.
\]
Its Jacobian is birational to
\[
F_s:\ y^2=x^3+8x^2+(16-4V(s)^2)x,
\]
and has the rational section \(P(s)=(-4,4V(s))\). At \(s=1/4\), good reductions at 19 and 31 give incompatible torsion orders 8 and 10; Mazur's theorem and injectivity of prime-to-\(p\) torsion reduction prove that this section is non-torsion. Therefore
\[
\operatorname{rank} E_A'(\mathbb Q(s))\ge1.
\]
This is a theorem, not a rank heuristic. The exact generic rank is not determined.

The companion script instead uses
\[
F_{\rm code}(s):\ y^2=x^3+\frac2{V(s)}x^2-x-\frac2{V(s)}.
\]
The two models have the same \(j\)-invariant but differ by the quadratic twist
\[
d(s)=-s(1-s^2)
\]
for rational \(0<s<1\). At \(s=1/4\), the twist class is \(-15\): the actual quotient has exact rank one, while the code model has rank zero. The 119-pair exact scan confirms that all 54 code-model rank-zero cases are positive-rank specializations of the actual quotient; the actual quotient has 0 rank-zero, 119 positive-rank, and 0 uncertain cases. This corrects the \(E_A'\) computational evidence only. The companion \(E_A\) model and its 42 reported rank-zero cases are unaffected. The paper's independent Kummer/2-descent theorem is not refuted by this correction.

Primary project records:
- [M-201: exact twist discrepancy](M201_PESCHMANN_EAP_COMPANION_MODEL_TWIST_DISCREPANCY_2026-12-13.md)
- [M-202: generic non-torsion section and 119-pair scan](M202_PESCHMANN_EAP_GENERIC_RANK_ONE_SECTION_AND_SCAN_CORRECTION_2026-12-13.md)
- [successful 119-pair CI run](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49182956598)
- [successful model/twist audit](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49181578578)

### Paper 2: conjecture/data boundary

The paper itself labels the universal exponent-one blocker and E1 claims as conjectures. The reported finite checks are substantial but remain finite. In particular, a code label or database-wide pass must not upgrade Conjecture 4.1 or Conjecture 4.14 to a theorem. The repository's prior-art crosswalk records the exact Gaussian gcd and valuation statements already present in the paper; any claimed novelty must be stated at the narrower physical-atom identification/crosswalk level, not as discovery of the E1 framework.

The companion repository does not contain the full PostgreSQL database and factorisation logs. The published finite counts are recorded as reported and source-checked, not as a full independent rebuild.

### Paper 3 and Cipollini: bounded-fibre boundary

Paper 3's public scan_full_M100.jsonl contains 2,040 records, of which 1,072 are marked proven: 827 by \(E_3\) and 245 by \(E_{uV}\). The four method subtotals in the audit sum to those counts. Cipollini claims the complementary 968 fibres, completing the bounded set of 2,040 admissible pairs.

Cipollini also corrects a printed resultant in Paper 3's genus-three fibre model: use the corrected expression in Cipollini rather than copying the printed Peschmann expression. The correction does not change the smoothness/genus conclusion, but it matters for exact symbolic reproduction.

The p-adic height sieve in Cipollini's paper relies on an all-order coefficient/tail estimate deferred to proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md in the companion package. This repository has not independently derived that estimate or audited every line of its proof. The 968-fibre theorem is therefore recorded as the authors' stated unconditional theorem, with this specific reproducibility/audit dependency visible—not silently certified by our work.

## 2. Boundary with this repository's fixed \(s=4\) genus-five problem

There is no established identification between the genus-three Paper 1 quotient family, the master-tuple genus-three fibres in Paper 3, and the repository's fixed \(s=4\) genus-five \(T_4\) cover. Similar labels such as \(E_A''\), \(E_3\), or \(E_{uV}\) are not evidence of an isomorphism or isogeny.

The exact comparison work rules out a direct rational isomorphism and several small-prime cyclic isogeny routes from the fixed \(E_A''\) to the Paper 3 quotient families; it does not establish a complete isogeny-class exclusion. The repository's fixed \(s=4\) rank/descent results, including the rank-zero determination of its \(E_A''\) factor and the closed \(d=2\) covering, stand on their own certificates. They are not consequences of Peschmann's bounded-fibre theorem.

Thus the Peschmann papers supply valuable methods and bounded slices, but they do not close the repository's remaining global genus-five/Prym or unbounded master-fibre questions.

## 3. Final open-item register

1. **Actual \(E_A'\) exact generic rank:** proved lower bound \(1\); exact rank and a basis over \(\mathbb Q(s)\) remain unknown.
2. **Paper 2 universal blocker/E1:** remain conjectural; finite data are not a proof.
3. **Cipollini all-order p-adic tail estimate:** load-bearing external proof step not independently re-derived here.
4. **Unbounded master-tuple tail:** no uniform argument for arbitrary \((m,n)\) has been established by these papers.
5. **Repository fixed genus-five curve:** no Peschmann quotient/fibre identification currently transfers a theorem to the remaining global rational-point problem.

No item above is disguised as a solved theorem. In particular, the bounded 2,040-fibre result does not imply \(m\le100\) for every hypothetical perfect cuboid.

## 4. Sources and reproducibility

- Peschmann Paper 1: https://arxiv.org/abs/2604.09328
- Peschmann Paper 2: https://arxiv.org/abs/2605.00573
- Peschmann Paper 3: https://arxiv.org/abs/2604.28072
- Cipollini complementary 968-fibre paper: https://arxiv.org/abs/2609.14526
- Peschmann companion code: https://github.com/renpe/euler-brick-obstructions
- Cipollini companion package: https://github.com/mrricky22/968-fibers
- PARI/GP ellrank documentation: https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank

The arXiv records inspected for the three Peschmann papers were v1; no later arXiv revision was located in this audit. This is a search result, not a guarantee that no external correction exists.
