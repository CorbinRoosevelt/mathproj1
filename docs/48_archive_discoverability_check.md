# Archive discoverability check: no indexed copy of the proof/certificate files

Date: 2026-12-08

## Search performed

Used GitHub's public code-search API for exact strings:
- "PROOF_UNIFORM_HEIGHT_UPGRADES.md"
- "independent_omega_38_29.json"
- "FIBER_DATA_AND_CERTIFICATE_INDEX"
- "968_fiber_package.zip"

Results:
- The exact proof filename search returned only the native TeX source mirror
  that quotes the filename in the paper's prose; it did not return the
  companion proof file.
- Exact searches for the Omega JSON filename, certificate index identifier,
  and ZIP filename returned zero code-search results.
- The original repository's branches endpoint exposes only main at
  f476f5c2073371117711917644cd913d926d8de7.
- Its releases endpoint is empty.
- Earlier recursive-tree inspection found only the binary
  968_fiber_package.zip (90,276,716 bytes), not extracted files.

This is a discoverability check, not proof that no private, unindexed, or
otherwise hosted copy exists. GitHub code search has indexing/permission
limitations, and a binary ZIP cannot be searched as ordinary source.

## Prior-art and novelty classification

Classification: known-access limitation / independent archive search.
No new mathematical result was produced. This closes one search avenue and
prevents repeated searches for the same strings on GitHub.

## Decision

Do not repeat broad GitHub exact-string searches or try to reconstruct the
companion proof from the main paper. The single high-value next input remains
the exact file:
  proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md

Once received, immediately inspect its theorem statement, scope, chart
hypotheses, all-order induction, scalar valuations, and finite-precision
argument. If it covers only eight fibers rather than all 52 height-sieve
applications, record that scope distinction. If it contains only finite
coefficient experiments, reject those as proof of an all-order statement.

If the file is not supplied, pause mathematical reconstruction rather than
burning time on redundant derivations.
