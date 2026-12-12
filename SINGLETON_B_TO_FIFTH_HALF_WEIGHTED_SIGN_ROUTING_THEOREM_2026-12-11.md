# Inert-prime routing into the fifth-half weighted Kummer pair

**Date:** 2026-12-11  
**Claim:** M-180  
**Status:** exact prime-local signed selector plus a global parity corollary for every hypothetical primitive perfect cuboid. It refines M-111 by assigning each inert prime to exactly one of the two fifth-half weighted factors. It is not an E1 obstruction.

## 1. Setup

Assume a hypothetical primitive perfect cuboid with odd edge \(A\), even edges \(B,C\), face diagonals \(E,F,G\), and body diagonal \(D\). Put
\[
u=\gcd(A,C),\qquad U=A/u,\qquad V=C/u,\qquad W=F/u.
\]
Then \((U,V,W)\) is a primitive Pythagorean triple, so
\[
\gcd(U,V)=1,\qquad W^2=U^2+V^2.
\]
The fifth-half weighted forms are
\[
K_+=VE+UG,\qquad K_-=VE-UG.
\]
M-90 gives the exact product identity
\[
\boxed{K_+K_-=(V^2-U^2)B^2.}
\tag{1}
\]

The physical face equations also give
\[
\boxed{(E+G)(E-G)=E^2-G^2=A^2-C^2=u^2(U^2-V^2).}
\tag{2}
\]

## 2. Signed selector theorem

**Theorem (M-180).** Let \(p\) be an odd prime such that
\[
p\mid U^2-V^2,\qquad p\nmid EG.
\tag{3}
\]
Since \(\gcd(U,V)=1\), there is a unique \(\kappa\in\{+1,-1\}\) with
\[
U\equiv\kappa V\pmod p.
\]
By (2) and \(p\nmid EG\), exactly one of \(E+G,E-G\) is divisible by \(p\). Define \(\sigma\in\{+1,-1\}\) by
\[
E\equiv-\sigma G\pmod p
\quad
\begin{cases}
\sigma=+1 &\Longleftrightarrow p\mid E+G,\\
\sigma=-1 &\Longleftrightarrow p\mid E-G.
\end{cases}
\]
Then exactly one of \(K_+,K_-\) is divisible by \(p\), with selector
\[
\boxed{
\begin{array}{c|cc}
& p\mid E+G\ (\sigma=+1)&p\mid E-G\ (\sigma=-1)\\ \hline
p\mid U-V\ (\kappa=+1)&K_+&K_-\\
p\mid U+V\ (\kappa=-1)&K_-&K_+
\end{array}}
\tag{4}
\]
The selected factor carries the full p-adic valuation in (1):
\[
\boxed{
v_p(K_{\rm sel})=2v_p(B)+v_p(U^2-V^2).
}
\tag{5}
\]
In particular,
\[
\boxed{
v_p(K_{\rm sel})\equiv
v_p(E+G)+v_p(E-G)\pmod2.
}
\tag{6}
\]

**Proof.** The coprimality of \(U,V\) and \(p\mid U^2-V^2\) imply \(p\nmid UV\), so \(\kappa\) is well-defined. Equation (2), together with \(p\nmid EG\), shows that exactly one of \(E+G,E-G\) is divisible by \(p\), so \(\sigma\) is well-defined. Reducing the weighted forms modulo \(p\),
\[
\begin{aligned}
K_+&=VE+UG\equiv V(E+\kappa G)
\equiv V(\kappa-\sigma)G,\\
K_-&=VE-UG\equiv V(E-\kappa G)
\equiv -V(\sigma+\kappa)G.
\end{aligned}
\]
Since \(V,G\) are p-units, \(K_+\) is divisible exactly when \(\kappa=\sigma\), and \(K_-\) exactly when \(\kappa=-\sigma\). Thus exactly one factor is divisible, as in (4). Taking valuations in (1) gives (5). Finally (2) gives
\[
v_p(E+G)+v_p(E-G)=2v_p(u)+v_p(U^2-V^2),
\]
whose parity is \(v_p(U^2-V^2)\); combining with (5) proves (6). \(\square\)

## 3. Every \(7\bmod8\) exceptional prime is covered

**Corollary.** For a primitive cuboid, if \(p\equiv7\pmod8\) and \(p\mid U^2-V^2\), then \(p\nmid EG\). Hence M-180 applies to *every* \(7\bmod8\) prime in M-111's exceptional factor, not merely to the singleton-B subcase.

