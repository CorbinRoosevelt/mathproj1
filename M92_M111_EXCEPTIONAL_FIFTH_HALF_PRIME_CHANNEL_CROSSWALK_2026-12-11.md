# M-92 / M-111 cross-era audit: the exceptional fifth-half prime channels

**Date:** 2026-12-11  
**Type:** cross-theorem pattern scan, exact hand deduction, and novelty-control note.  
**Status:** the local pattern is real. The coarse support alternatives of M-92 and the orientation-sensitive valuation parity of M-111 fit together exactly through M-90's exceptional product identity. This is a crosswalk, not a new M-number, global obstruction, or proof of perfect-cuboid nonexistence.

## 1. Why these theorems belong together

The scan deliberately reaches back to the genus-five / fifth-elliptic-factor work rather than restricting attention to the later M-130--M-175 product network.

- M-90 constructs the fifth elliptic half and its three weighted sum/difference pairs.
- M-92 gives a prime-support restriction for the exceptional pair (K_+=VE+UG), (K_-=VE-UG): an odd prime dividing either factor either divides the physical edge (B), or is (1) or (7\pmod 8).
- M-98 intersects the (3)- and (5)-support forced by M-92 with the three legacy twist windows and the physical B-star.
- M-111 later identifies the total (7\pmod8)-prime valuation parity of the same exceptional pair with the geometric edge-ordering condition (C>A).

This suggests the question:

> **Question.** Are M-92's support alternatives and M-111's (7\pmod8) parity two unrelated facts, or do they give a single orientation-sensitive decomposition of the prime content of the fifth elliptic Kummer input? In particular, which part can be carried by the physical B-star, and which part is invisible to Gaussian split-prime orientation data?

## 2. Exact answer

Use M-90's identity
\[
K_+K_-=(V^2-U^2)B^2,
\qquad U=A/u,\quad V=C/u,\quad W=F/u,
\]
where (U) is odd, (V) is even, (gcd(U,V)=1), and (W^2=U^2+V^2).

For every odd prime (pmid K_+K_-),
\[
v_p(K_+)+v_p(K_-)=v_p(V^2-U^2)+2v_p(B).
\tag{1}
\]

Combining M-92 and M-111 gives the following exhaustive *residue-class-level* interpretation:

1. **(p\equiv3,5\pmod8).** M-92 forces (pmid B). In particular, every (5)-divisor of (K_+K_-) is supported on (B); M-75's unique-5-atom theorem then places it in exactly one of the B-star atoms (v,e,q_B). M-98 further describes how these three atoms meet the legacy twist windows.
2. **(p\equiv1\pmod8).** Such a prime is allowed by M-92 through (V^2-U^2), and it splits in \(\mathbb Z[i]\). The present theorems impose no fixed parity on its total exponent in (K_+K_-).
3. **(p\equiv7\pmod8).** Such a prime is also allowed by M-92 through (V^2-U^2), but it is inert in \(\mathbb Z[i]\). M-111 gives the exact aggregate parity
\[
\boxed{
\sum_{p\equiv7\ (8)}
\bigl(v_p(K_+)+v_p(K_-)\bigr)
\equiv \mathbf 1_{\{C>A\}}\pmod2.
}
\tag{2}
\]
Thus if (C>A), at least one (7\pmod8) prime occurs to odd total exponent in the exceptional weighted pair. If (C<A), the total (7\pmod8) exponent is even (possibly zero).

The three cases are exhaustive for odd primes. The (7\pmod8) class is not a fourth physical atom: a prime in this class may also divide (B). What is distinguished is its *Gaussian splitting behavior* and the parity of its total contribution.

## 3. Proof and the exact boundary

For (p
mid B), M-90's product identity implies (pmid V^2-U^2). Since (p
mid U), reduction of (W^2=U^2+V^2) modulo (p) gives
\[
W^2\equiv2U^2\pmod p,
\]
so (2) is a quadratic residue and (p\equiv1,7\pmod8). This is M-92.

For the sharper (7\pmod8) parity, M-111 proves (V^2-U^2\equiv-1\pmod8) when (C>A), and (V^2-U^2\equiv1\pmod8) when (C<A). Every odd prime divisor of (V^2-U^2) is (1) or (7\pmod8). The product of the (1\pmod8) prime powers is (1\pmod8), while each (7\pmod8) prime contributes a factor (-1\pmod8) to odd exponent. Therefore the parity of the total (7\pmod8) exponent is exactly the sign of (V^2-U^2), which is (\mathbf1_{C>A}). Equation (1) shows that the factor (B^2) does not change this parity. This is precisely M-111's weighted-sum formulation.

The Gaussian consequence is important but limited. A prime (p\equiv7\pmod8) is (3\pmod4), hence inert in \(\mathbb Z[i]\). It cannot be assigned to one of the split Gaussian prime/conjugate-prime orientation choices used in the six-Gaussian generator. When (C>A), the exceptional fifth-half pair therefore has a nontrivial inert-Gaussian squareclass component. This is a genuine extra channel that must be retained in any joint fifth-half/Gaussian descent.

