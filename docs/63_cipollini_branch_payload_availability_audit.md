# 63. Audit of the Cipollini branch payload availability

Date: 2026-12-08

## Question

Does branch `968-fibers-(Cipollini)` actually expose the method-organized 968-fiber source files and certificates described by its README, so that the audit on `ccr-92cf07cd-v02ct4` can inspect and replay them?

## Result

**Not yet.** The branch exposes a substantial set of package metadata and indexes, but the method-organized payload paths named by those indexes are not present in the branch's Git tree.

This is a repository-content finding, not a mathematical finding about the claimed proof.

## Reproducible check

Repository: `CorbinRoosevelt/mathproj1`

Branch: `968-fibers-(Cipollini)`

Tree commit: `044d7f28e2cf72fdeb509d478745df9cc6005fff`

The recursive Git tree API returned 182 entries (not truncated). Its top-level paths include `README.md`, `STATUS.json`, `SOURCE_ARTIFACT_MAP.json`, `MANIFEST_SHA256.json`, `REPLAY_INDEX.json`, `REPAIR_REPORT.json`, `replay.py`, and `verify_package.py`, but no `00_COMMON/`, no numbered method directories, and no `proofs/` directory.

The metadata itself declares:
- 6,577 entries in `SOURCE_ARTIFACT_MAP.json`;
- 5,584 physical paths in `MANIFEST_SHA256.json`.

Comparing those paths with the recursive Git tree:
- 0 of the 6,577 artifact-map paths are present;
- only 10 of the 5,584 manifest paths are present;
- the 10 present paths are the metadata/index files themselves: `ALIASES.json`, `FIBER_METHOD_INDEX.csv`, `FIBER_METHOD_INDEX.json`, `README.md`, `REPAIR_REPORT.json`, `REPLAY_INDEX.json`, `SOURCE_ARTIFACT_MAP.json`, `STATUS.json`, `replay.py`, and `verify_package.py`.

For example, the map declares the following shared descent artifacts, but their paths are absent from the branch tree:
- `00_COMMON/artifacts/baseline_842/890/selmer_full2.py` (20,222 bytes; SHA256 `1a8bd0bdbfdabcc5e75d4d1c888d7ac618e1f9e25cbe177cfcc952dadb90d4cc`);
- `00_COMMON/artifacts/baseline_842/890/evidence/full5_968_selmer_sieve.csv` (60,714 bytes; SHA256 `93cc8cba1db079149744aaf54fc11c912f8744f8a79b53fa0bef538d21703d0b`);
- `00_COMMON/artifacts/baseline_842/890/evidence/full5_hardened_certificate_968.tsv` (58,471 bytes; SHA256 `a7f6d080c18fe8b2d56de3281370e421c06d51eb1be11476046f00b85f695505`).

The exact paper-cited proof path `proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md` is also listed in the artifact map but absent from the tree.

## Interpretation

The branch currently provides a **metadata-level inventory** of a claimed method-organized supplement, not the payload files needed to inspect or replay its computations. The README's replay instructions and the verifier cannot establish the missing payloads' mathematical correctness when those payloads are not actually present in the branch tree.

This does not show that the underlying archive is defective, that its calculations are wrong, or that the files do not exist elsewhere. It shows only that this branch, as currently committed, does not make the indexed artifacts available at their declared paths.

No claim is made here that the 968-fiber result is false or true. The `CLOSED_UNCONDITIONAL` labels in `STATUS.json` are package assertions, not independent verification.

## Consequence for the audit

Do not attempt to fetch or replay the absent paths from this branch. The next useful step is for the package payload to be made available (for example, by committing the method directories, or by adding a downloadable archive/release asset with a verifiable checksum). A small first delivery should include the three shared full-five files listed above plus the exact proof file. Once those files are actually accessible, independently audit the descent definition and one nontrivial fiber before relying on the 968-row ledger.

The working research branch remains `ccr-92cf07cd-v02ct4`. This note records the availability check; it does not modify `main`.
