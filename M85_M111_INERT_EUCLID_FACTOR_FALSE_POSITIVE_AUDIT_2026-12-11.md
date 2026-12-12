# M-85 / M-111 inert-prime versus Euclid-factor audit

**Date:** 2026-12-11  
**Type:** main-branch cross-era scan, exact squareclass comparison, and false-positive audit.  
**Status:** hand proof in the intersection of the all-odd rank-two Kummer-T branch and the hypothetical primitive-perfect-cuboid setting. The proposed identification is false in the (C>A) orientation; the two results describe distinct prime characters. No new M-number, E1 result, or nonexistence conclusion.

## 1. The pattern noticed

This scan deliberately reaches from the early matching-triangle/Kummer work to the later fifth elliptic quotient.

- **M-85** assigns, for each odd (p\mid N) in the all-odd rank-two Kummer-T branch, parity bits to the three matching-triangle Euclid factors
  [
  C_i=m_i(m_i+n_i),\qquad C_1C_2C_3=W^2.
  ]
  The three local bits have even sum. On (q_A)-support, the bit (v_p(C_2C_3)\bmod2) is the signed Gaussian channel (1_{p\mid G_+}).
- **M-90/M-92** introduce the fifth-elliptic weighted pair
  [
  K_+=VE+UG,\qquad K_-=VE-UG,
  ]
  with exceptional product
  [
  K_+K_-=(V^2-U^2)B^2.
  ]
  Its prime divisors are (B)-supported or (1,7\pmod8).
- **M-111** says the total (7\pmod8)-prime valuation in (K_+K_-) is odd exactly when (C>A).

The seeming pattern is that both M-85 and M-111 are parity statements about products of factors attached to the same hypothetical cuboid, with M-85 also connected to Gaussian orientations.

> **Question.** Is M-111's inert (7\pmod8) parity just the aggregate of M-85's three matching-triangle Euclid-factor parity bits—or, equivalently, can the fifth-half inert character be identified with the Euclid-factor/Gaussian-channel character?

## 2. Answer: no; the (C>A) branch separates them

M-85 has the exact global square
[
C_1C_2C_3=W^2.
]
Consequently, for every prime (p), and in particular after restricting to (p\equiv7\pmod8),
[
oxed{\sum_{p\equiv7\ (8)}v_p(C_1C_2C_3)\equiv0\pmod2.}
\tag{1}
]

M-111 gives instead
[
oxed{\sum_{p\equiv7\ (8)}v_p(K_+K_-)\equiv
\mathbf1_{\{C>A\}}\pmod2.}
\tag{2}
]

Therefore, when (C>A), the (7\pmod8) component of (K_+K_-) is nontrivial while that of (C_1C_2C_3) is trivial. In particular,
[
oxed{[K_+K_-]\ne[C_1C_2C_3]\quad(C>A)}
\]
in the rational squareclass group. More specifically, their quotient has odd total valuation among the primes (7\pmod8), so it cannot be a rational square.

When (C<A), both displayed aggregate (7\pmod8) parities are zero. That agreement of one projected character is **not** an equality of the full squareclasses: it says nothing about primes in other residue classes.

This is a genuine false-positive resolution. The two parity systems are not two descriptions of one universal product character. M-111 contributes an additional orientation-sensitive inert-prime character.

## 3. Why the Gaussian channel does not absorb the inert contribution

For an odd prime (p\equiv7\pmod8), one has (p\equiv3\pmod4), so (p) is inert in \(\mathbb Z[i]\). It cannot be assigned to either member of a split Gaussian conjugate pair \(\pi,\bar\pi\).

In particular, the M-85 (q_A)-channel identity
[
1_{p\mid G_+}=v_p(C_2C_3)\pmod2
]
is a statement on (q_A\cap N), where M-42's Gaussian channel applies. Every odd prime dividing (q_A\mid D) is (1\pmod4): it divides the hypotenuse of a primitive body-diagonal Pythagorean triangle after the appropriate atom normalization. Thus a (7\pmod8) prime cannot lie on (q_A), and the inert M-111 contribution cannot be a (q_A) split-orientation bit.

M-92's alternative (p\mid B) remains important, but M-180 sharpens it for the specific inert primes p≡7 dividing V²−U²: p∤E,G, and if p|B then p∤A,C,F, so p is singleton-B and lies in none of the B-star atoms (v,e,q_B). If p∤B, its only possible physical edge support is the ordinary AC edge (p|u, hence p|F) or no edge support. Under E1, M-178 further forces p∤D. Thus the inert primes in M-111's exceptional channel are outside all three q-atoms and, under E1, outside the body diagonal.

