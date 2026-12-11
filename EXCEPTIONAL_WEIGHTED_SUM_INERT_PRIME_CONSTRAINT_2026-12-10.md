# The inert-prime obstruction in the exceptional fifth-half Kummer channel

**Date:** 2026-12-10  
**Claim:** M-96  
**Status:** exact global necessary condition for every hypothetical primitive perfect cuboid with integral body diagonal. The underlying congruence is the elementary primitive-Pythagorean-triple restriction; the repository-level synthesis identifies its forced inert-prime component inside the fifth genus-five elliptic-half channel. This is not a nonexistence theorem.

## 1. Statement

Let \(A,B,C\) be the three edges of a hypothetical primitive perfect cuboid, with \(A\) odd and \(B,C\) even. Put
\[
u=\gcd(A,C),\qquad v=\gcd(A,B),\qquad e=\gcd(B,C).
\]
The three normalized face triangles are
\[
(A/u,C/u,F/u),\quad (A/v,B/v,E/v),\quad (B/e,C/e,G/e),
\]
where \(F^2=A^2+C^2\), \(E^2=A^2+B^2\), and \(G^2=B^2+C^2\).

For each face, let \(O\) and \(T\) denote its odd and even normalized legs, respectively, and define the signed leg-difference
\[
\Delta=O^2-T^2.
\]
Then:

**Three-face splitting theorem.** For each of the three normalized face triangles:
1. \(\Delta\equiv1\pmod 8\);
2. every odd prime divisor \(p\mid\Delta\) satisfies \(p\equiv1\) or \(7\pmod8\);
3. the parity of the total exponent of primes \(p\equiv7\pmod8\) in \(|\Delta|\) is exactly \(1_{\{O<T\}}\).

Equivalently, the parity of the \(7\bmod8\) part of \(\Delta\) records the orientation of the two legs: it is odd exactly when the even leg is longer than the odd leg.

There is a sharper signed statement for the A-C face. In the standard master coordinates used by the genus-five crosswalk,
\[
U=A/u,\qquad V=C/u,\qquad W=F/u,
\]
so \(U\) is odd, \(V\) is even (indeed divisible by \(4\)), and \(W^2=U^2+V^2\). The exceptional fifth-half parameter is
\[
V^2-U^2=-\Delta_{AC}\equiv7\pmod8.
\]
Consequently
\[
\boxed{\sum_{p\equiv7\ (8)}v_p(V^2-U^2)\equiv1_{\{C>A\}}\pmod2.}
\]
If \(C>A\), at least one prime \(p\equiv7\pmod8\) divides \(V^2-U^2\) to odd exponent; if \(C<A\), the total such exponent is even.

## 2. Proof of the three-face theorem

Each normalized face triangle is a primitive integer Pythagorean triple. Its legs have opposite parity, and its even leg is divisible by \(4\). Hence its odd leg \(O\) satisfies \(O^2\equiv1\pmod8\), while \(T^2\equiv0\pmod8\). Therefore
\[
\Delta=O^2-T^2\equiv1\pmod8.
\]

Now let \(p\) be an odd prime dividing \(\Delta\). Since the normalized legs are coprime, \(p\) divides neither \(O\) nor \(T\): if it divided one, the congruence \(O^2\equiv T^2\pmod p\) would force it to divide the other. The hypotenuse \(H\) obeys
\[
H^2=O^2+T^2\equiv2O^2\pmod p.
\]
Thus \(2\) is a nonzero quadratic residue modulo \(p\), so the standard supplementary-law criterion gives
\[
p\equiv\pm1\pmod8.
\]
This proves item 2.

Factor \(|\Delta|\) into primes. Every prime is \(1\) or \(7\bmod8\). If \(O>T\), then \(|\Delta|=\Delta\equiv1\bmod8\), so the total exponent of the \(7\bmod8\) primes is even. If \(O<T\), then \(|\Delta|=-\Delta\equiv7\bmod8\), so that total exponent is odd. This proves item 3.

For the A-C face, \(U=A/u\) is odd and \(V=C/u\) is even, so the signed exceptional factor \(V^2-U^2\) is congruent to \(7\bmod8\). Its absolute value is congruent to \(7\bmod8\) exactly when \(V>U\), i.e. \(C>A\), and is congruent to \(1\bmod8\) when \(C<A\). Therefore
\[
\sum_{p\equiv7\ (8)}v_p(V^2-U^2)\equiv 1_{\{C>A\}}\pmod2.
\]
The inert-prime component is forced to be nontrivial precisely in the orientation \(C>A\); it is even (possibly zero) when \(C<A\). \(\square\)

