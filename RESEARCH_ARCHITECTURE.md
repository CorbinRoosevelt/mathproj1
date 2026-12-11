# Repository architecture and preservation protocol

**Canonical branch:** `main` (all other branches are read-only).  
**Global problem status:** open. This repository does not claim a proof of unrestricted perfect-cuboid nonexistence.

## 1. Design principle

Organize by **mathematical object, interface, and evidence status**, not by chronology alone. Chronological handoffs remain immutable historical records. The existing flat root is retained for now: moving 120+ files would create unnecessary broken-link and provenance risk. This document supplies a stable conceptual directory over those files. Physical migration should happen only after a path-preserving manifest and link audit exist.

## 2. The four canonical databases

| Database | Canonical file | What belongs here |
|---|---|---|
| Sources | `research/sources.json` | Bibliographic identity, URL/DOI/arXiv, source type, evidence status, scope notes |
| Claims | `research/claims.json` | Stable claim IDs, exact statements, dependencies, proof status, source/file provenance |
| Artifacts | `ARTIFACT_INDEX.json` | Scripts, Lean files, certificates, logs, reproducible computational objects |
| Files | `research/repository_index.json` | Exact tracked-file inventory, blob hashes, byte sizes, coarse file category |

These databases are not interchangeable. A paper is not a claim; a note is not a proof; a script is not a verified result. Every substantive result should connect to a stable claim ID, and every claim should identify its supporting files and sources.

## 3. Mathematical object map

### A. Full box / perfect cuboid surface
Seven rational coordinates: three edges, three face diagonals, one body diagonal. Core objects: Stoll–Testa surface, level-8 modular description, Picard lattice, Galois action, low-degree and low-genus curves.

### B. Euler-brick / rational-cuboid surface
Three edges and three face diagonals, without requiring the body diagonal. Parameterization and elliptic-curve literature belongs here. A result for this surface is not automatically a result for the full box surface.

### C. Derived-triangle / congruent-number layer
The three derived right triangles, their common area, squarefree invariant N, half-angle parameters, congruent-number elliptic curves, Selmer/Kummer characters and the six physical gcd atoms. This is the principal interface between elementary arithmetic and the geometric models.

### D. Master-tuple / E1 layer
Primitive Euclid parameters, gcd splitting, torsion-intersection, E1 normalization, local prime support and formalized finite fibers. Distinguish unconditional lemmas from the universal E1 conjecture and bounded computational certificates.

### E. Product-only model
The `(x,y,z)` transformation, `m,S,Q,R,kappa` normal form, valuation synthesis and auxiliary K3/double-cover constructions. Do not assume it is birational to the full box surface without an explicit map.

### F. Auxiliary and relaxed variants
Semi-perfect cuboids, Gaussian-integer cuboids, perfect parallelepipeds, almost-cuboids, pyramids and number-field cuboids. These are method sources or contrast classes; tag the exact relaxed coordinate/metric condition in every use.

## 4. Cross-cutting interface map

Maintain explicit crosswalks for:
1. physical edges/diagonals ↔ three derived triangles;
2. six gcd atoms ↔ derived-triangle gcds and prime valuations;
3. half-angle parameters ↔ Euclid parameters and signed factors;
4. master tuple ↔ product-only variables;
5. modular level-8 structure ↔ torsion-intersection data;
6. full-box Picard divisors ↔ boundary/atom/degeneracy loci;
7. auxiliary K3 covers ↔ Stoll–Testa quotients/fibrations;
8. rational points ↔ Selmer classes, local conditions and height bounds.

A proposed arrow is **not** an established map until its formulas, domain of definition, exceptional loci, inverse or degree, and field of definition are written down.

## 5. Evidence and scope labels

Use these labels consistently in prose and source records:
- `peer_reviewed_theorem`: published theorem, with precise hypotheses.
- `preprint_theorem_reported`: theorem asserted in a preprint, not independently checked here.
- `formal_source_inspected`: source code read, build not reproduced.
- `formal_build_reproduced`: exact commit and successful build recorded.
- `computation_reproduced`: exact command, input, output, and environment recorded.
- `bounded_result`: explicit finite range/fiber/family only.
- `conjecture`: unproved universal statement.
- `conditional`: relies on named conjectures/hypotheses.
- `heuristic`: pattern or experimental observation.
- `withdrawn`: retained for audit but not usable as a premise.

For every theorem-like claim record: exact statement; object/model; hypotheses; source; proof artifact; dependencies; exclusions/exceptional cases; verification status. Never promote a pattern from a finite search to a theorem.

## 6. Preservation protocol

1. Work only on the designated research branch; do not modify `main`.
2. Before changing a file, fetch its current contents and blob SHA.
3. Create new dated notes rather than overwriting old mathematical arguments.
4. For corrections, append a supersession/correction note and preserve the old file unless it is demonstrably disposable.
5. Update source registry, claim ledger (only if a mathematical claim is genuinely new), file catalog, status, README and repository index as applicable.
6. Refresh repository-index blob hashes and byte sizes after the final edit to each indexed file.
7. Audit unique source IDs, unique claim IDs, dangling dependencies, dangling source IDs, file existence, and index hash/size consistency.
8. Do not merge branches without explicit authorization. Report divergence from main.
9. Do not claim a Lean build, script run, proof check or complete literature review unless it was actually performed.

## 7. Recommended navigation order

1. `README.md` — short entry point.
2. `RESEARCH_ARCHITECTURE.md` — this organization protocol and object map.
3. `research/STATUS.md` — current mathematical state and next bottlenecks.
4. `REPOSITORY_CONNECTION_ATLAS_2026-12-09.md` — cross-program interfaces.
5. `research/CLAIM_LEDGER.md` and `research/DEPENDENCY_MAP.md` — proof dependencies.
6. `research/FILE_CATALOG.md` — topic/file navigation.
7. `research/sources.json` and the expanded bibliography — literature.
8. `research/COMPUTATION_STATUS.md` and `ARTIFACT_INDEX.json` — reproducibility.

## 8. Migration policy

Do not physically reorganize the flat root yet. First build and audit a complete path-to-category manifest, add redirect/stub files for old paths if moves become necessary, and test every Markdown link. The conceptual structure above already improves discoverability without risking data loss.


## 9. Graph layer for the six-atom incidence model

The physical lengths (A,B,C,D) form the vertices of (K_4); the six pairwise gcd atoms form its edges. Use the graph language consistently: (M) is the binary vertex-edge incidence matrix, (ker M) is the cycle space, (operatorname{row}(M)) is the cut space, the derived-triangle character rows are cuts, the product-only selector is the star at (A), and the E1 (q_B/q_C) selectors observe edges of the residual triangle (BCD). For each prime, retain both its edge/vertex support and its valuation weights; (N)-membership is the parity of the weight gap across an atom edge. The proposed map from this weighted graph state to the Kummer-T exceptional coordinate/sign remains an open research problem.
