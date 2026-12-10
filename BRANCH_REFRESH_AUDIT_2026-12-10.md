# Cross-branch refresh and integrity audit

**Audit date:** 2026-12-10  
**Policy:** all branches are treated as valid research records. No branch is treated as a replacement for another, and no unrelated branch was rewritten.

## 1. Branch snapshots inspected

The following branch heads and tracked-blob counts were read before this audit note was added:

| Branch | Snapshot head | Tracked blobs | Research role |
|---|---|---:|---|
| main | b16b3c01303c9f6ce44dbb1bcf2a9f9a6c933212 | 56 | Master-tuple/E1 synthesis and the main research handoff |
| research/internet-update-2026-12-09 | 9182f57fb74dc9966d0e6c2c7cccda0b5b9e27ae | 237 | Expanded M-claim ledger, six-Gaussian, K4, Kummer, and prime-local work |
| 968-fibers-(Cipollini) | 77a1ab85f5bfd77eb0ea75a08710c188ee44c8c6 | 493 | Reorganized 968-fiber package, proof-audit and global-gate notes |
| ccr-92cf07cd-v02ct4 | 7cdff23f50b6f475499be1cc94bc934db055586e | 161 | Cipollini package working audit and handoff history |
| claude/hopeful-mayer-mvn5fv | 8996632d9c5cd75ce9717cdec2c2ba22785e7699 | 71 | Separate Fermat/cyclotomic Kummer and generalized-Bernoulli line |

These are snapshot identifiers, not merge claims. The research branch has advanced since its listed snapshot through this audit and the M-88–M-91 crosslinks.

## 2. What each branch contributes

### main and research/internet-update

These are two valid snapshots of the perfect-cuboid program. The main branch emphasizes the master tuple, E1 composition, and external literature crosswalks. The research branch has the expanded six-Gaussian network, K4 atom and star matrices, genus-five Kummer maps, and local prime fingerprints. The recent crosslinks M-88–M-91 connect the genus-five point to the B-star, the infinity-character Hadamard matrix, the complementary fifth elliptic half, and the affine five-factor Kummer gluing.

### 968-fibers-(Cipollini) and ccr-92cf07cd-v02ct4

The 968 branch remains the source for the bounded-fiber package and its proof-audit gates. The ccr branch retains its independent working handoff and dependency-matrix agenda. Both now link to the genus-five/five-factor work, but neither branch's phrase “full-five descent” is identified with the five-factor Jacobian decomposition. The unresolved isogeny kernel, gluing, and local Selmer data remain explicit gates.

The 968 branch's SHA256 manifest has 5,585 keys, while the current Git tree has 493 tracked blobs; only 41 manifest keys correspond to tracked paths. This is therefore a package-level inventory, not a one-to-one Git-tree index. The README and docs/61 hashes edited during this refresh were recomputed; the remaining manifest entries were not pruned or reinterpreted.

### claude/hopeful-mayer-mvn5fv

This is a separate Fermat/cyclotomic research stream. Its cyclosplit Bernoulli-at-fractions identity and small-order \(3,4,6\) analysis share broad methods with the cuboid work—Kummer congruences, character decompositions, local congruences, and class-group estimates—but the arithmetic objects differ. No exact theorem transfer is established.

The branch's current pattern note explicitly labels its small-order exclusion conditional: one Parseval constant is fitted/verified computationally but its closed-form derivation is not written, and positivity beyond the checked range is supported by an asymptotic argument rather than a complete written proof. Treat that result as conditional, not as an unconditional theorem. The branch README is still a GitHub Pages setup placeholder rather than a research summary.

## 3. Index and manifest integrity

- **Research branch:** the refreshed repository index contains 236 entries for 236 tracked blobs excluding the index itself; every path, Git blob SHA, and size matches. The artifact index has 118 entries; all artifact paths, SHAs, and sizes match the current tree.
- **Main branch:** its repository index has 179 entries, of which 51 paths are present in the current 56-blob tree and 128 are absent. The README and handoff entries edited in this refresh were updated to match. The remaining entries were preserved as legacy/historical inventory rather than silently deleted.
- **968 branch:** README and docs/61 manifest hashes were recomputed after each crosslink update. Because the manifest is not one-to-one with the Git tree, no claim is made that all 5,585 entries have been independently revalidated.
- **ccr and Claude branches:** their current trees and key handoff/research notes were inspected; no repository-wide index or hash manifest was found to refresh in this pass.

## 4. Cross-branch research map

- **Physical K4 / atom coordinates:** M-22, M-83, M-84.
- **Six Gaussian triangles and prime generators:** M-50 and the coupled six-Gaussian matrix.
- **Three pairwise elliptic halves and fourth quotient:** M-27 and M-29.
- **Local sum-edge fingerprints and two-face support:** M-28, M-30, M-46.
- **B-star/genus-five identification:** M-88.
- **Eight-point infinity divisor/character Hadamard table:** M-89.
- **Complementary fifth elliptic half and weighted sums:** M-90.
- **Affine fifth-factor Kummer gluing and opposite-edge local quotient:** M-91.
- **Cipollini 968-fiber proof gate:** docs/61 on the 968 branch and its ccr handoff.
- **Independent cyclotomic line:** Claude branch cyclosplit and small-order notes.

## 5. Scope discipline

The crosslinks are structural and arithmetic comparisons, not a claim that all branches solve the same theorem. In particular:
- the five-factor Jacobian isogeny is not automatically the paper's “full-five” descent;
- the common all-six Kummer twist survives M-91;
- the fifth-factor local map is a coarser opposite-edge fingerprint, while M-46's four-quotient map remains injective on M-28's seven admissible local states;
- no unrestricted perfect-cuboid nonexistence result has been established by this work;
- no result on the Fermat/cyclotomic branch is imported as an axiom or theorem for the cuboid branch.


## 6. Final heads after crosslink updates

After the crosslinks and index refreshes, the branch heads were:
- main: 029d9070a4668f0c863bcdd6d540770883322aa2 (56 tracked blobs);
- research/internet-update-2026-12-09: current branch pointer (this audit note and its index refreshes are committed here; 238 tracked blobs, 237 repository-index entries excluding the index itself, and 119 artifact-index entries);
- 968-fibers-(Cipollini): d12f21498b7f7b325077aac98bba9e9cc1ca8d9a (493 tracked blobs);
- ccr-92cf07cd-v02ct4: 0149f819f917110cb97f69278ce91628ad7bac65 (161 tracked blobs);
- claude/hopeful-mayer-mvn5fv: 23599f60e075a571b4fc1b0b87290bfd9ea940af (71 tracked blobs).

These are final branch heads for this refresh, not merge targets. The research-branch indexes were regenerated after the last content edits; main and 968 branch indexes/manifests were updated only for the files edited on those branches.
