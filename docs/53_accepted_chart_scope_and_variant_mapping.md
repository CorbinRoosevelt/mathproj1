# 53. Accepted-chart scope: what the paper proves and what remains unmapped

Date: 2026-12-08

## Novelty gate and bounded task

- **Question:** Does the paper body itself identify the exact rho-series and chart transformations for each of the 44 Proposition-5 variants, sufficiently to verify that the companion all-order coefficient lemma covers them all?
- **Prior art checked first:** docs/46 (standing novelty gate), docs/51 (exact 44-fiber list and heterogeneous methods), docs/52 (family-level tail dependency), and the pinned native TeX source at the exact commit below. The companion package is not exposed as indexed text in the public subject repository; its only public artifact remains the ZIP already inventoried in docs/48.
- **Known:** The source says 44 fibers use variants of Proposition 5. The generic height equation is written for two rank-one quotient curves. The source states the coefficient lower bound on every accepted chart and defers its all-order proof to `proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md`. The proof of Proposition 5 invokes that tail bound to certify terminal polynomial tests on the actual local disks.
- **Novel delta:** Determine whether the body supplies a per-variant map from the 44 rows to the exact rho expression, quotient pair, chart transformations, and coefficient-lemma hypotheses.
- **Value:** Avoids mistaking a family-level dependency for a verified uniformity theorem across heterogeneous reductions; isolates the exact missing evidence.
- **Pruning condition:** If the body does not contain the per-row mapping and the companion proof is not accessible as text, stop trying to reconstruct it from prose. Resume only when the exact companion proof/index or a specific counterexample becomes available.
- **Effort cap:** One source-level extraction pass; no coefficient experiments or duplicate derivations.

## Direct source findings

Pinned source:
https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/210328/source0.tex

1. The common height mechanism is introduced for two quotient curves (E_B,E_C) of algebraic rank one, with
   [
   \rho(T)=\lambda_B(P_B)-\lambda_C(P_C)
   -\alpha_B L_B(P_B)^2+\alpha_C L_C(P_C)^2.
   ]
   The source then states the all-order coefficient bound on every accepted chart and says the proof is in the companion file.
2. The displayed height/Kummer Proposition assumes exact rank/Kummer/component/Omega data and an exhaustive good-prime disk calculation for that height equation. Its proof explicitly uses the all-order tail estimate to validate terminal tests on the actual disk, including branch and infinity charts.
3. The subsequent paragraph says 44 of the 46 listed fibers use variants of this proposition. It describes the variants collectively as involving three rank-one quotients, direct genus-five calculations, the genus-three/CM bridge, and extra square or component/Kummer conditions.
4. The paper body does not attach those variant labels to individual rows, nor does it list a row-by-row rho, quotient pair, prime, chart center, rescaling, scalar valuation, or finite-precision record.
5. The source separately identifies the eight rank-one height/Kummer cases in the other 74 fibers and lists their quotient pairs and state counts. Their detailed all-order/precision evidence remains based on the user's supplied proof summary, not direct inspection of the companion source.

## Audit conclusion and correction of scope language

**Independently checked / audit finding:** The paper body establishes a family-level logical dependency: Proposition 5's terminal disk condition uses the all-order tail estimate, and the 44 rows are classified as variants of Proposition 5. It does *not*, by itself, expose enough row-level data to independently verify that every distinct geometric variant is implemented through exactly the same rho/chart hypotheses.

Accordingly, do not say that all 44 are 44 identical applications, or that their chart coverage has been independently checked. The accurate statement is:

> The 44 are assigned by the paper to variants of the height/Kummer elimination principle, whose generic terminal disk argument depends on the all-order tail estimate. The exact per-fiber realization of that principle, including any altered rho-series or chart transformations, remains unverified from the paper body.

This qualifies, rather than reverses, the family-level conclusion in docs/52. The eight separately listed rank-one fibers have a more explicit quotient-pair table in the paper and a detailed user-supplied proof summary, but that is not a substitute for source-level inspection of the companion proof.

## Dependency matrix status

| Cohort | Source-level identification | Exact rho/chart map | Tail-hypothesis coverage |
|---|---|---|---|
| 44 Proposition-5 variants | Collective assignment and heterogeneous method description | Not present row-by-row in paper body | Family-level dependency; row-level coverage unresolved |
| 8 rank-one height/Kummer rows | Exact pairs and quotient pairs listed in paper; detailed expansions summarized by user | Supplied summary gives chart/precision details, but companion source not directly inspected | Strongly described in supplied summary; independent source verification pending |

The next useful action is not to fill 44 rows with guesses. It is to inspect the exact companion proof/index and extract the transformation rules and per-fiber records. If the package only has one genuinely uniform chart theorem whose hypotheses cover all transformations, verify those hypotheses once against every transformation class. If no such theorem or mapping exists, record the precise gap.

## Explicitly pruned

- Re-deriving the generic (-4-2\lfloor\log_p(N+1)\rfloor) estimate: prior derivation bridge and literature already recorded in docs/34, docs/38, and docs/43.
- More finite coefficient samples: cannot establish all-order or chart-uniform coverage.
- Inventing a 44-row matrix from the paper's collective prose: the source does not provide the needed row assignments.
- Repeating the public ZIP search/extraction route: already exhausted in docs/48.

## Epistemic labels

- **Known / reproduced:** generic rank-one rho formula, stated all-accepted-chart bound, Proposition-5 dependency, 44-row collective classification.
- **Independent source check:** exact source statements and absence of row-by-row assignments in the inspected paper body.
- **Unresolved:** whether the companion lemma's formal hypotheses cover every transformation class used by the 44 variants; exact source-level chart coverage of the eight supplied replacement proofs.
- **Not claimed:** a new theorem, a counterexample, or proof invalidity.
