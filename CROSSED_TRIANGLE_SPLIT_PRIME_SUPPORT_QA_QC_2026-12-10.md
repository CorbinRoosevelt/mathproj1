# Crossed triangle gluing forces split-prime support on q_A and q_C

**Date:** 2026-12-10  
**Claim:** M-43  
**Status:** hand proof from M-40's exact side-gluing equations. This is a global necessary condition on the physical gcd atoms of any perfect cuboid. It is not a contradiction and does not constrain the sign of the q_A torsion character by itself.

## 1. The crossed hypotenuse equations

Use M-40's three primitive Pythagorean triangles and their pairwise-coprime physical gcd atoms:
\[
(B/e,C/e,G/e),\quad (E/q_C,C/q_C,D/q_C),\quad
(A/q_A,G/q_A,D/q_A).
\]
Write their Euclid parameters as
\[
C/q_C=2rs,\quad D/q_C=r^2+s^2,
\]
\[
G/q_A=2RS,\quad D/q_A=R^2+S^2,
\]
where \(\gcd(r,s)=\gcd(R,S)=1\), and each pair has opposite parity.

Since \(q_A,q_C\) are coprime and
\[
D=q_C(r^2+s^2)=q_A(R^2+S^2),
\]
we obtain the crossed divisibilities
\[
\boxed{q_A\mid r^2+s^2,\qquad q_C\mid R^2+S^2.}
\]
These follow directly from the shared space diagonal and pairwise coprimality of the physical gcd atoms.

## 2. Split-prime theorem

**Theorem.** Every odd prime divisor of \(q_A\) or \(q_C\) is congruent to \(1\pmod4\).

**Proof.** Let \(p\mid q_A\). Then \(p\mid r^2+s^2\). Because \(\gcd(r,s)=1\), \(p\) cannot divide both \(r\) and \(s\). If \(p\mid r\), the sum-of-squares congruence forces \(p\mid s\), a contradiction; hence \(s\) is invertible modulo \(p\). Thus
\[
(r/s)^2\equiv-1\pmod p.
\]
For odd prime \(p\), \(-1\) is a quadratic residue exactly when \(p\equiv1\pmod4\). The \(q_C\) case is identical using \(p\mid R^2+S^2\). \(\square\)

Equivalently, every odd prime in either body-diagonal gcd atom splits in \(\mathbb Z[i]\). In particular, no prime \(p\equiv3\pmod4\) can occur in \(q_A\) or \(q_C\).

## 3. The local Gaussian orientation is explicit

For \(p\mid q_A\), the primitive E,C,D triangle gives
\[
\frac{E}{C}
=\frac{r^2-s^2}{2rs}
\equiv-\frac{s}{r}
\equiv\frac{r}{s}\pmod p,
\]
because \(r^2\equiv-s^2\pmod p\). Hence
\[
\boxed{(E/C)^2\equiv-1\pmod p,\qquad E/C\equiv r/s\pmod p.}
\]
The other body triangle yields, for \(p\mid q_C\),
\[
\boxed{(A/G)^2\equiv-1\pmod p,\qquad A/G\equiv R/S\pmod p}
\]
with the displayed convention following from \(A/q_A=R^2-S^2\), \(G/q_A=2RS\), and \(R^2+S^2\equiv0\pmod p\).

For \(p\mid q_A\), the face triangle also gives
\[
(B/C)^2\equiv-1\pmod p
\]
because \(p\mid G\) and \(B^2+C^2=G^2\). Therefore \(E/C\) and \(B/C\) are roots of the same polynomial \(X^2+1\), so
\[
\boxed{E/B\equiv\pm1\pmod p.}
\]
The sign \(\epsilon_{EB}\) records whether the two primitive triangles choose the same or opposite root of \(-1\) after their common side \(C\) is identified. Likewise \(F/C\equiv\pm1\) follows from \(F^2=A^2+C^2\) and \(p\mid A\). M-35/M-42 give
\[
\rho_1=(E/B)(F/C),
\]
so the torsion sign is the product of two orientation comparisons among the linked cuboid triangles.

