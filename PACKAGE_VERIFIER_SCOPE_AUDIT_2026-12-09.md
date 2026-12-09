# Scope audit of the 968-fiber package verifier

**Date:** 2026-12-09  
**Branch inspected:** 968-fibers-(Cipollini), head 00ed220872bb2083c0d9c29f7e4a35717d9f5387  
**Classification:** audit finding about verifier scope; no mathematical defect or counterexample established.

## Novelty gate

- **Prior art:** the package README and verifier on the 968-fibers branch; the existing completion specification in docs/60 and global descent gate in docs/61.
- **Question:** What does the package's advertised verification command actually establish, and which arithmetic proofs does it execute?
- **Known:** the package has a 968-row method index, artifact hashes, replay metadata, and a verifier.
- **Possible delta:** an exact source-level inventory of integrity checks versus executed mathematical certificate checks.
- **Value:** prevents a successful package-integrity run from being mistaken for a replay of all 968 proofs.
- **Pruning condition:** stop once every verifier branch and the optional replay list have been enumerated; do not attempt heavy Sage/Magma replay without the required runtimes and exact package expansion.
- **Effort cap:** inspect only README.md, verify_package.py, replay.py, STATUS.json, REPLAY_INDEX.json, and the method index.

## 1. Independently checked package index

The branch's FIBER_METHOD_INDEX.json was fetched and parsed independently. It contains:

- 968 rows;
- 968 distinct (m,n) pairs;
- 968 rows marked CLOSED_UNCONDITIONAL;
- the exact method counts declared in verify_package.py and README.md.

The counts are 585, 96, 93, 34, 12, 15, 1, 12, 44, 2, 35, 23, 6, 8, 1, and 1, totaling 968.

This verifies the internal index's cardinality, uniqueness, status labels, and method partition. It does not verify that the mathematical argument assigned to any row is correct.

## 2. What the default verifier checks

Source inspection of verify_package.py and replay.py shows that the default command is primarily a package-integrity, accounting, and provenance check. In particular, it checks:

1. Physical file coverage and SHA256 hashes against MANIFEST_SHA256.json.
2. Exact logical alias slices and hashes in ALIASES.json, then expansion of the logical package layout.
3. The 968-row index, unique fiber keys, status labels, and exact method counts.
4. Each method's fiber CSV against the global method index and the expected method name.
5. The paper's 848 + 46 + 74 accounting and selected named fiber subsets.
6. Existence of the paper-cited proof path.
7. Every SOURCE_ARTIFACT_MAP file's existence, SHA256, and byte count.
8. Agreement of method-local ARTIFACT_INDEX files with the global artifact map.
9. Selected atomic/joint/QC certificate hash bindings.
10. Syntax of four replay wrapper scripts, replay-index schema, and required shared replay paths.
11. Agreement of STATUS.json with the 968/0/0/0 status totals.

The nested replay.py --check-only call validates replay-map paths and required shared inputs. It does not execute the mathematical producers or certificate computations.

These are useful and substantial reproducibility checks. They establish that the delivered package is internally consistent with its own manifests and accounting declarations.

## 3. What --certificates executes

The optional --certificates branch iterates only over REPLAY_INDEX.json's self_verifying_legacy_components. That list contains seven scripts:

- Five scripts under 06_BIELLIPTIC_QUADRATIC_CHABAUTY.
- Two scripts under 08_GAUSSIAN_MORDELL_WEIL_CRT.

The verifier does not automatically run every producer or replay script indexed across all 16 method families, nor does it run a separate arithmetic proof for each of the 968 rows. The four repaired replay wrappers are syntax-parsed in the default path; they are not run there. The remaining proof-family computations are retained as source artifacts and require their own explicit replay commands/runtimes.

The --stage mode in replay.py reconstructs indexed source files and checks their recorded hashes/sizes. It only executes a computation if an explicit --run script is supplied.

## 4. Correct interpretation of a successful run

A successful default run supports the statement:

> The 968-fiber supplement's delivered files, aliases, hashes, fiber accounting, selected embedded provenance links, and replay-map structure are internally consistent with the package's manifests.

A successful --certificates run additionally supports successful execution of the seven listed legacy certificate scripts, under the required runtime.

Neither result alone establishes:

- the correctness of every mathematical proof in the package;
- the full-five 2-descent asserted as a common prerequisite for all 968 fibers;
- complete execution of all method-family certificates;
- an independent end-to-end proof of the bounded m<=100 theorem;
- or the unrestricted Perfect Cuboid conjecture.

This is not a criticism of the package design: the README accurately describes the default verifier as checking integrity/accounting and separately provides replay instructions. The distinction matters when summarizing what has actually been verified.

## 5. Highest-value continuation

The pre-existing docs/61 global gate remains the main logical concern: recover the exact object, descent map, local Selmer conditions, three degenerate generators, sign action, and per-fiber completeness evidence for the common full-five 2-descent. The package verifier's index and hashes cannot replace that mathematical specification.

A bounded next audit should locate the exact source artifact for the full-five descent and bind it to one representative row. If no such artifact exists in the package's indexed logical layout, record that precise omission; do not infer that the descent is invalid.

## Sources inspected

- 968-fibers-(Cipollini): README.md, verify_package.py, replay.py, STATUS.json, REPLAY_INDEX.json, FIBER_METHOD_INDEX.json.
- Branch head: 00ed220872bb2083c0d9c29f7e4a35717d9f5387.
- Existing project notes: docs/46_standing_novelty_gate_and_ledger.md, docs/60_end_to_end_968_fiber_completion_target.md, docs/61_common_full_five_descent_global_gate.md.
