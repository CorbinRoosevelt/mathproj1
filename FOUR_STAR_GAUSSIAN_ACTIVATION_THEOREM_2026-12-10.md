# Four-star to Gaussian-orientation activation theorem

**Date:** 2026-12-10  
**Claim:** M-117  
**Status:** exact cross-model theorem for every hypothetical primitive perfect cuboid with integral body diagonal. It composes the branch-independent four-star valuation decoder M-114 with the six primitive Gaussian body triangles. It is a structural theorem, not a nonexistence result.

## 1. Setup

Let A,B,C be the three edges and D the integral space diagonal of a hypothetical primitive perfect cuboid. Let
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,\quad
D^2=A^2+B^2+C^2.
\]
Use the pairwise-coprime physical atoms
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
The three primitive Gaussian body-triangle integers are
\[
\alpha_A=(G+iA)/q_A,\quad
\alpha_B=(F+iB)/q_B,\quad
\alpha_C=(E+iC)/q_C,
\]
with norms
\[
N(\alpha_A)=(D/q_A)^2,\quad
N(\alpha_B)=(D/q_B)^2,\quad
N(\alpha_C)=(D/q_C)^2.
\]
Write \(H_A=D/q_A,H_B=D/q_B,H_C=D/q_C\).

For an odd prime p dividing \(N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2))\), put
\[
(a,b,c,d)=(v_p(A),v_p(B),v_p(C),v_p(D)).
\]
Call a body Gaussian orientation active at p when p divides \(H_X\). Equivalently, its primitive Gaussian integer \(\alpha_X\) has a nonzero p-part: because \(\alpha_X\) is primitive, if \(p=\pi\bar\pi\) in \(\mathbb Z[i]\), exactly one of \(\pi,\bar\pi\) divides \(\alpha_X\), to exponent \(2v_p(H_X)\).

The four star products \(Q_A,Q_B,Q_C,Q_D\) and their exact valuation decoder are defined in M-114.

## 2. Theorem (M-117): complete activation dictionary

For every odd p dividing \(N_{\rm odd}\), the active subset of
\(\{\alpha_A,\alpha_B,\alpha_C\}\) is exactly as follows.

| Physical valuation support of p | Active body Gaussian orientations |
|---|---|
| singleton A, B, or C | none |
| singleton D | all three: \(\alpha_A,\alpha_B,\alpha_C\) |
| ordinary edge AB, AC, or BC | none |
| diagonal edge AD, with a>d | \(\alpha_B,\alpha_C\) |
| diagonal edge AD, with d>a | \(\alpha_A,\alpha_B,\alpha_C\) |
| diagonal edge BD, with b>d | \(\alpha_A,\alpha_C\) |
| diagonal edge BD, with d>b | all three |
| diagonal edge CD, with c>d | \(\alpha_A,\alpha_B\) |
| diagonal edge CD, with d>c | all three |

The inequalities are strict: a+d, b+d, c+d are odd on the corresponding diagonal-atom supports, so the two endpoint valuations cannot be equal.

Moreover, this active subset is determined by the four integers \(Q_A,Q_B,Q_C,Q_D\) alone, prime by prime. Specifically, M-114 recovers the support type, the supporting edge, the valuation-leading endpoint, and both endpoint valuations from
\[
\big(v_p(Q_A),v_p(Q_B),v_p(Q_C),v_p(Q_D)\big).
\]
For diagonal support XD, the third orientation \(\alpha_X\) is active precisely when D is the valuation-leading endpoint; the other two body orientations are always active. Thus the four-star vector is a sufficient statistic for the support of the three body Gaussian prime-orientation coordinates.

## 3. Pairwise and triple gcd lattice

The activation table is equivalently encoded by exact integer gcd identities. First, each physical atom divides D: for example, q_A divides both A and G, hence q_A^2 divides A^2+G^2=D^2, so q_A divides D. Since q_A,q_B,q_C are pairwise coprime,
[
Q=q_Aq_Bq_Cmid D.
]
Consequently, with (H_A=D/q_A,H_B=D/q_B,H_C=D/q_C),
[
oxed{
gcd(H_A,H_B)=rac{D}{q_Aq_B},quad
gcd(H_A,H_C)=rac{D}{q_Aq_C},quad
gcd(H_B,H_C)=rac{D}{q_Bq_C},
}
	ag{G2}
]
and
[
oxed{gcd(H_A,H_B,H_C)=rac{D}{q_Aq_Bq_C}.}
	ag{G3}
]
For instance, because q_A and q_B are coprime divisors of D, their least common multiple is q_Aq_B, and
(gcd(D/q_A,D/q_B)=D/operatorname{lcm}(q_A,q_B)=D/(q_Aq_B)). The triple identity is the same argument.

