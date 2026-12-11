# Literature watch — perfect cuboids and rational elliptic surfaces

Date checked: 2026-12-09

This is a short dated watchlist, not a novelty claim.

## Main perfect-cuboid problem

- **2026-12-01 — Yi Yu, “The Perfect Cuboid Problem …: A Prime–Cofactor Bound on Edges,” aiXiv:2612.00398 / Zenodo 10.5281/zenodo.24702719.** The abstract claims that for any edge of a primitive perfect cuboid, if \(N=a\) for odd \(a\) and \(N=a/2\) for even \(a\), every factorization \(N=p^k m\), with \(p\nmid m\), must satisfy \(p\le m^2\). It gives the corollary excluding edges \(4p^k\) for \(p\ge5\). The listing explicitly labels this AI-assisted, not formalized, and not human-peer-reviewed; the proof has not been independently audited in this project. Treat it as a claimed partial result, not as an established theorem here.
  - Listing: https://aixiv.online/abs/2612.00398
  - Source record: https://zenodo.org/records/24702719

- **2026-10-07 — Valery Asiryan, “On the Rank Condition for Perfect Cuboids,” arXiv:2610.10643.** Proves unconditionally that the three points from a positive cuboid configuration generate a subgroup of rank at least two. This is a necessary condition; it does not exclude rank-two configurations.
  - https://arxiv.org/abs/2610.10643

- **2026-09-29 — Valery Asiryan, “Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids,” arXiv:2609.38650.** Proves finiteness of the number of similarity classes for each fixed squarefree invariant \(N\), with a rank-dependent bound, and a weighted zero-density result. It does not show \(M(N)=0\) for all \(N\).
  - https://arxiv.org/abs/2609.38650

## Distinct Sharipov polynomial conjectures

- **2026-11-30 —** a congruence-family result modulo \(77\) for the degree-12 *third* cuboid polynomial is listed as partial progress on Sharipov's third cuboid conjecture. This is not a proof of the ordinary perfect-cuboid conjecture.
- **2026-11-30 —** a congruence-family result modulo \(143\) for the degree-10 *second* cuboid polynomial is listed as partial progress on Sharipov's second cuboid conjecture. This is also distinct from the ordinary perfect-cuboid existence problem.

Problem progress index: https://aixiv.online/problems/perfect-cuboid-problem

## Rational elliptic surfaces

- **2026-11-13 — Blair Butler and Andreas-Stephan Elsenhans, “Arithmetic information of rational elliptic surfaces, and Shioda's rank 68 elliptic surface,”** Research in Number Theory 12 (2026), article 108. Theorem 1.2 gives an algorithm and Magma implementation for the geometric Mordell–Weil generators, torsion, splitting field, and Galois representation of rational elliptic surfaces. This supplied the bounded integral-section framework used in the torsion-\(T\) surface calculation.
  - https://link.springer.com/article/10.1007/s40993-026-00803-5
  - https://github.com/BlairButler/Rational-Elliptic-Surface

## Scope and caution

As of this check, the indexed status remains **open** for the ordinary perfect-cuboid existence problem. The December 1 prime–cofactor result is new but explicitly partial and not independently checked here. None of the listed papers proves nonexistence of all perfect cuboids.