However:
- M-92 alone does not say that every (7\pmod8) divisor is coprime to B. M-180 later shows that if such a prime divides B, it is singleton-B and therefore lies in none of the B-star atoms (v,e,q_B): it may divide the edge B, but not its atom content.
- M-111 alone does not say that a (7\pmod8) prime divides (N=\operatorname{sf}(ABCD/2)), any one of the six physical atoms, or a specified Euclid factor. M-180/M-181 later show that these primes avoid all q-atoms and the E1 root factors; under E1, M-178 forces them off D as well.
- M-111 alone gives only aggregate parity and does not assign a prime to (K_+) rather than (K_-); M-180 later supplies an exact primewise signed selector for every p≡7 dividing (V²−U²).
- The (1\pmod8) split-prime contribution has no corresponding parity law here.

Thus the pattern is a refined *local input decomposition*, not a global compatibility theorem.

## 4. What is genuinely added, and what is not

M-92 already proves the (p\equiv3,5\pmod8\Rightarrow p\mid B) support implication and the unique B-star localization at (p=5). M-111 already proves the orientation-sensitive (7\pmod8) parity and its inertness in \(\mathbb Q(i)\). The crosswalk does not re-prove either as a new theorem.

The previously unisolated synthesis is the combined classification of the same (K_+K_-) prime content:
- the (3,5\pmod8) part is forced onto the physical (B)-edge (with the 5-part further atom-localized);
- the (1\pmod8) part is Gaussian-split and parity-unresolved;
- the (7\pmod8) part is Gaussian-inert and has a prescribed aggregate parity determined by (C>A).

This also corrects a tempting overstatement: it would be false to say that all primes in the exceptional weighted pair are Gaussian-split orientation primes. When (C>A), M-111 forces an odd inert contribution.

**Disposition:** real cross-theorem pattern; no new M-number; record as a cross-era crosswalk and dependency clarification. It does not add a Kummer rank, determine the common all-six twist, prove E1, or exclude a perfect cuboid.

## 5. Literature search

The targeted search used the exact weighted forms (VE\pm UG), the product (V^2-U^2), and the combination of (7\pmod8) valuation parity with the fifth elliptic/Kummer factor.

No published source was found stating this combined support-and-orientation decomposition. The inspected literature provides adjacent ingredients:
- W. J. A. Colman, *A Perfect Cuboid in Gaussian Integers* (1992), develops Gaussian-integer cuboid parametrizations, but the inspected paper does not state this fifth-half weighted-pair parity dictionary: https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Thomas A. Plick, *A New Constraint on Perfect Cuboids*, *Integers* 17 (2017), A3, gives segment divisibility restrictions, not this genus-five weighted Kummer input: https://math.colgate.edu/~integers/r3/r3.pdf
- René Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks* (2026), discusses master-tuple, elliptic, and \(\mathbb Q(\sqrt2)\) methods, but the inspected abstract does not give this exact (K_+K_-) decomposition: https://arxiv.org/abs/2604.09328
- Standard quadratic reciprocity supplies the residue tests (p\equiv\pm1\pmod8) for (2) to be a square and the Gaussian split/inert dichotomy modulo (4). These ingredients are classical.

This is a targeted negative search, not an exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority review. No absolute novelty claim is made.

## 6. Crosslinks and next useful question

- M-90: fifth elliptic half and the exceptional product identity.
- M-92: exceptional weighted-sum prime support and B-star localization.
- M-98: B-star transversal of the three legacy twist windows.
- M-111: orientation-sensitive inert-prime parity.
- M-87/M-91: Gaussian common twist and affine fifth-factor Kummer map.
- M-166/M-170: limits of recovering weighted-sum coordinates from atom parity or symmetry alone.

The next meaningful question is whether the (7\pmod8) inert parity can be expressed as a character of the *fifth-factor Kummer coordinates* together with the physical B-star state, rather than as a free external parity bit. The current theorems do not supply that map; M-166 warns that atom parity alone is insufficient in a related sum-coordinate problem.


## 7. Later M-180/M-181 refinement

The original M-92/M-111 crosswalk classified prime support by residue class and gave the aggregate inert parity. Two later exact results sharpen it:

- **M-180** assigns every p≡7 prime dividing V²−U² to exactly one of K+ or K− using the signs U≡±V and E≡∓G. It also proves p∤EG for every such prime. If p|B, it is singleton-B rather than a prime in the B-star atoms; if p∤B, its only possible edge support is the ordinary AC edge or no edge support.
- **M-181** proves p∤H R L, so E1 requires both normalized Brahmagupta factors R/H and L/H to be quadratic residues modulo p. Under E1, M-178 further forces p∤T and p∤D, and M-117 gives an empty body-Gaussian activation mask.

Thus the inert channel is now primewise routed and separated from the E1 root, q-atom, and body-Gaussian supports. M-182 shows that the fifth Kummer valuation parity is exactly the M-91 affine prediction, so the remaining problem is not another parity bit but a unit-character bridge. The remaining problem is global: combine the Q(√2) residue symbols with the p≡1 factors and the 2-adic data, or connect them to the fifth-factor Kummer coordinates in a way that forces a contradiction.

See M-180, M-181, and M-182 in the current claim ledger.
