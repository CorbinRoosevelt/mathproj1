# Scope audit of the 968-fiber package verifier

**Date:** 2026-12-09  
**Branch inspected:** 968-fibers-(Cipollini), head 00ed220872bb2083c0d9c29f7e4a35717d9f5387  
**Classification:** audit finding about repository snapshot integrity and verifier scope; no mathematical defect or counterexample established.

## Novelty gate

- **Prior art:** the package README and verifier on the 968-fibers branch; the existing completion specification in docs/60 and global descent gate in docs/61.
- **Question:** What does the package's advertised verification command actually establish, and which arithmetic proofs does it execute in the committed snapshot?
- **Known:** the package has a 968-row method index, artifact hashes, replay metadata, and a verifier.
- **Possible delta:** an exact comparison of the committed Git tree against the physical manifest, plus a source-level inventory of integrity checks versus executed mathematical certificate checks.
- **Value:** prevents a successful package-integrity run from being assumed, and prevents package metadata from being mistaken for a replay of all 968 proofs.
- **Pruning condition:** stop once the manifest mismatch and optional replay list are enumerated; do not attempt heavy Sage/Magma replay until the missing files are restored.
- **Effort cap:** inspect only the repository tree, README.md, verify_package.py, replay.py, STATUS.json, REPLAY_INDEX.json, ALIASES.json, MANIFEST_SHA256.json, and the method index.

## 1. A blocking manifest/tree mismatch

At the inspected branch head 00ed220872bb2083c0d9c29f7e4a35717d9f5387, I compared the recursive Git tree returned by GitHub with MANIFEST_SHA256.json.

| Quantity | Count |
|---|---:|
| Tracked file blobs in the Git tree, excluding MANIFEST_SHA256.json | 492 |
| Physical entries expected by MANIFEST_SHA256.json | 5,584 |
| Paths present in both | 40 |
| Manifest paths absent from the Git tree | 5,544 |
| Tracked files absent from the manifest | 452 |

The Git tree response was not marked truncated. A direct fetch of a representative missing path, 00_COMMON/artifacts/baseline_842/890/full5_exact.py, returns GitHub 404. Other absent manifest paths include 00_COMMON/artifacts/baseline_842/890/selmer_full2.py and evidence/full5_hardened_certificate_968.tsv.

This is not merely a README wording issue. replay.py's verify_storage() computes the actual tracked-file set and requires exact equality with the manifest keys before it expands any aliases. Therefore, on the inspected commit, the first storage check in verify_package.py is expected to stop with:

    Physical manifest coverage mismatch

I did not execute the repository verifier end-to-end; this conclusion follows directly from its first guard and the exact set comparison above. The package's own integrity command cannot be reported as passing on this branch snapshot unless the manifest or committed file tree is repaired and the check is rerun.

The missing full5_exact.py / selmer_full2.py paths are especially relevant to docs/61: although the artifact map and manifest list them, their source contents are not present in the inspected Git tree. Their mathematical contents therefore cannot be audited from this snapshot.

## 2. Independently checked package index

The branch's FIBER_METHOD_INDEX.json was fetched and parsed independently. It contains:

- 968 rows;
- 968 distinct (m,n) pairs;
- 968 rows marked CLOSED_UNCONDITIONAL;
- the exact method counts declared in verify_package.py and README.md.

The counts are 585, 96, 93, 34, 12, 15, 1, 12, 44, 2, 35, 23, 6, 8, 1, and 1, totaling 968.

This verifies the internal index's cardinality, uniqueness, status labels, and method partition. It does not verify that the mathematical argument assigned to any row is correct.

## 3. What the default verifier is designed to check

Source inspection of verify_package.py and replay.py shows that, after storage integrity succeeds, the default command checks:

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

These are useful package-integrity, accounting, and provenance checks. They are not a substitute for mathematical replay.

## 4. What --certificates is configured to execute

The optional --certificates branch iterates only over REPLAY_INDEX.json's self_verifying_legacy_components. That list contains seven scripts:

- Five scripts under 06_BIELLIPTIC_QUADRATIC_CHABAUTY.
- Two scripts under 08_GAUSSIAN_MORDELL_WEIL_CRT.

The verifier does not automatically run every producer or replay script indexed across all 16 method families, nor does it run a separate arithmetic proof for each of the 968 rows. The four repaired replay wrappers are syntax-parsed in the default path; they are not run there. The remaining proof-family computations are retained as source artifacts and require their own explicit replay commands/runtimes.

The --stage mode in replay.py reconstructs indexed source files and checks their recorded hashes/sizes. It only executes a computation if an explicit --run script is supplied.

## 5. Correct interpretation of a successful run

If the storage mismatch is repaired and the default verifier then passes, that result would support the statement:

> The delivered package files, aliases, hashes, fiber accounting, selected embedded provenance links, and replay-map structure are internally consistent with the package's manifests.

A successful --certificates run would additionally support successful execution of the seven listed legacy certificate scripts, under the required runtime.

Neither result alone establishes:

- the correctness of every mathematical proof in the package;
- the full-five 2-descent asserted as a common prerequisite for all 968 fibers;
- complete execution of all method-family certificates;
- an independent end-to-end proof of the bounded m<=100 theorem;
- or the unrestricted Perfect Cuboid conjecture.

## 6. Highest-value continuation

The pre-existing docs/61 global gate remains the main logical concern: recover the exact object, descent map, local Selmer conditions, three degenerate generators, sign action, and per-fiber completeness evidence for the common full-five 2-descent.

Before that mathematical audit can proceed from this branch, the immediate repository repair is to restore the 5,544 missing manifest paths (or regenerate the manifest and alias map from the intended committed snapshot), remove or manifest the 452 unlisted tracked files, and rerun verify_storage(). Only after the package can be expanded consistently should the full-five source be inspected and bound to a representative row.

This finding is about the committed repository snapshot, not a claim that the underlying 968-fiber mathematics is false.

## Sources inspected

- 968-fibers-(Cipollini): recursive Git tree, README.md, verify_package.py, replay.py, STATUS.json, REPLAY_INDEX.json, ALIASES.json, MANIFEST_SHA256.json, FIBER_METHOD_INDEX.json.
- Branch head: 00ed220872bb2083c0d9c29f7e4a35717d9f5387.
- Existing project notes: docs/46_standing_novelty_gate_and_ledger.md, docs/60_end_to_end_968_fiber_completion_target.md, docs/61_common_full_five_descent_global_gate.md.


## 7. Historical-recovery spot check

To distinguish an accidental recent deletion from an artifact set that was never committed to this branch, I also checked the representative missing source path

    00_COMMON/artifacts/baseline_842/890/full5_exact.py

at four historical snapshots on the 968-fibers branch: the inspected head (00ed220), the earlier research-handoff commit (78f81fd), its parent (60a9893), and an earlier upload checkpoint (044d7f2). GitHub returned 404 at all four refs.

This limited history check does **not** prove that the file never existed in any unreachable commit, another branch, or an external archive. It does show that simply checking out these recent historical snapshots does not recover the missing full-five source. No placeholder or reconstructed source was added: without the original contents, doing so would create false provenance.

The next recovery avenue should be the original archive/upload source or another branch/repository that contains the exact bytes, followed by SHA256 comparison against the existing manifest. Until then, the 968 package remains unauditable at the common full-five descent source level.
