# Standing novelty gate and research ledger

Date: 2026-12-08

This is a mandatory operating protocol for all subsequent research in this
repository. It is intended to prevent rediscovery and repeated low-value
work. A task that fails the gate is not started.

## A. Required preflight for every substantial task

Before doing algebra, coding, computation, or a new literature branch, create
a short task entry with these fields:

1. **Question.** State the exact claim or artifact to investigate.
2. **Prior-art search.** Search, in this order:
   - the paper's exact theorem/equation/table and cited references;
   - the companion archive's index, proof files, scripts, and certificate names;
   - the current research repository and previous audit notes;
   - primary literature/software manuals;
   - independent reviews, issue trackers, and public discussions.
3. **Known result.** State what is already established and cite exact locations.
4. **Novel delta.** State the specific new fact this task could establish:
   a counterexample, a missing hypothesis, an independent certificate,
   a proof gap, a generalization, a reusable checker, or a verified
   compression/pattern. "Understand it better" is not sufficient.
5. **Expected value.** Explain how the result changes the proof status or
   creates a reusable artifact.
6. **Pruning criterion.** State in advance what result means stop.
7. **Effort cap.** Set a bounded first pass. Do not silently expand scope.

If items 2-6 cannot be answered concretely, do not start the task. Instead,
locate the source artifact or ask for the single essential missing artifact.

## B. Novelty classifications

Every result must be labelled one of:

- **Known / reproduced:** already in the paper or literature; no novelty claim.
- **Independent verification:** new independent evidence for an existing claim.
- **Audit finding:** a concrete gap, inconsistency, or correction.
- **New method/tool:** a reusable algorithm or checker not already supplied.
- **New theorem/pattern:** a mathematically new result with prior-art search.
- **Unresolved:** insufficient evidence.

An independent verification can be valuable, but must never be described as
a new theorem. Machine-generated peer-review comments are leads, not proof or
independent validation.

## C. Evidence standard

For every decisive claim, record:
- source path/hash or stable URL;
- exact command/version/arguments where computational;
- input and output hashes where applicable;
- whether the result was independently checked;
- assumptions and remaining gaps.

Never infer a proof from a finite coefficient sample, a bounded search, a
machine review, a summary, or an empty output without a completeness argument.

## D. Stop/review triggers

Immediately stop and reassess if:
- a task repeats an existing derivation without exposing a new dependency;
- the relevant result is already in the companion proof or standard literature;
- the only proposed "test" is a finite numerical sample for an all-order claim;
- the needed artifact is inaccessible and further work would merely speculate;
- two successive steps produce no new evidence.

At each research turn, review whether the active path still has a concrete
novel delta. After three substantial tasks, perform an explicit strategy
review and prune or reaffirm the path.

## E. Current active project priorities

1. Establish the exact scope and proof of
   `proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md`: does it prove the tail estimate
   for every one of the 52 uses (44 Proposition-5 variants plus 8
   rank-one height/Kummer cases), and does it also prove finite-precision
   propagation?
2. Audit one representative full fiber (38,29) only after the tail proof
   scope is clear. The supplied Omega JSON is already reviewed; do not
   repeat its finite enumeration absent a discrepancy.
3. If the companion proof is inaccessible, request only that exact file.
   Do not continue generic derivations or coefficient experiments.

## F. Current novelty ledger (2026-12-08)

| Item | Classification | Decision |
|---|---|---|
| Genus-five reduction and master map | Known / reproduced | Pruned |
| Quotient and Kummer coordinate algebra | Known / reproduced | Pruned |
| Odd-index to 2-primary surjectivity | Known / reproduced | Pruned |
| PARI/Magma algebraic rank-bound route | Known method; transcript check pending | No reruns |
| Division-polynomial local-height identities | Known literature | No generic re-derivation |
| Eight replacement fibers | Same eight rows as paper Table (14) | Not new fiber eliminations |
| Uniform tail estimate | Load-bearing, proof deferred to package | Active |
| (38,29) independent Omega record | User supplied; internal completeness claim reviewed, not fully independently recomputed | Hold pending source chain |
| New cross-fiber pattern/tool | No evidence yet | Do not pursue absent state-level data |

## G. Novelty check of the external machine review

Pith's page for arXiv:2609.14526 contains a machine-generated review (DeepSeek,
15 Sep 2026) that independently flags the deferred all-order tail estimate
as the main vulnerability and says it affects 52 fibers. The page explicitly
states that the review was not checked against the paper by a person, did not
read the code, and has no recorded reading fingerprints. Therefore this is
not independent verification and not a referee finding; it is prior-art for
the *criticism itself*. We must not present rediscovery of this concern as
novel.

The review proposes checking coefficients through N=50 on (38,29). That
finite test can find a counterexample but cannot establish an all-order
bound. A proof still needs a uniform coefficient argument or a certified
majorant valid for all N and all accepted charts.

Source:
https://pith.science/paper/2609.14526
Relevant lines 60-76 (review limitations), 82-103 (tail objection and
finite-N suggestion), 142-148 (load-bearing scope).

## H. Accountability rule

In user-facing updates, report:
- what was checked against prior art before doing it;
- what new evidence resulted;
- whether the task was pruned;
- the next task's novelty delta and stopping condition.

Do not claim "new ground" unless a specific new theorem, pattern, audit defect,
or independently verified certificate has actually been established.


## Main-branch updates after consolidation (2026-12-10)

The canonical working branch is now \`main\`; the branch-specific instructions and snapshot references above are historical. Two later cross-program structural findings have been registered:
- **M-94 (structural synthesis):** the physical derived-triangle character map and the genus-five fifth-factor Kummer map factor through the same \(K_3\) vertex-edge incidence matrix after their respective opposite-edge compressions. This is an exact matrix crosslink, not an arithmetic obstruction. See \`PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md\`.
- **M-95 (exact squareclass refinement):** the legacy Gaussian twist class \(c_1=[(B+iC)/(D-A)]\) is exactly \([2eq_A]\) or \([eq_A]\), selected by the 2-adic ordering of \(B,C\); it is the physical matching class \(Z=[eq_A]\) up to that unit correction. See \`LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md\`.

These results do not change the global priority or the full-five descent gate in Section E. They are repository-level cross-coordinate refinements, not new fiber eliminations and not a proof of E1 or perfect-cuboid nonexistence. External literature priority for these exact formulations remains unchecked.
