# Literature scan: master-tuple tail and recent adjacent preprints

**Date:** 2026-12-12  
**Purpose:** audit whether the three-coupled-Pythagorean restart opens territory not already covered, and record nearby new literature.  
**Status:** source-level scan, not a full referee audit of every paper.

## 1. The coupled Euclid-pair restart is already subsumed by the master tuple

Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328 (2026), §2.1–2.3, starts with two primitive Euclid pairs. It constructs the three edges
\[
e_1=U_1U_2,\quad e_2=V_1U_2,\quad e_3=U_1V_2
\]
up to a common rational scale. Two face-diagonal conditions are automatic; the third face diagonal is the Master condition
\[
(V_1U_2)^2+(U_1V_2)^2=\square,
\]
and the space diagonal is a second square condition
\[
(W_1U_2)^2+(U_1V_2)^2=\square.
\]
This is the two-pair master-tuple architecture. Peschmann's companion arXiv:2604.28072, Theorem 1.2, proves that every primitive Euler brick is covered by this parametrization (up to the stated edge swap). Thus parametrizing the three odd-edge triangles separately does not reveal an omitted degree of freedom: the third pair is constrained by the master condition and can be read as the Euclid parametrization of the body-diagonal triangle.

The exact dictionary is recorded in M-191. In particular, if the master pairs are \((\alpha,\beta)\), \((\mu,\nu)\), then the first two M-191 pairs are those same pairs, while the third pair \((m,n)\) satisfies
\[
(d_brs)^2+(d_cpq)^2=(d_kmn)^2,
\]
which is exactly \((B/2)^2+(C/2)^2=(G/2)^2\), i.e. the Master condition.

## 2. Bounded master-fibre eliminations

Peschmann, arXiv:2604.28072, claims unconditional exclusion on 1,072 explicit master-tuple fibres with \(\max(m,n)\le100\). Cipollini, arXiv:2609.14526, claims to eliminate the other 968 admissible fibres in the same range, hence all 2,040 admissible fibres with \(m\le100\). Both papers explicitly leave the unrestricted problem open; the remaining master parameter is unbounded.

**Audit qualification.** A Pith machine review of Cipollini's paper (15 Sep 2026; not human-reviewed and not itself a mathematical authority) identifies a specific load-bearing issue: the p-adic height sieve used for at least 52 fibres depends on an all-order tail bound deferred to the companion file PROOF_UNIFORM_HEIGHT_UPGRADES.md, without a self-contained derivation in the article. This is a concrete item for independent audit, not a refutation. Until that bound is checked, describe the 2,040-fibre closure as the authors' claimed result, with this verification caveat.

## 3. New December 2026 adjacent items

### Yi Yu, “A Prime--Cofactor Bound on Edges,” Zenodo 10.5281/zenodo.24702719 / aiXiv:2612.00398 (1 Dec 2026)

The abstract claims that if \(N=a\) for the odd edge or \(N=a/2\) for an even edge of a primitive perfect cuboid, then every factorization \(N=p^k m\), \(p\nmid m\), satisfies \(p\le m^2\). It derives the corollary that no primitive perfect cuboid has an edge \(4p^k\) for prime \(p\ge5\). The archive labels the work AI-assisted and says it has not been human peer-reviewed. The PDF was not accessible in this scan, so the proof has **not** been audited here. The repo's existing idea ledger already records this as an unverified necessary condition; do not use it as a theorem until the proof and hypotheses are checked.

### Shuma Sato, “Curves of Genus at Most One on the Perfect Cuboid Surface,” Hexagon 2612.00964v1 / aiXiv:2612.03292 (9 Dec 2026)

The abstract claims a classification of irreducible curves of geometric genus at most one on the perfect-cuboid surface, and a Bombieri–Lang conditional finiteness consequence. The archive labels the text primarily AI-generated, reports no bibliography entries, and states that no part has been checked and understood by a human. This is a lead for a future geometric-literature audit, not a result to import into the arithmetic branch as established.

### Stéphane Yelle, “An Elementary Obstruction to the Existence of a Perfect Cuboid,” arXiv:2602.00239 (30 Jan 2026)

The paper introduces triangular-remainder coordinates for a Pythagorean triple:
\[
x=c-a,\quad y=c-b,\quad r=a+b-c,\quad r^2=2xy.
\]
This identity is elementary and gives a useful alternative coordinate system for a single face. The paper's introduction explicitly says it is exploratory and does not claim a definitive impossibility result. Its later discussion of flexible divisibility propagation/descent is qualitative in the accessible text; no strict descent measure or general descent theorem is supplied there. It is therefore prior exploratory work on face-gluing language, but not a proved global obstruction.

## 4. Research decision

The three-pair parametrization experiment has now been closed as a reformulation. It produced the exact M-191 common-gcd organization, but the master-tuple dictionary shows that this is not a new parameter space or a contradiction.

The mathematically meaningful frontier is the unbounded master-tuple tail: find a parameter-uniform obstruction to the simultaneous square conditions, or a genuine global theorem controlling the arithmetic of the master fibres. Another layer of Euclid-pair gcd bookkeeping is not, by itself, a promising next step.

## References

- Peschmann, arXiv:2604.09328: https://arxiv.org/abs/2604.09328
- Peschmann, arXiv:2604.28072: https://arxiv.org/abs/2604.28072
- Cipollini, arXiv:2609.14526: https://arxiv.org/abs/2609.14526
- Yi Yu, Zenodo 10.5281/zenodo.24702719: https://zenodo.org/records/24702719
- Shuma Sato, Hexagon 2612.00964v1: https://hexagonmath.org/2612.00964v1
- Yelle, arXiv:2602.00239: https://arxiv.org/abs/2602.00239
- Pith machine review of Cipollini: https://pith.science/paper/2609.14526
