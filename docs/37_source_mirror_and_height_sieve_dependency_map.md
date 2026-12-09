# Source mirror and height-sieve dependency map

Date: 2026-12-08

## New archive discovery

A public independent mirror of the exact arXiv v1 native TeX source was found at:

- Source: https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/210328/source0.tex
- Exact raw source: https://raw.githubusercontent.com/AlexenderSokolov/cross-theory-formal-database/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/210328/source0.tex
- Source blob SHA reported by the mirror: `34ac5e5fc929be25fa2c886325c194255ddc5c6e`.

This is the paper source (concatenated from `968fibers.tex`), **not** the companion package and not `proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md`. It is nevertheless useful because it gives a searchable, line-addressable copy of the exact paper version and makes the logical dependencies explicit.

## What the paper itself requires

The height/Kummer elimination principle (Proposition 5 in the paper's numbering) is conditional on five inputs:

1. Algebraic rank upper bounds and explicit points pass the Kummer parity/torsion tests.
2. The torsion subgroup is known exactly.
3. Component images are computed exactly.
4. Bad-prime target sets `Omega` are complete.
5. For every surviving global state, the exhaustive good-prime disk calculation has an empty terminal state set.

Its proof then uses the all-order coefficient tail bound to justify the terminal polynomial tests modulo (p^{20}) on every accepted chart, including branch and infinity charts.

This gives the audit dependency chain:

```
rank bounds + explicit generators + torsion
                  |
          Kummer parity tests
                  |
      exact component images
                  |
      complete bad-prime Omega
                  |
     global state intersections
                  |
       good-prime disk tests
                  |
       all-order tail bound
                  |
      valid terminal exclusion
```

The proof should be audited as a chain of independently checkable package claims. In particular, do not treat the tail estimate alone as sufficient: a valid local polynomial test does not repair an incomplete `Omega`, an omitted component correction, an incomplete disk list, or an incorrect global-state intersection.

## Exact rank-one height/Kummer rows in the paper

The paper lists eight rows and their successive state counts:

| Fiber | Quotient pair | Initial states | Prime progression |
|---|---|---:|---|
| (38,29) | (E_{UV},E_{UW}) | 4 | 11:1, 13:0 |
| (41,18) | (E_{UW},E_{VW}) | 8 | 11:1, 13:0 |
| (64,49) | (E_{UV},E_{VW}) | 144 | 11:0 |
| (64,55) | (E_{UV},E_A) | 24 | 13:6, 19:0 |
| (73,64) | (E_{UV},E_A) | 24 | 11:8, 17:4, 19:2, 37:2, 41:2, 43:0 |
| (74,3) | (E_{UV},E_{VW}) | 4 | 13:0 |
| (92,13) | (E_{UW},E_{VW}) | 64 | 11:24, 17:4, 19:0 |
| (100,59) | (E_{UW},E_{VW}) | 32 | 11:10, 19:0 |

These are counts of conservative global Kummer/height states, not counts of rational points. The paper says an actual rational point would have to determine one of these states.

This table is a high-value target for a cross-fiber pattern audit. The useful object is not merely the final zero, but the transition structure: which state coordinates are removed at each prime, whether the same quotient-coordinate constraints recur across fibers, and whether a small number of local obstruction templates account for most eliminations. Do not infer a pattern from the summary counts alone; the package's actual state labels and transition certificates are required.

## Archive search status

The public `mrricky22/968-fibers` repository's recursive Git tree contains exactly one file: `968_fiber_package.zip` (90,276,716 bytes). Its repository has no GitHub releases and no Actions artifacts. The companion proof remains inside that binary archive and has not been independently mirrored as a text file in the searches performed so far.

The separate source mirror above does not contain the companion proof. It must not be misrepresented as access to that proof.

## Research discipline / next action

1. Continue searching for a text-addressable copy or alternate distribution of the companion proof and its shared source records.
2. When package contents become accessible, first extract the exact eight-row state-transition records and shared code dependencies.
3. Construct a canonical transition representation (state identifier, prime, local disk, retained/rejected reason, certificate reference). Compare across fibers before inventing new mathematics.
4. Check whether the same local obstruction templates recur, and whether their intersections can be factored or compressed.
5. Only after that compare the actual tail proof with existing literature and test any remaining gap.

No new mathematical theorem is claimed by this note. The new result is an improved source/provenance map and a more precise audit target.