This is the bridge: the split prime supplies two local roots; triangle gluing supplies their relative orientations; the product of those orientations is the q_A torsion character and, by M-41/M-42, the choice of Peschmann's Gaussian gcd channel.

## 4. Relation to the six-atom and exceptional-prime results

The six physical gcd atoms are \((u,v,e,q_A,q_B,q_C)\). M-22 reconstructs their parity vector from six incidence observations. M-43 adds a global arithmetic filter on two coordinates:
\[
p\mid q_A\ \text{or}\ p\mid q_C
\quad\Longrightarrow\quad p\equiv1\pmod4.
\]
The result is consistent with the one-hot 5-adic theorem: the exceptional prime 5 is split in \(\mathbb Z[i]\), so its unique physical atom may be \(q_A\) or \(q_C\) without violating the split condition. The theorem does not determine which atom contains 5 and does not select the sign of \(\rho_1\).

The face atom \(e\) behaves differently. M-40 gives
\[
2rs=e k,\qquad 2RS=e\ell.
\]
Since \(e\) is odd, every odd \(p\mid e\) divides one of \(r,s\) and one of \(R,S\). This is a crossed parameter-coordinate incidence, not a sum-of-two-squares condition; no \(p\equiv1\pmod4\) conclusion for \(e\) follows from this argument. Keeping this distinction prevents an unjustified extension of the split-prime theorem to all six atoms.

## 5. What this does and does not solve

M-43 gives a global necessary restriction on hypothetical cuboids: the two body-diagonal gcd atoms are supported only on primes split in the Gaussian integers. It also makes the Gaussian orientation in M-42 concrete as a root of \(-1\) read from the primitive triangle parameters.

It does not prove that either q_A sign is impossible. The two signs in M-38 remain compatible with p=5, and the local involution in M-36/M-37 still demonstrates that valuation magnitudes and unweighted half-Kummer parity data do not decide the sign. A global sign obstruction would have to use more than the split condition: it must exploit simultaneous integral side-gluing, the exact signed master-gcd channel, and the E1 square condition.

No absolute novelty or priority claim is made. The split-prime implication is elementary once M-40's crossed divisibilities are written down; the repository-level connection is its explicit placement in the six-atom / torsion-sign / Gaussian-channel framework.

## 6. Crosslinks

- THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md — M-40 crossed side-gluing equations.
- NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md — M-39 nested Gaussian squares.
- TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md — M-35 orientation character.
- QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md — M-38 opposite signs on positive integer Master-Hits.
- GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md — M-41 exact Gaussian gcd channels.
- GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md — M-42 missing signed coordinate.
- MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md — M-22 six-atom reconstruction.
- E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md — unique 5-adic atom support.


## M-44 E1 square-side completion

M-43's split-prime support is compatible with M-44's exact E1 decomposition: q_A primes split in Z[i] and the torsion/Gaussian sign assigns their square-extracted gcd channel to R or L; q_Bq_C is the exact common content of those two factors. The full coprime square criterion is in BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md.


## M-48 cross-program crosslink: q_B in the E1 common layer

The earlier CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md already proves the q_B split-prime case. M-48 restates it in master coordinates as part of the E1 common-content analysis: if p|q_B=(B,F), pairwise coprimality gives p∤A C, and F²=A²+C² implies (A/C)²≡−1 mod p. Equivalently, q_B=gcd(W₂,V₁) and p|W₂=m²+n². Thus every odd prime in all three diagonal atoms q_A,q_B,q_C is 1 mod 4. The distinction remains that q_A primes occupy one of G_±, whereas q_B/q_C primes are common-content primes dividing neither G_+ nor G_-. See SUPPORT_STRATIFIED_E1_COMMON_CONTENT_AND_SIGNED_CHANNELS_2026-12-10.md.
