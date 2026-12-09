# 50. Independent Lean fiber project: overlap and pruning audit

Date: 2026-12-08

## Novelty gate

- Prior art inspected: https://github.com/yachi/lean-playground, especially `LeanPlayground/PerfectCuboid/FiberList.lean`, `FiberDescent.lean`, `DescentCheck.lean`, `DescentClass.lean`, and README section “Perfect cuboids: fibers and descent”.
- Candidate delta: test whether an independent Lean formalization covers any of the eight target fibers, and determine whether its checker/certificate architecture can independently validate parts of the p-adic route.
- Value: identify genuine independent overlap and avoid duplicating already formalized fiber eliminations.
- Prune: do not try to port its rank-zero descent to the eight targets unless one of their selected pair curves has rank zero and Sha[2]=0; the project itself states these are necessary conditions for its descent.

## Findings from source inspection

`FiberList.lean` explicitly lists 91 fibers and proves a theorem that a perfect cuboid cannot lie on any listed fiber. The list is compiled from several routes:
- 41 fibers through the pair (V,W);
- 21 through (U,W);
- 24 through (U,V), using a D-twist when V²-U² is not square;
- two through the auxiliary E'' curve / pair (2UV,W²);
- three through E'' / pair (U²,V²).

The file gives a kernel-checked Lean theorem `IsPerfectCuboid.not_onFiber_of_mem`; the generated fiber certificates are connected to a checker with a proved soundness theorem. The README says the method needs a rank-zero curve and Sha[2]=0. It also records a finite scope: most rank-zero candidates considered have m≤40, with explicit modulus limitations.

I compared the exact `provedFibers` list with the eight targets:
(38,29), (41,18), (64,49), (64,55), (73,64), (74,3), (92,13), (100,59).
None occurs in the 91-element list. Thus this is genuinely independent formal work on nearby fibers, but it is not an independent proof of any of the eight closures.

## What is new/useful here

1. Independent confirmation of the master-tuple/fiber reduction and pair-curve framework exists in Lean, with theorem attribution to Peschmann and Cipollini.
2. The 91 exclusions use a materially different proof mechanism: rank-zero elliptic descent plus finite modular certificates, not the p-adic height sieve.
3. The Lean project proves its finite checker sound, which is a useful model for certificate design and a potential route to independently replay selected elementary/local finite checks.
4. The project also explicitly marks the boundary of that method: positive rank or nontrivial Sha[2] blocks this particular descent. This explains why it does not simply subsume the eight rank-one height/Kummer cases.

## Pruning decision

**Prune as a direct attack on the eight target fibers.** None is in the formal 91-fiber list, and the necessary rank-zero/Sha[2] conditions make a naive port unlikely to work.

**Keep as a reference for independent certificate-checking architecture only.** Do not port the whole project or repeat its 91 eliminations. If we need a second checker for a finite residue subroutine, inspect `DescentCheck.lean` and the generated certificates for a narrowly reusable pattern.

## Research priority

Return to the user's supplied proof summary and audit the actual load-bearing claim: the all-order coefficient bound and its exact scope. The eight-case summary is already available; do not ask the user to provide it again. The public companion archive remains a binary ZIP, so distinguish mathematical audit of the supplied proof description from source-level verification of the original file.

## Epistemic status

- Independently inspected: README and `FiberList.lean` source; exact list and theorem structure.
- Direct comparison: none of the eight target pairs appears in `provedFibers`.
- Not checked: full Lean build in this environment; individual 91 generated certificates; any relationship between the 91 list and Cipollini's complete 968-case residual list beyond the README's attribution and chronology.
