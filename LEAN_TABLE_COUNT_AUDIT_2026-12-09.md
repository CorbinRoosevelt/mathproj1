# Audit of the 17-prime Lean table count

**Date:** 2026-12-09  
**Status:** source-level documentation discrepancy; the irreducibility theorem and reported coverage were independently cross-checked.

## Finding

The documentation block in
[`ThirdConjectureMulti.lean`](https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/ThirdConjectureMulti.lean)
says there are **4,880** certified table entries across the 17 primes (13\le p\le79).

I fetched the 17 imported table files
[`T13.lean`](https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/ThirdConjectureTables/T13.lean)
through `T79.lean`. Each generated file states its own number of classes, and its `tablep` definition contains exactly that many top-level entries:

| Prime | Entries in generated table file |
|---:|---:|
| 13 | 9 |
| 17 | 17 |
| 19 | 33 |
| 23 | 41 |
| 29 | 70 |
| 31 | 85 |
| 37 | 129 |
| 41 | 141 |
| 43 | 172 |
| 47 | 193 |
| 53 | 259 |
| 59 | 332 |
| 61 | 358 |
| 67 | 439 |
| 71 | 472 |
| 73 | 525 |
| 79 | 586 |
| **Total** | **3,861** |

Thus the current source comment's 4,880 figure exceeds the entries in the 17 imported table files by 1,019. The generated table headers, top-level entry counts, and an independent finite-field factorization enumeration agree on 3,861.

## What this does and does not affect

This is a **documentation/count mismatch**, not evidence that the Lean theorem is false. The source still imports these 17 tables, and `certTables_ok` proves the entries that are actually present satisfy `entryOK). The many-prime irreducibility theorem remains supported by its kernel-checked certificate data.

I also independently reconstructed the per-prime distributions and reproduced the published `coverage.py` output:
[
0.947727673507046ldots
]
for the proportion of triples on which `checkB` succeeds. Thus the stated ≈94.7728% coverage is consistent with the current 17 table files, despite the 4,880/3,861 count discrepancy.

Likely explanation: the 4,880 comment is stale relative to the generated tables, but this audit does not establish when or why it became stale. The conservative wording is: **3,861 entries are present in the current 17 imported table files; the source comment says 4,880 and should be reconciled by the repository maintainer.**

## Reproduction basis

- The 17 files are exactly the imports in `ThirdConjectureMulti.lean` and exactly the primes in `certTables`.
- The generated header count in each `T{p}.lean` matches the number of top-level entries in its table definition.
- The sum above is 3,861.
- An independent SymPy finite-field factorization enumeration recovered the same per-prime class counts.
- An independent weighted distribution calculation reproduced the 94.7727673507% many-prime irreducibility coverage.

No change was made to the external `yachi/lean-playground` repository. This note records the audit for our own research trail.