**Proof.** We have \(p\nmid UV\) because \(\gcd(U,V)=1\). Suppose \(p\mid E\). From \(E^2=A^2+B^2\), if \(p\mid B\) then \(p\mid A\). Since \(p\nmid U\), \(p\mid A=uU\) implies \(p\mid u\), hence \(p\mid C=uV\); this would make \(p\) divide all three edges \(A,B,C\), contradicting primitiveness. Thus \(p\nmid B\). If \(p\mid A\), the same argument gives \(p\mid C\), and then \(E^2\equiv B^2\not\equiv0\pmod p\), a contradiction. So \(A,B\) are p-units and \(A^2\equiv-B^2\pmod p\), which would make \(-1\) a quadratic residue. This is impossible for \(p\equiv3\pmod4\). Thus \(p\nmid E\). The argument for \(G\) is identical with \(C\) in place of \(A\). \(\square\)

## 4. Global inert-prime parity, now assigned to individual factors

M-111 proves
\[
\sum_{p\equiv7\ (8)}v_p(U^2-V^2)
\equiv \mathbf 1_{\{C>A\}}\pmod2.
\]
By the corollary, every prime in this sum has a unique selected factor \(K_{\rm sel(p)}\). Equation (5) therefore gives the sharpened global statement
\[
\boxed{
\sum_{p\equiv7\ (8)}v_p(K_{\rm sel(p)})
\equiv \mathbf 1_{\{C>A\}}\pmod2.
}
\tag{7}
\]
The \(2v_p(B)\) terms vanish modulo 2. Thus:

- If \(C>A\), at least one \(p\equiv7\pmod8\) divides its selected weighted factor \(K_+\) or \(K_-\) to odd exponent.
- If \(C<A\), the total selected inert-prime exponent is even.
- At each such prime, (4) specifies which of \(K_+\) and \(K_-\) receives the valuation.

Every \(p\equiv7\pmod8\) here is inert in \(\mathbb Q(i)\) and split in \(\mathbb Q(\sqrt2)\). This is the same exceptional channel isolated by M-90/M-111, now resolved prime by prime into the two signed weighted factors.

## 5. Relation to M-179's exceptional \([E+G]\) coordinate

If, in addition, \(p\mid B\), then \(p\nmid u\): otherwise p would divide \(A,B,C\). Also
\[
D^2=A^2+B^2+C^2\equiv2A^2\not\equiv0\pmod p,
\]
so \(p\nmid D\). Thus such a \(7\bmod8\) prime is in M-179's singleton-B stratum.

On the \(\sigma=+1\) branch, M-179's
\[
\eta_B(p)=v_p(E+G)\pmod2
\]
is exactly the parity of the selected weighted factor: \(K_+\) if \(U\equiv V\), and \(K_-\) if \(U\equiv-V\). On the complementary \(\sigma=-1\) branch, \(\eta_B(p)=0\), but \(K_{\rm sel}\) can still have odd valuation through \(E-G\). This is why the fifth-half pair records the full signed sum/difference parity while M-179's six-sum graph sees only \(E+G\).

The p=7 local controls in the companion singleton-B audit realize both first-column selectors: \(A\equiv C\) routes to \(K_+\), while \(A\equiv-C\) routes to \(K_-\). They are p-adic data, not global integer cuboids.

## 6. What this adds—and what remains open

M-180 strengthens M-111: the global inert-prime parity is not merely the parity of the product \(K_+K_-\); every contributing inert prime is assigned to exactly one weighted factor by the two signs \(\kappa,\sigma\). It also sharpens M-179 by showing how the singleton-B \(E+G\) character sits inside the complete \(E\pm G\) weighted channel.

This still does **not** produce a contradiction with E1. The selected \(K_\pm\) are weighted Kummer inputs, not the E1 Brahmagupta roots \(r_+,r_-\). M-91 also shows that the fifth elliptic Kummer vector is an affine function of the four earlier quotient vectors, so the fifth factor adds no independent Kummer rank. M-182 subsequently closes the valuation-parity crosswalk: the M-180 selector is exactly the local affine prediction of M-91 for the fifth Kummer vector. M-181 supplies a separate local residue condition on the E1 roots at these same primes. The missing step is now at unit level: relate the p-adic unit part of the selected K± to the E1 root-residue character, or find a global reciprocity law forcing a contradiction.

No E1 proof, perfect-cuboid construction, or nonexistence theorem is claimed.

## 7. Dependencies

- M-90: fifth elliptic half and weighted identities \((VE\pm UG)(VE\mp UG)=(V^2-U^2)B^2\).
- M-91: affine gluing of the fifth Kummer vector to the four earlier quotient vectors.
- M-111: aggregate \(7\bmod8\) parity of \(V^2-U^2\), equal to \(\mathbf 1_{\{C>A\}}\).
- M-179: universal five-atom squareclasses and the singleton-B exceptional \([E+G]\) coordinate.
- SINGLETON_B_CORRELATED_HALVES_GLOBAL_CHARACTER_AUDIT_2026-12-11.md: four-quotient detection of \(\eta_B\), without global exclusion.
