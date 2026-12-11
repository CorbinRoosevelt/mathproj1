# 51. Exact 44-fiber list and refined tail-bound scope

Date: 2026-12-08

## Novelty gate

- Prior art: Cipollini's source mirror, exact arXiv v1 LaTeX source `source0.tex`, §3 and equations `forty-six`, `seventy-four`, `height-states`.
- New delta: extract the exact 44 Proposition-5-variant fibers and distinguish the heterogeneous proof mechanisms before deciding which cases require the p-adic tail estimate.
- Value: prevents a false audit obligation (demanding p-adic evidence for a purely algebraic/rank-zero case) and identifies the exact tail-lemma coverage question.
- Prune: do not perform a blanket 52-row p-adic audit. First classify the 44 variants by whether they actually invoke a truncated p-adic power-series test.

## Exact primary-source extraction

The paper says that among the final 120 fibers, 46 are handled first; 44 use variants of Proposition 5, and two (80,33), (94,93) use a purely algebraic higher 2-isogeny rank-zero target. The 46 fibers in the displayed list are:

(28,27), (40,1), (43,8), (43,42), (48,25), (48,29), (49,48), (53,30), (61,14), (62,61),
(63,22), (64,7), (64,39), (65,12), (65,34), (67,12), (67,20), (67,66), (70,19), (72,37),
(73,14), (76,29), (79,12), (79,58), (80,33), (81,10), (83,36), (83,54), (83,58), (83,70),
(84,47), (85,66), (86,19), (87,28), (88,43), (91,72), (92,21), (92,47), (94,93), (95,12),
(95,72), (96,89), (97,20), (97,24), (97,68), (98,81).

Remove (80,33) and (94,93): those two are explicitly assigned to the purely algebraic higher 2-isogeny rank-zero method, leaving exactly 44 Proposition-5 variants.

The paper describes heterogeneous variants: three rank-one quotients, direct calculations on the genus-five curve, the genus-three/CM bridge, and extra square/component/Kummer conditions. It does not say all 44 use one identical rho-function or one identical chart family.

The other 74 fibers are broken down as 35 higher 2-isogeny rank-zero cases on E_uV, 23 central-L-value rank-zero cases on E_UW, six C_± higher-descent/full-five/CM cases, eight rank-one height/Kummer cases, one exact 2-primary projection case (71,64), and one algebraic 8-descent case (89,40).

The eight rank-one height/Kummer cases are exactly the eight in the user's supplied proof summary:
(38,29), (41,18), (64,49), (64,55), (73,64), (74,3), (92,13), (100,59).

## Correction to the earlier scope framing

Calling this simply “52 identical tail-bound applications” is too coarse. The 44 are variants of Proposition 5, and the paper names several different geometric/arithmetic mechanisms. Some variants may use a p-adic truncated series; others may be discharged by algebraic, CM, square-class, or component conditions without invoking the tail estimate in the same way.

The paper nevertheless states the coefficient estimate on every accepted chart and says its derivation is in the companion package. The correct audit must therefore classify the 44 cases by actual dependence on the coefficient tail, rather than assume every one has the same dependency.

## Revised audit matrix

For each of the 44 Proposition-5 fibers (not the two algebraic rows) record:
1. Proposition-5 variant actually used;
2. whether a p-adic rho-series is evaluated at all;
3. if yes, exact rho expression, quotient curves, prime(s), chart families, center types, and rescaling;
4. alpha scalar bounds if rank-one height terms occur;
5. all-order tail lemma invocation and matching hypotheses;
6. finite-degree coefficient precision certificate, separately from the infinite tail;
7. terminal solver completeness status.

Only rows with a p-adic truncated-series test need items 2–7. Algebraic/CM/square/component-only rows should be marked not applicable with the exact alternative obstruction cited.

## Pruning decision

**Keep** the exact classification task. It is a sharper and more useful audit than the former blanket “52 rows” formulation.

**Prune** any attempt to rederive the universal coefficient bound or duplicate the eight supplied expansions. First establish which remaining fibers actually consume that bound.

## Epistemic status

- Independently extracted from the paper's native TeX source mirror: the exact 44-fiber list, the heterogeneous variant description, the 74-case method partition, and the eight height/Kummer list.
- User-supplied: detailed replacement proof summary for the eight rank-one fibers.
- Not independently checked: companion package proof, exact per-fiber variant assignment within the 44, and source-level p-adic certificate records.

Source mirror (pinned commit): https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/210328/source0.tex
