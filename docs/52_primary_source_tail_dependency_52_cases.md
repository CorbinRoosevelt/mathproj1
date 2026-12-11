# 52. Primary-source dependency audit: all 52 height/Kummer fibers

Date: 2026-12-08

## Novelty gate

- Prior art: Cipollini arXiv:2609.14526v1 native TeX, section “The final 120 fibers”, equation (height), coefficient-tail paragraph, Proposition `height`, and the 46/74 fiber partition.
- Delta: resolve whether the all-order tail estimate is merely an eight-fiber replacement detail or is structurally load-bearing across the broader Proposition-5 family.
- Value: determines the true audit scope and prevents incorrectly pruning the 44 Proposition-5 cases.
- Prune condition: once every fiber's exact rho/chart/precision record is mapped, do not revisit the global dependency question unless a contradiction appears.

## Direct source reading

The paper states the common tool for most of the final fibers is a correlated p-adic height sieve on the direct genus-five curve. It defines the height equation rho(T), then states the coefficient bound on every accepted chart and defers its all-order derivation to `proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md`. It derives the p^20 congruence from that bound.

Immediately afterward it states Proposition 5 (the height/Kummer elimination principle). Its proof explicitly invokes the all-order tail estimate to justify every terminal polynomial test modulo p^20, including branch and infinity charts.

The paper then says 44 of the 46 fibers in the first final block use variants of Proposition 5. Therefore the tail estimate is a load-bearing hypothesis for those 44 variants, even though the geometric reduction and extra square/component/Kummer conditions vary by fiber.

Separately, the other 74 fibers include eight rank-one height/Kummer cases. Their table gives the same eight pairs and state counts supplied in the user's detailed proof summary. Those cases also use the p-adic height/Kummer sieve and the same terminal-series logic; the supplied summary gives explicit all-order and p^20 details for them.

Thus the correct high-level count is 44 Proposition-5 variants plus eight rank-one height/Kummer cases = 52 cases whose proof family depends on the all-order tail estimate. This does NOT mean there are 52 identical rho-functions, quotient pairs, primes, or chart sets.

## What this resolves, and what it does not

Resolved from the paper's logical structure:
- The tail estimate is not merely a local detail of the eight replacement fibers.
- It is explicitly used in the proof of Proposition 5.
- Each of the 44 Proposition-5 variants invokes that principle, so the tail lemma is load-bearing for those 44.
- The eight additional rank-one height/Kummer rows are a separate family but use the same p-adic terminal-series mechanism; the user's summary supplies their detailed calculations.

Not resolved:
- The paper's prose does not give a row-by-row map from the 44 fibers to the exact Proposition-5 variant, rho expression, quotient curves, p, chart centers, and precision logs.
- It does not in the paper body prove the all-order lemma; it defers that proof to the companion package.
- The eight-case proof summary supplied by the user is not by itself evidence that every distinct chart/variant among the other 44 has been source-verified.

## Revised next task

Do NOT ask whether the 44 use the tail bound: the source establishes that they do through Proposition 5. Instead build the per-fiber dependency matrix:

fiber | variant | rho expression | quotient(s) | p | chart families | alpha valuation | finite precision | tail lemma reference | terminal completeness

The most important audit is whether the companion proof's “every accepted chart” lemma is truly uniform under every transformation used by the 44 variants, especially direct genus-five versus genus-three/CM bridge charts and any extra square/component conditions. Extra local conditions can only shrink the state set; they do not automatically establish coefficient bounds for a different rho or chart parametrization.

## Pruning decision

Keep the per-fiber mapping and uniform-hypothesis check. Prune the former global question “do all 44 need the tail?” because the paper's Proposition-5 proof answers it affirmatively.

Do not derive the all-order estimate again. The useful contribution is independent checking of its hypotheses and exact implementation coverage, or discovery of a mismatch.

## Epistemic status

- Independently read in the native TeX source: the height equation, all-accepted-chart coefficient bound, p^20 consequence, Proposition-5 hypotheses and proof, 44 Proposition-5 variant count, and separate eight rank-one height/Kummer rows.
- User supplied: detailed proof summary for the eight rank-one replacement cases.
- Not independently inspected: the original companion proof file or per-fiber package certificate records.

Pinned source: https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/210328/source0.tex
