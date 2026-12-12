# 65. Current-branch integrity recheck of the Cipollini supplement

Date: 2026-12-12

## Question

Does the current `968-fibers-(Cipollini)` branch actually satisfy the physical-file manifest and alias invariants enforced by its own `verify_package.py` / `replay.py`?

## Exact source state

- Repository: `CorbinRoosevelt/mathproj1`
- Branch: `968-fibers-(Cipollini)`
- Branch commit: `d12f21498b7f7b325077aac98bba9e9cc1ca8d9a`
- Root tree: `0f5f703b9f0e35c19b7e2927bdc2658d8825c8f7`
- Main branch commit when this note was added: `7923427c261ed3db7db8c0532b7d85aea1897b62`

The recursive Git tree endpoint returned 515 entries, not truncated. It contains 493 blobs, including the root `MANIFEST_SHA256.json`; hence there are 492 other physical files in the tree.

## Reproducible set comparison

I fetched the recursive tree, `MANIFEST_SHA256.json`, and `ALIASES.json` at the branch state above and compared their paths exactly.

| Set | Count |
|---|---:|
| Git-tree blobs, including root manifest | 493 |
| Git-tree files excluding root manifest | 492 |
| Keys in `MANIFEST_SHA256.json` | 5,585 |
| Keys in `ALIASES.json`'s `aliases` object | 1,073 |
| Actual tree files absent from manifest | 451 |
| Manifest paths absent from actual tree | 5,544 |

Examples of manifest paths absent from the tree include:

- `00_COMMON/PROOF.txt`
- `00_COMMON/artifacts/baseline_842/890/selmer_full2.py`
- `00_COMMON/artifacts/baseline_842/890/full5_exact.py`
- `00_COMMON/artifacts/baseline_842/890/evidence/full5_968_selmer_sieve.csv`
- `00_COMMON/artifacts/baseline_842/890/evidence/full5_hardened_certificate_968.tsv`

The alias map also contains aliases whose declared physical target is absent from the tree. For example, an alias points to `00_COMMON/artifacts/baseline_842/890/selmer_full2.py`, but that target is not a tree path. The same is true of the target `00_COMMON/PROOF.txt`.

## Why this is a deterministic checker failure

The branch's `replay.py` defines `verify_storage()`. Its first integrity test computes the set of all files physically present below the package root, excluding only the root `MANIFEST_SHA256.json`, and requires exact equality with the keys of `MANIFEST_SHA256.json`:

```python
actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
          if p.is_file() and '__pycache__' not in p.parts
          and p != ROOT / 'MANIFEST_SHA256.json'}
if actual != set(manifest):
    raise ValueError('Physical manifest coverage mismatch')
```

The exact sets above are unequal (492 versus 5,585, with mismatches in both directions). Therefore, when run against this branch checkout, `verify_storage()` must stop at `Physical manifest coverage mismatch`. It cannot reach the later alias checks or the package's certificate checks.

Independently, `read_artifact()` resolves an alias to its declared `file` target and reads that target from disk. The missing targets listed above would therefore also prevent successful alias verification even if the manifest-set comparison were bypassed.

The root `verify_package.py` imports and calls `verify_storage()` before expanding the package, so the package's advertised verification/replay entry point is blocked by this mismatch in the branch tree.

## Classification and scope

**Classification: audit finding — reproducible packaging/integrity failure in the exposed branch at the pinned commit.**

This is not a mathematical counterexample to the 968-fiber theorem, and it does not establish that any elliptic-curve rank, Selmer, height, or local computation is wrong. It establishes that the current branch tree does not contain the physical payload set its own manifest and verifier require. The metadata and status labels are not substitutes for those missing bytes.

The earlier `docs/63_cipollini_branch_payload_availability_audit.md` found a similar issue at an earlier branch state. This recheck is not merely that earlier count repeated: it pins the later branch commit, uses its actual recursive tree, and checks the current verifier's exact set-equality condition.

## Required repair before mathematical replay

1. Publish the actual physical payload files whose hashes are listed in `MANIFEST_SHA256.json`, or regenerate the manifest and aliases from the files that are truly committed.
2. Ensure every alias target is a physically present, manifest-listed file and that every alias slice has the stated byte length and SHA256.
3. Run `python replay.py --check-only` and `sage -python verify_package.py --certificates` from a clean checkout; preserve complete logs and the exact commit.
4. Only after those pass, inspect the common full-five descent source and independently replay one difficult fiber.

No attempt was made here to reconstruct absent files from summaries or to infer their mathematical contents.
