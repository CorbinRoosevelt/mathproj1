# M-90/M-111 × M-133: the fifth-half inert channel misses the face-overlap core

**Date:** 2026-12-11  
**Type:** cross-theorem scan result; exact hand-proved support separation, no new M-claim.  
**Scope:** every hypothetical primitive positive perfect cuboid with integral face and body diagonals, using the standard odd-edge normalization \(A\) and even edges \(B,C\).

## 1. The pattern and the question

A scan across the early genus-five/Kummer family (M-88–M-103, especially M-90/M-92/M-111) and the later normalized face-diagonal gcd family (M-124/M-126/M-133) reveals two prime channels attached to different constructions:

- M-90's fifth elliptic half has the exceptional weighted pair
  \[
  K_{UV}^{+}=VE+UG,\qquad K_{UV}^{-}=VE-UG,
  \]
  with
  \[
  K_{UV}^{+}K_{UV}^{-}=(V^2-U^2)B^2,\qquad
  U=A/u,\quad V=C/u.
  \]
- M-111 proves that the total exponent of primes \(p\equiv7\pmod8\) in \(|V^2-U^2|\) is odd exactly when \(C>A\). These primes are inert in \(\mathbb Q(i)\).
- M-133 proves that every prime dividing any pairwise overlap of the normalized face hypotenuses is \(1\pmod8\). In M-124 notation,
  \[
  R_{\rm face}=r_{EF}r_{EG}r_{FG},\qquad
  r_{EF}=\gcd(x_E,x_F),\quad
  r_{EG}=\gcd(x_E,x_G),\quad
  r_{FG}=\gcd(x_F,x_G).
  \]

This suggests the question:

> **Can the forced inert \(7\pmod8\) part of the fifth-half exceptional pair be absorbed into the pairwise face-diagonal overlap core \(R_{\rm face}\), or are these two prime channels necessarily disjoint?**

## 2. Exact answer: they are disjoint

Define the \(7\pmod8\) squarefree support
\[
\mathcal I_7=\prod_{p\equiv7\ (8)}p^{\,v_p(V^2-U^2)\bmod2}.
\]
Then
\[
\boxed{\gcd(\mathcal I_7,R_{\rm face})=1.}
\tag{1}
\]
Equivalently, no prime that contributes to the inert \(7\pmod8\) squareclass of the exceptional fifth-half factor can divide any of \(r_{EF},r_{EG},r_{FG}\).

Moreover, since \(B^2\) is a square,
\[
v_p(K_{UV}^{+})+v_p(K_{UV}^{-})
\equiv v_p(V^2-U^2)\pmod2.
\]
Summing over \(p\equiv7\pmod8\) and applying M-111 gives
\[
\boxed{
\sum_{p\equiv7\ (8)}
\big(v_p(K_{UV}^{+})+v_p(K_{UV}^{-})\big)
\equiv \mathbf 1_{C>A}\pmod2.
}
\tag{2}
\]
Thus when \(C>A\), the exceptional fifth-half pair has a nontrivial inert-Gaussian squareclass component, and that component is supported entirely outside the pairwise face-overlap core.

### Proof

By M-133, every prime divisor of \(R_{\rm face}\) is \(1\pmod8\). Every prime contributing to \(\mathcal I_7\) is \(7\pmod8\). The residue classes are disjoint, proving (1).

For (2), take valuations in M-90's product identity. The \(B^2\) term contributes an even valuation at every prime. M-111 identifies the parity of the sum of the remaining valuations over \(p\equiv7\pmod8\) with \(\mathbf 1_{C>A}\). This proves (2). \(\square\)

A slightly broader consequence is that every common prime divisor of \(K_{UV}^{+}K_{UV}^{-}\) and \(R_{\rm face}\) is \(1\pmod8\): a prime dividing the product and \(R_{\rm face}\) must divide \(V^2-U^2\) or \(B\), and the latter possibility is not excluded by this statement; however, the *inert \(7\pmod8\) part* is excluded unconditionally. No stronger coprimality with the full exceptional pair is asserted.

## 3. Why this is a useful cross-network distinction

The result does not say the inert primes are absent from each individual normalized face hypotenuse \(x_E,x_F,x_G\). It says they cannot be common divisors of two of them, hence cannot be carried by the pairwise overlap factors or by the pairwise-overlap Smith core.

This separates two pieces of the five-factor descent data:

1. the \(7\pmod8\) part is an orientation-sensitive, inert-\(\mathbb Q(i)\) contribution from the exceptional fifth-half pair;
2. the M-133 overlap core is entirely \(1\pmod8\), hence split in \(\mathbb Q(i)\) and eligible for Gaussian split-prime orientation data.

The split \(1\pmod8\) part of \(V^2-U^2\) may still meet the overlap core. The present argument does not determine that intersection, nor does it force the inert part to divide \(N=\operatorname{sf}(ABCD/2)\), a physical gcd atom, or any specified individual \(x\)-coordinate.

## 4. Literature search and answer

The literature question was whether a published perfect-cuboid result already couples the orientation-sensitive \(7\pmod8\) factor of the fifth elliptic-half weighted pair to common prime divisors of two normalized face diagonals.

The targeted search did **not** locate such a cross-network statement. The inspected sources cover adjacent ingredients:
- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), proves that prime factors of the space diagonal are \(1\pmod4\), not the fifth-half/face-overlap separation: https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Plick, *A New Constraint on Perfect Cuboids* (2017), gives divisibility constraints on the seven segment lengths, not this normalized overlap core: https://math.colgate.edu/~integers/r3/r3.pdf
- Korec, *Lower Bounds for Perfect Rational Cuboids* (1992), studies body-diagonal prime restrictions and common hypotenuse configurations: https://dml.cz/handle/10338.dmlcz/132903
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), develops Gaussian-integer parametrization: https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026), develops the master-hit/Gaussian and genus-one-fiber framework, but the searched material does not state this face-overlap comparison: https://arxiv.org/abs/2605.00573

The external literature therefore supplies context, not the answer. The answer is the elementary residue-class intersection of M-111 and M-133. This is a repository-derived cross-theorem corollary; it is not claimed as an independently novel theorem in the literature.

## 5. False positives, limits, and next question

- **Real pattern:** the inert \(7\pmod8\) component forced by \(C>A\) cannot lie in the pairwise normalized-face-diagonal overlap core.
- **False stronger inference:** it does not follow that the entire exceptional factor \(V^2-U^2\) is coprime to \(R_{\rm face}\); its \(1\pmod8\) factors may overlap.
- **No Gaussian contradiction:** inert primes cannot be assigned a split \(\pi/\bar\pi\) orientation, but M-90/M-111 already isolate that as a separate channel. Disjointness from \(R_{\rm face}\) is not an obstruction by itself.
- **No global conclusion:** no E1 proof, Selmer obstruction, perfect-cuboid construction, or nonexistence theorem follows.

The next precise question is whether the \(1\pmod8\) part of \(V^2-U^2\) has a forced intersection or forced coprimality with \(R_{\rm face}\), and whether that split part is detected by the M-126/M-127 Smith residual coordinates. The current theorems do not answer this.

**Disposition:** record as an exact cross-theorem support-separation note; do not assign a new M-number.
