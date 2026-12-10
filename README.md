This package contains exactly one top-level folder for each elimination method used in the final 968-fiber accounting, plus `00_COMMON/` for shared prerequisites and `proofs/` for the one proof file cited by exact path in the paper. All 968 fibers are unconditional. The theorem remains the bounded `m <= 100` residual-fiber result; this package does not claim global Perfect Cuboid nonexistence.

## Final method partition

| Folder | Fibers | Method |
|---|---:|---|
| `01_CORE_585_CONCORDANT_CPM` | 585 | 585 core: whole-fiber concordant forms plus C± identity cross-covers |
| `02_QI_TRACE_RANK_ZERO` | 96 | Q(i)-trace rank-zero argument |
| `03_CONCORDANT_ONO_RANK_ZERO` | 93 | Exact concordant / Ono-type rank-zero argument |
| `04_CPM_EXACT_RANK_ZERO` | 34 | C± exact rank-zero argument |
| `05_NEGATIVE_BRANCH_GENUS2` | 12 | Negative-branch genus-two companion argument |
| `06_BIELLIPTIC_QUADRATIC_CHABAUTY` | 15 | Bielliptic quadratic-Chabauty / Mordell-Weil sieve argument |
| `07_EUV_EXACT_RANK_ZERO` | 1 | EuV exact rank-zero argument |
| `08_GAUSSIAN_MORDELL_WEIL_CRT` | 12 | Isogeny-aware Gaussian Mordell-Weil and exact CRT argument |
| `09_CORRELATED_PADIC_HEIGHT_KUMMER_VARIANTS` | 44 | Correlated p-adic height/Kummer variants for the former open fibers |
| `10_POSITIVE_THREE_SQUARE_ALGEBRAIC` | 2 | Positive-three-square algebraic rank-zero target |
| `11_EUV_HIGHER_2_ISOGENY_DESCENT` | 35 | EuV higher 2-isogeny descent |
| `12_EUW_CENTRAL_LVALUE_RANK_ZERO` | 23 | EUW rigorous central L-value enclosure and rank-zero theorem |
| `13_CPM_HIGHER_DESCENT_CM` | 6 | C± higher descent plus full-five / CM infinity bridge |
| `14_RANK_ONE_HEIGHT_KUMMER` | 8 | Rank-one height/Kummer sieve |
| `15_TWO_PRIMARY_2ADIC_71_64` | 1 | Exact 2-primary projection at 2 for (71,64) |
| `16_ALGEBRAIC_8_DESCENT_89_40` | 1 | Full algebraic 8-descent for (89,40) |

Total: **968**.

## Navigation

Each method folder contains:

- `METHOD.json` — concise method description, count and dependencies;
- `fibers.csv` — the exact disjoint fibers assigned to that method;
- `ARTIFACT_INDEX.json` — every retained source/input/output/certificate in the folder, with SHA256 and original path;
- `PROOF.txt` when additional human proof notes are needed beyond the paper itself;
- `artifacts/` — the exact decisive computational material, preserving enough original subtree structure for replay.

Identical certificate/source payloads are stored only once. `ALIASES.json` maps their original logical paths to the retained physical files or exact byte slices. Artifact indexes describe this logical layout. The root verifier checks physical integrity and aliases, then temporarily reconstructs the original layout outside this folder. For direct method-local replay commands, first run `python replay.py --expand ../968_expanded` and run those commands inside `../968_expanded`. Shared-source staging via root `replay.py --stage` resolves aliases directly. Mathematical evidence and the fiber ledger are unchanged.

## Global indexes

- `FIBER_METHOD_INDEX.json` / `.csv`: one row for every one of the 968 fibers, assigned to exactly one final method.
- `SOURCE_ARTIFACT_MAP.json`: maps retained artifacts to their source paths and SHA256 hashes.
- `STATUS.json`: final theorem scope and method counts.
- `MANIFEST_SHA256.json`: SHA256 of every physical delivered file except the manifest itself; `ALIASES.json` preserves the original logical paths.
- `REPLAY_INDEX.json`: canonical replay entrypoints, including wrappers for the few historical producers whose relative paths changed during reorganization.

## Verification

Run:

```bash
python verify_package.py
```

The verifier checks the package manifest, all 968 unique fibers, the exact method counts, method-local fiber indexes, the exact paper-cited all-order proof path, and every artifact hash in `SOURCE_ARTIFACT_MAP.json`.

For heavy from-source arithmetic replay, use `REPLAY_INDEX.json` together with the producer scripts and exact saved inputs in the expanded method folder. SageMath 10.9, PARI 2.17.3 and Magma 2.29-10 (https://magma.maths.usyd.edu.au/calc/) are the recorded software versions. The inherited Gaussian/CRT and bielliptic-QC components retain their own verifier scripts inside their method folders.

## Minimal repair and replay

Run `python verify_package.py` for hashes, sizes, accounting and internal
certificate bindings; use `sage -python verify_package.py --certificates` for
all listed legacy certificate checks. `replay.py` reconstructs shared source
paths in a new directory; exact commands are in `REPLAY_INDEX.json`. On Windows,
run Sage commands inside WSL with Linux-visible paths. Historical path strings
inside restored certificates are provenance metadata, not required user folders.
`REPAIR_REPORT.json` records the minimal changes and validation; fiber statuses
and the method partition are unchanged. These repairs are not a new reproof of
all 968 fibers.


## Cross-branch genus-five K4 bridge

The genus-five curve and its four elliptic quotients have an exact physical interpretation as the B-star of the cuboid K4, and their Kummer half-coordinate sums form a second K4. The master-tuple branch records the full crosswalk and symbolic/F2 audit: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md. This is a geometric crosslink only; it does not certify the full-five descent or change the bounded scope.


## Infinity character matrix crosslink (M-89)

The six explicit Kummer half-functions have divisors at the eight rational infinity points equal to the six weight-one/weight-two characters of the genus-five deck group (Z/2)^3. The missing weight-three character is the triple-product genus-two quotient whose Jacobian contributes the final two elliptic factors. The master-tuple branch gives the exact divisor orders and 8x8 Hadamard audit: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md. The divisors are principal, so this does not by itself produce a Selmer obstruction or define the full-five descent.


The master-tuple branch has also derived an explicit half on the complementary fifth elliptic factor E_B, with a new weighted-sum Kummer channel: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md. The full-five descent audit gate remains open.


A further master-tuple result gives the exact affine Kummer gluing relation for the fifth E_B factor, while showing the common all-six twist survives: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md. The full-five descent gate remains open.


M-91 also composes this affine gluing with M-28's sparse local image: the fifth-factor map identifies opposite sum-K4 edges in three pairs, while the full four-quotient map remains injective on the seven admissible local states. This is a coarser fingerprint, not additional local discrimination. Details: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md.


Cross-branch scope and the distinction between the package manifest and Git-tree indexing are documented in https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/BRANCH_REFRESH_AUDIT_2026-12-10.md.