## 3. The new connection to the fifth elliptic half

The fifth elliptic quotient note M-90 defines
\[
K_{UV}=VE+UG,\qquad K_{UV}^{-}=VE-UG
\]
and proves the exact identity
\[
\boxed{K_{UV}K_{UV}^{-}=(V^2-U^2)B^2.}
\]
Since \(B^2\) contributes even valuation at every prime,
\[
v_p(K_{UV})+v_p(K_{UV}^{-})
\equiv v_p(V^2-U^2)\pmod2.
\]
Combining this with §1 gives the following **inert-prime channel constraint**:
\[
\boxed{\sum_{p\equiv7\ (8)}
\big(v_p(K_{UV})+v_p(K_{UV}^{-})\big)\equiv1_{\{C>A\}}\pmod2.}
\]
In particular, if \(C>A\), at least one \(p\equiv7\pmod8\) occurs to odd total exponent in the exceptional weighted-sum pair \(K_{UV},K_{UV}^{-}\). If \(C<A\), the total inert-prime exponent is even and need not be nonzero.

Every prime in this parity channel splits in \(\mathbb Q(\sqrt2)\) and is inert in \(\mathbb Q(i)\). Therefore, when \(C>A\), the exceptional fifth-half pair has a nontrivial inert-Gaussian squareclass component and cannot be represented solely by the split-prime \(\pi/\bar\pi\) orientation data of the six-Gaussian generator. When \(C<A\), the inert component has even parity and may be trivial. This orientation-sensitive local channel must be retained in a future simultaneous five-factor/Gaussian descent.

The other two weighted products in M-90,
\[
(WE+UD)(WE-UD)=V^2B^2,\qquad
(WG+VD)(WG-VD)=U^2B^2,
\]
are squares. Thus the A-C exceptional pair is the only one of the three weighted pairs whose inert-prime parity can be odd; its parity is exactly the indicator of \(C>A\).

## 4. Why this is stronger than merely listing allowed residue classes

M-90 already observes that any odd prime dividing \(V^2-U^2\) is \(1\) or \(7\bmod8\). The additional global information here is the parity forced by the *specific* cuboid orientation \(U\) odd, \(V\) even:
- the \(7\bmod8\) valuation total is exactly the indicator of the physical orientation \(C>A\);
- the inert-prime squareclass component is forced to be nontrivial when \(C>A\), while it is even when \(C<A\);
- the other two weighted pairs have square product and cannot supply this odd inert component.

This is not a claim that the prime divides \(N=\operatorname{sf}(ABCD/2)\), nor that it lies in one of the six physical gcd atoms. It is a restriction on the exceptional weighted Kummer input itself. Do not identify this prime with an \(N\)-prime or a physical atom without an additional divisibility theorem.

## 5. Scope and limitations

- The theorem applies to the three primitive face triangles of every hypothetical primitive perfect cuboid; it does not require a rank-two Kummer branch.
- The fifth-half interpretation uses the standard master/genus-five coordinate identification and M-90's exact weighted-sum identities.
- The congruence and splitting facts are elementary consequences of primitive Pythagorean triples and quadratic reciprocity; no external novelty or priority claim is made for them.
- The repository-specific contribution is the exact localization of the orientation-sensitive inert \(7\bmod8\) parity in the unique exceptional weighted pair of the fifth elliptic half.
- This gives no contradiction and does not show the inert prime is a divisor of \(N\), \(B\), or a particular gcd atom.
- It does not resolve the full-five descent, its isogeny gluing, or any global Selmer condition.

## 6. Crosslinks

- \`GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md\` — M-90, the fifth elliptic half and the three weighted sum/difference identities.
- \`GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md\` — identifies \(U=A/u\), \(V=C/u\), and the B-star physical triangles.
- \`COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md\` — split-Gaussian orientation channel; the orientation-sensitive \(7\bmod8\) prime parity is inert in \(\mathbb Q(i)\).
- \`FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md\` — the fifth-factor affine Kummer relation and common-twist kernel.
- \`LITERATURE_CROSSLINK_GAUSSIAN_PYTHAGOREAN_GROUPS_2026-12-10.md\` — prior-art context for Gaussian/Pythagorean prime channels.
- \`exceptional_weighted_sum_inert_prime_audit.py\` — exact bounded regression of the primitive-triple residue and valuation-parity assertions.

- `THREE_FACE_INERT_PRIME_PARITY_LAW_2026-12-10.md` — M-97 multiplies all three facewise parity identities into the Vandermonde/2-adic global parity law.
