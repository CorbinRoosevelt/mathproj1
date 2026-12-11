# Audit note: orthogonal gcd–lcm decomposition of the six primitive hypotenuses

**Date:** 2026-12-11  
**Status:** redundant derivation audit; not a new numbered claim and not a novelty claim.

## Purpose and correction

This note was created during a continuation session before the complete current-main theorem index had been inspected. The main branch already contains M-119, M-121, M-123, M-124, and M-125, which subsume the proposed cross-network statement below. In particular:

- M-119, SIX_TRIANGLE_DIAGONAL_PRIME_ISOLATION_THEOREM_2026-12-11.md, already records that every odd prime dividing D is absent from the matching-derived hypotenuses and occurs in exactly two or three body-derived hypotenuses, with triple occupancy detected by T.
- M-121, NINE_TRIANGLE_CUBIC_HYPOTENUSE_LAW_2026-12-11.md, gives the full nine-hypotenuse product and primewise occupancy/valuation compensation.
- M-123 and M-124 give the face/body and matching/face gcd matrices; M-124 explicitly includes gcd(h_i,H_j)=1 for every matching/body pair.
- M-125 aggregates all 36 pairwise gcds among the nine primitive hypotenuses.

Accordingly, the following statement is correct but **not new relative to this repository**, and should not be cited as M-119 or as a novel theorem. It is retained only as a proof cross-check of the already indexed results.

## Redundant statement

Let h_A,h_B,h_C be the matching-derived primitive hypotenuses and H_A=D/q_A,H_B=D/q_B,H_C=D/q_C the body-derived primitive hypotenuses. The established M-116/M-117 identities give

\[
h_Ah_Bh_C=Z^2,\qquad \gcd(Z,D)=1,
\]
\[
\gcd(H_A,H_B)=D/(q_Aq_B),\quad
\gcd(H_A,H_C)=D/(q_Aq_C),\quad
\gcd(H_B,H_C)=D/(q_Bq_C),
\]
\[
\gcd(H_A,H_B,H_C)=T=D/(q_Aq_Bq_C).
\]
Since each h_i divides Z^2 and each H_j divides D, it follows that
\[
\gcd(h_i,H_j)=1\qquad\text{for every }i,j.
\]
Since q_A,q_B,q_C are pairwise coprime divisors of D,
\[
\operatorname{lcm}(H_A,H_B,H_C)=D.
\]
These are direct consequences of M-116/M-117 and are already subsumed by the later indexed nine-triangle gcd-matrix and energy results.

## Session lesson

The repository's current research/STATUS.md, research/CLAIM_LEDGER.md, research/DEPENDENCY_MAP.md, and research/FILE_CATALOG.md must be checked before assigning any claim number or describing a synthesis as new. The next research effort should follow the active priority in research/STATUS.md: the universal Master-Hit E1 obstruction, not another restatement of the nine-triangle gcd lattice.