## 4. Precise scope of the conclusion

The comparison is made only when both theorem hypotheses hold: a hypothetical primitive perfect cuboid with integral body diagonal, and the all-odd rank-two Kummer-T branch required by M-85.

What is proved:

1. The M-85 product (C_1C_2C_3) has trivial squareclass, hence even (7\pmod8) valuation parity.
2. The M-111 weighted product has (7\pmod8) parity (1) if (C>A), and (0) if (C<A).
3. Therefore the two products cannot represent the same squareclass in the (C>A) case.
4. The (q_A) Gaussian split-prime orientation channel cannot itself carry a (7\pmod8) inert prime.

What is **not** proved:

- No equality or inequality between the complete products (C_1C_2C_3) and (K_+K_-) is asserted for (C<A).
- No relation is established between each individual (v_p(K_+K_-)) and the M-85 vector ((v_p(C_1),v_p(C_2),v_p(C_3))\bmod2).
- M-111 alone does not identify a particular prime or assign it to (K_+) rather than (K_-); M-180 later supplies the primewise signed selector. Whether a given inert prime divides B remains a separate support case.
- This does not constrain the common twist in M-87, prove E1, or prove perfect-cuboid nonexistence.

The useful interpretation is that the fifth-half quotient carries a separate inert-prime coordinate which must be retained alongside (not folded into) the three matching-triangle Euclid-factor bits and the split Gaussian orientation bits.

## 5. Literature check

The targeted search looked for a published identification between (i) the product-square parity code of the three matching-triangle Euclid factors in the all-odd Kummer-T branch and (ii) the orientation-sensitive (7\pmod8) valuation of the fifth elliptic weighted pair (VE\pm UG).

No such combined statement was located in the inspected literature:

- Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328, develops the genus-three/elliptic reduction and discusses the remaining genus-five and \(\mathbb Q(\sqrt2)\) directions; the inspected abstract and discussion do not state this M-85/M-111 comparison. https://arxiv.org/abs/2604.09328
- Peschmann, *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072, gives bounded-fiber exclusions and genus-five/elliptic methods, not this matching-Euclid versus inert fifth-half squareclass comparison. https://arxiv.org/abs/2604.28072
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), supplies Gaussian-integer cuboid parametrization background, but not the fifth-elliptic weighted-pair inert parity. https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Plick, *A New Constraint on Perfect Cuboids*, *Integers* 17 (2017), A3, gives segment-divisibility restrictions, not this cross-coordinate character comparison. https://math.colgate.edu/~integers/r3/r3.pdf

The result above is therefore answered internally by the exact square identity in M-85 and the residue-class parity in M-111. This is a targeted negative literature search, not an exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority review. No absolute novelty claim is made.

## 6. Repository disposition

Record this as a **cross-theorem false-positive audit**, not a new M-theorem. It sharpens the existing M-92/M-111 crosswalk by comparing that inert channel with the earlier M-85 matching-Euclid parity code. The distinction matters for any future combined descent: split Gaussian orientation, matching-Euclid parity, and fifth-half inert parity are separate coordinates unless a further arithmetic map is proved.


## 7. Later primewise refinement (M-180/M-181)

The original M-85/M-111 comparison above correctly records what M-85, M-92, and M-111 alone established. Subsequent theorems sharpen that boundary:

- M-180 proves that every odd p|V²−U² with p∤EG is assigned to exactly one of K± by the signs U≡±V and E≡∓G. Every p≡7 mod8 dividing V²−U² automatically has p∤EG, so the M-111 inert contribution is now assigned prime by prime.
- M-181 proves p∤H R L for every such p. Under E1, M-178 forces p∤T and p∤D; M-117 then gives an empty body-Gaussian activation mask. E1 additionally requires both R/H and L/H to be quadratic residues modulo p.
- Thus the inert fifth-half channel is separate from the M-85 matching-Euclid square product, the q-atom/body-Gaussian support, and the E1 root divisibility support. It is not a false identification with the M-85 parity vector; it is a separate local coordinate with an E1 residue condition. M-182 then shows that its fifth-Kummer valuation parity is exactly the M-91 affine prediction from the old four-quotient sum-edge state; the remaining issue is the unit-character relation to the E1 roots.

See:
- M-180: SINGLETON_B_TO_FIFTH_HALF_WEIGHTED_SIGN_ROUTING_THEOREM_2026-12-11.md
- M-181: E1_INERT_PRIME_LOCAL_ROOT_RESIDUE_OBSTRUCTION_2026-12-11.md
- M-182: E1_INERT_PRIME_FIFTH_KUMMER_AFFINE_PARITY_CROSSWALK_2026-12-11.md
