# Novelty and pruning checkpoint: the eight replacement fibers are exactly Table (14)

Date: 2026-12-08

## Exact overlap established from the paper text

The arXiv HTML for Cipollini, arXiv:2609.14526v1, lines 208-221 lists the
eight rank-one height/Kummer fibers:

(38,29), (41,18), (64,49), (64,55), (73,64), (74,3), (92,13), (100,59).

These are exactly the eight fibers in the user's "Unconditional replacement
proofs for eight formerly GRH-conditional fibers" summary. The quotient pairs
and successive prime-state counts also match entry by entry.

Thus the supplied eight-fiber proof summary is not evidence of eight new
fiber eliminations beyond the published paper. It is best interpreted as
expanded proof/certificate material for the same eight Table (14) rows,
possibly strengthening or replacing earlier conditional/provisional
certificates. The novelty, if any, lies in the new unconditional certificate
chain or its verification, not in the list of fibers or the broad sieve
method.

Primary source:
https://arxiv.org/abs/2609.14526
Relevant HTML lines 208-221 (Table (14)); lines 134-157 (height/Kummer
principle and deferred tail bound).

## Why this materially changes the research plan

The paper itself states:
- The height/Kummer argument is used on 44 of the final 120 fibers (with
  variants), and the rank-one height/Kummer sieve on another 8.
- The all-order estimate is essential to the terminal congruence tests.
- The derivation is deferred to
  proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md in the companion package.
- The package contains exact scripts, inputs, outputs, valuation trees,
  component/Kummer images, local series and the final ledger.
- The paper's acknowledgements disclose that most arguments beyond the
  author's core 585-fiber argument and the computational package were
  generated with AI assistance.

The eight-fiber summary therefore does not resolve the larger 44+8 dependency
by itself. It may resolve the eight special rank-one rows, but the uniform
tail lemma is also invoked for the 44 Proposition-5 variants. The exact
scope of the proof file must be checked before claiming those 44 are covered
by the same unconditional upgrade.

## Pruning decision

Prune:
- Further derivation of genus-five geometry, master-tuple maps, Kummer
  parity, odd-index subgroup facts, or generic formal-group logarithm bounds.
  These are already in the manuscript or standard literature and our checks
  have not produced a new theorem.
- Further generic literature surveys of sigma functions, rank bounds, and
  division-polynomial valuations.
- Re-running the eight rank descents or repeating finite-field counts absent
  a certificate discrepancy.

Keep:
1. Obtain/read the exact companion proof file and establish its scope: does
   it prove the tail bound for all 44+8 height-sieve uses or only the eight
   replacement fibers?
2. Check its all-order derivation line-by-line against every chart type and
   the finite precision argument.
3. Verify one complete fiber (38,29) from archived input through Omega,
   Kummer/component intersection, height target disks, and empty terminal
   output.
4. Only if a discrepancy emerges, build a small independent checker aimed at
   that discrepancy and then propagate to the remaining seven rows.

## Novelty assessment

At this checkpoint, the work performed here is an audit and literature
synthesis, not a new mathematical result. The potentially original
contribution would be an independently verified proof/certificate audit,
a discovered counterexample or gap, or a new generalizable compression of
the state computations. No such discovery has yet been made.

This is a deliberate pruning point: the package's all-order proof and its
scope are now the highest-value unresolved artifact. If inaccessible, the
honest next step is to request only that one proof file, not continue
re-deriving the surrounding theory.
