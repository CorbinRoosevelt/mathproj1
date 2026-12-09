# 62. Independent reconstruction of the 968 residual input fibers from Peschmann's public scan

Date: 2026-12-08

## Novelty gate

- **Prior art:** Peschmann, arXiv:2604.28072v1; public companion repository \`renpe/euler-brick-obstructions\`, commit \`358593717e23b3d867f9aea1e774831dca2deff7\`, file \`paper3/data/scan_full_M100.jsonl\`; Cipollini, arXiv:2609.14526v1, §1.
- **Delta:** Independently reconstruct the exact bounded input set \(\mathcal P_{100}\), verify that the public Peschmann scan has one row per admissible pair, and extract its 968 not-proven pairs as the complement \(\mathcal R_{968}\).
- **Value:** Establishes a machine-readable, independently checked input ledger for all 968 target fibers and cross-checks the explicitly named final fibers in Cipollini's paper.
- **Prune condition:** Do not repeat this extraction unless the upstream data commit changes or a discrepancy is found. The next task is the common full-five descent and the 968 elimination certificates.
- **Classification:** independent set reconstruction and cardinality verification; not a proof of any fiber exclusion.

## Source and provenance

Upstream repository:
https://github.com/renpe/euler-brick-obstructions

Pinned commit:
\`358593717e23b3d867f9aea1e774831dca2deff7\`

Upstream file:
https://github.com/renpe/euler-brick-obstructions/blob/358593717e23b3d867f9aea1e774831dca2deff7/paper3/data/scan_full_M100.jsonl

The upstream \`paper3/README.md\` identifies this as the full \(M_{\max}=100\) scan data. The raw JSONL contains 2,040 records. The GitHub contents API identifies the file blob as \`undefined\`.

## Independent exact checks

I independently generated
\[
\mathcal P_{100}=\{(m,n):2\le m\le100,\ 1\le n<m,\ \gcd(m,n)=1,\ m-n\text{ odd}\}
\]
using integer gcd and parity tests.

Results:
- \(|\mathcal P_{100}|=2040\).
- Upstream JSONL rows: 2040.
- Distinct \((m,n)\) keys in JSONL: 2040.
- Missing admissible pairs: 0.
- Extra/non-admissible pairs: 0.
- Rows with \`proven=true\`: 1072.
- Rows with \`proven=false\`: 968.

Thus the public Peschmann scan partitions the exact admissible set into 1,072 proven and 968 residual rows, matching the set definition in Cipollini §1.

The extracted CSV is \`data/peschmann_968_residual_fibers.csv\`. It retains the exact \((m,n)\) identifiers and the upstream rank-interval fields for the three quotient curves. It does not upgrade any \`proven=false\` row to a theorem; it simply records the complement of Peschmann's \`proven=true\` flag.

## Cross-check against Cipollini's explicit fiber names

A parser of the native TeX body extracted 63 distinct parenthesized integer pairs, one of which is the irrelevant \((0,0)\) from an algebraic expression. All 62 actual named fiber pairs occur in the 968-row complement. None occurs in the 1,072-row proven set.

These 62 are:
- the 46 explicitly listed in equation (10);
- six \(C_\pm\) rows;
- eight rank-one height/Kummer rows;
- the separately treated \((71,64)\) and \((89,40)\).

The paper gives counts, but not identifiers in its body, for the 35 higher-\(2\)-isogeny \(E_{uV}\) rows and 23 central-\(L\)-value \(E_{UW}\) rows. Their exact identifiers are therefore not independently matched here; the companion ledger is still needed. This is a 58-row documentation/source gap, not evidence that those rows are wrong or absent.

## Scope limits

This artifact verifies:
- the exact \(\mathcal P_{100}\) enumeration;
- the public Peschmann scan's complete one-row-per-pair coverage;
- the 1,072/968 cardinality split;
- membership of the 62 explicitly named Cipollini rows in the residual complement.

It does **not** verify:
- Peschmann's proof for the 1,072 rows;
- Cipollini's full-five 2-descent on the 968 rows;
- any of Cipollini's 968 exclusion arguments;
- the identities of the 58 unlisted rows in the 35- and 23-row categories;
- the final 968-fiber theorem.

## Reproducibility note

The extracted CSV is derived from the pinned upstream JSONL using exact integer keys and the \`proven=false\` predicate. The complete upstream JSONL remains the authoritative source for rank intervals and method metadata. Recompute this file from the pinned source rather than editing it by hand.
