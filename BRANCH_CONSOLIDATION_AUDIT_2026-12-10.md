# Branch consolidation audit — 2026-12-10

## Outcome and scope

This commit consolidates the contents of three research histories into the canonical `main` tree:
- former `main`: `029d9070a4668f0c863bcdd6d540770883322aa2`
- legacy `ccr-92cf07cd-v02ct4`: `0149f819f917110cb97f69278ce91628ad7bac65`
- `research/internet-update-2026-12-09`: `d769cbcfd7cfe09d51672e3c013fec66f72682ac`

The separate `968-fibers-(Cipollini)` branch was intentionally excluded. It is an external project snapshot, not a fourth history of this repository's own research.

## Preservation method

The consolidation is a three-parent merge commit with the former `main` as first parent and both research branches as additional parents. Thus the Git histories remain reachable from `main`; no branch history was rewritten.

The merged file tree is a path union of the three branch snapshots. All files unique to any branch are retained. For same-path files with identical blob hashes, the single identical copy is retained. For same-path files with different blob hashes, the selected canonical file is retained at its ordinary path and every divergent branch version is copied byte-for-byte to `_branch_archive/<branch>/<original-path>`.

The repository root README was rewritten as a unified navigation page. The legacy `ccr` README, prior `main` README, and prior `research` README are preserved under `_branch_archive/`. The `.gitignore` combines the Lean and legacy Python generated-file exclusions.

## Canonical choice for divergent files

For ordinary same-path research files, the `research/internet-update-2026-12-09` snapshot is the canonical version because it contains the broader crosslinked research tree and expanded claim/catalog metadata. Divergent versions from `main` and `ccr` remain preserved in the branch archive. This is a file-tree selection, not a mathematical endorsement of every statement in the selected document.

## Snapshot inventory

- Former `main`: 56 tracked file blobs.
- Legacy `ccr`: 161 tracked file blobs.
- Research branch: 238 tracked file blobs.
- Unique path union before adding archived divergent copies: 389 paths.
- Differing same-path versions are preserved under `_branch_archive/`; identical blobs are deduplicated.
- The merge commit's parents retain all three full Git histories, including commits and files not represented in the tip snapshots.

## Verification boundaries

This consolidation verifies Git object preservation and path-level inclusion only. It does not claim that every Python script, Lean declaration, numerical computation, literature citation, or mathematical argument has been rerun or independently re-proved. The legacy computational strand should be tested separately in an environment with its documented PARI/GP, cypari2, eclib/mwrank, and SymPy dependencies. The Lean project should be built with its pinned toolchain.

After consolidation, re-audit the canonical JSON indexes and file catalogs: a union tree necessarily changes the repository inventory, and some pre-existing indexes were authored against one branch's narrower file set. Do not treat their old hashes or counts as current until regenerated and checked.