Taking products in (G2)–(G3) gives two compact identities:
[
oxed{H_AH_BH_C=D^2,gcd(H_A,H_B,H_C)}
	ag{G4}
]
and
[
oxed{gcd(H_A,H_B)gcd(H_A,H_C)gcd(H_B,H_C)
=D,gcd(H_A,H_B,H_C)^2.}
	ag{G5}
]
These are exact integer identities. In valuation language, at each odd p the total body-Gaussian norm exponent is (3d-v_p(q_Aq_Bq_C)), while the common three-way exponent is (d-v_p(q_Aq_Bq_C)); their difference is (2d). Thus the three body representations contain a forced common square contribution (D^2) in the product of their hypotenuses, with the remaining factor exactly their common gcd.

Thus the three pairwise intersections of the active sets are exactly the prime supports of (D/(q_Aq_B)), (D/(q_Aq_C)), and (D/(q_Bq_C)), and the triple intersection is exactly the prime support of (D/(q_Aq_Bq_C)). In particular, for every odd p dividing N_odd,
[
pmid DquadLongleftrightarrowquad
p	ext{ is active in at least two of }alpha_A,alpha_B,alpha_C.
]
If exactly two are active, the missing representation identifies the corresponding diagonal atom: missing (alpha_A) means q_A support, missing (alpha_B) means q_B support, and missing (alpha_C) means q_C support. If all three are active, p divides the residual common quotient (D/(q_Aq_Bq_C)); the four-star decoder distinguishes singleton-D support from a diagonal atom whose D endpoint leads.

This gcd-lattice formulation is stronger than a bare activation table: it gives exact global integer gcds, not only primewise support. It also shows that the three pairwise intersections and the triple intersection are nested divisors of D with no additional unexplained common content.

## 4. Proof

The support theorem for the six pairwise-coprime physical atoms says that the support of (a,b,c,d) is either a singleton or one physical edge of K4, and
\[
a+b+c+d\equiv1\pmod2.
\]
For each body triangle,
\[
v_p(H_A)=d-v_p(q_A),\quad
v_p(H_B)=d-v_p(q_B),\quad
v_p(H_C)=d-v_p(q_C).
\]

We calculate these valuations by support type.

### Singleton supports

If p divides only A, then D is a p-unit. Since \(D^2=A^2+G^2\), G is a unit; hence \(q_A=\gcd(A,G)\) is a unit. Also \(F^2=A^2+C^2\) and \(E^2=A^2+B^2\) are units, so \(q_B,q_C\) are units. Thus all \(H_X\) are units. The cases singleton B,C are cyclic.

If p divides only D, then A,B,C are units. The equations
\[
D^2=A^2+G^2=B^2+F^2=C^2+E^2
\]
show that G,F,E are units modulo p. Consequently all \(q_A,q_B,q_C\) are units and all three \(H_X\) have valuation d>0.

### Ordinary-edge supports

Suppose, for example, p is supported on AB. Then C,D are units. From
\[
D^2=A^2+G^2,\quad D^2=B^2+F^2,\quad
E^2=A^2+B^2
\]
we get that G,F are units, while E is divisible by p. Since A,B are divisible by p and C is a unit, \(q_A=\gcd(A,G)\), \(q_B=\gcd(B,F)\), and \(q_C=\gcd(C,E)\) are all units. Hence \(H_A,H_B,H_C\) are units. The cases AC and BC follow by cyclic permutation.

### Diagonal-edge supports

Suppose p is supported on AD, so a,d>0 and B,C are units. Then F,E are units, so \(q_B,q_C\) are units and
\[
v_p(H_B)=v_p(H_C)=d.
\]
Also \(G^2=D^2-A^2\). If a>d, then \(v_p(G)=d\), so
\(v_p(q_A)=\min(a,d)=d\), and \(v_p(H_A)=0\). If d>a, then \(v_p(G)=a\), so \(v_p(q_A)=a\), and \(v_p(H_A)=d-a>0\). This gives the two AD rows. The BD and CD rows are identical under permutation of A,B,C.

Finally, M-114 reconstructs the support edge and the two endpoint valuations from the four star valuations. Applying the dictionary just proved therefore recovers the active Gaussian orientation subset from the four star products alone. \(\square\)

## 5. Gaussian exponent consequence

For every active X, primitivity of \(\alpha_X\) gives the standard Gaussian UFD dichotomy
\[
\{v_\pi(\alpha_X),v_{\bar\pi}(\alpha_X)\}
=\{2v_p(H_X),0\}
\]
for either fixed choice \(p=\pi\bar\pi\). For inactive X, both exponents are zero. Thus M-117 determines not only which of the three Gaussian representations can carry a prime above p, but also—using the recovered endpoint valuations and the corresponding q_X-valuation—the exact total Gaussian exponent \(2v_p(H_X)\). It does not determine the conjugate orientation bit \(\pi\) versus \(\bar\pi\).

In particular, on a diagonal support AD, the two always-active body representations are \(\alpha_B,\alpha_C\). Under the additional all-odd rank-two Kummer-T hypotheses of M-35/M-42, their orientation characters determine the signed torsion channel:
\[
\rho_1=-\sigma_B\sigma_C.
\]
The cyclic statements are \(\rho_2=-\sigma_A\sigma_C\) on BD and
\(\rho_3=-\sigma_A\sigma_B\) on CD. M-117 supplies the valuation-theoretic activation side of these character identities; it does not determine either sign.

## 6. Why this is a substantive cross-model theorem

The input coordinate systems observe different information:

- M-114 compresses the six normalized matching-triangle leg valuations into four vertex-star valuations and decodes the physical support atom and endpoint weights.
- The Gaussian system observes the three body-triangle norms \(D/q_A,D/q_B,D/q_C\), together with a conjugate-prime orientation bit for each active representation.
- The torsion/Kummer system observes signed half-angle channels, but only on its stated branch.

M-117 proves that the four-star decoder determines the support mask of the three body Gaussian representations, including the exceptional third representation on a diagonal atom. It is therefore an exact map from the physical K4 valuation code to the active-coordinate pattern in the Gaussian body-triangle system. This is stronger than saying that the same prime divides several triangle hypotenuses: it gives the complete support classification and the exact exponent-bearing coordinates.

## 7. Prior-art boundary and limitations

The Gaussian UFD orientation lemma for one primitive Pythagorean triangle is standard, and the general primitive-triangle decomposition is not claimed as new. Relevant prior art includes Korec's theorem on prime-power and two-prime body diagonals (1992), the common-hypotenuse approach in the 2026 AMRAL programme, Peschmann's master-tuple/E1 and Kummer framework, and the Gaussian-integer treatment of primitive Pythagorean triples by Wongpradit and Sangwisut (2023). The targeted searches included these sources and searches for the exact gcd expressions in (G2)–(G3); I did not locate the combined four-star inverse-decoder / three-body-Gaussian activation dictionary or the displayed pairwise/triple gcd lattice. The gcd identities themselves are elementary consequences of the pairwise-coprime q-atoms dividing D, so the candidate contribution is the exact integration of that lattice with the four-star support decoder—not the isolated gcd calculation. This is a targeted search, not a proof of priority. Sources: [Korec 1992](https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf), [AMRAL common-hypotenuse programme](https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/), [Peschmann 2026](https://arxiv.org/abs/2605.00573), [Wongpradit–Sangwisut 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/).

M-117:
- assumes a hypothetical primitive perfect cuboid with integral body diagonal;
- is unconditional in the odd prime p dividing \(N_{\rm odd}\) and does not require the all-odd Kummer-T branch for its activation dictionary;
- does not give a contradiction, a Selmer obstruction, or an E1 proof;
- does not determine Gaussian conjugate signs;
- does not assert arbitrary local orientation patterns are globally realizable.

## 8. Crosslinks

- FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md — M-114, the four-star inverse decoder.
- COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md — the six Gaussian exponent generator and the signed torsion-orientation identities.
- EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md — exact half-angle valuation magnitudes.
- CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md — physical support versus Kummer and E1 visibility.
- research/DEPENDENCY_MAP.md and research/STATUS.md.
