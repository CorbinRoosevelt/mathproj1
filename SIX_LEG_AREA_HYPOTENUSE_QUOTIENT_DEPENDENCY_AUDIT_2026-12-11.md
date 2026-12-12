# Six-leg / area / hypotenuse quotient dependency audit

**Date:** 2026-12-11  
**Status:** exact hand-proved cross-era dependency and endpoint-parity decoder. This is a redundancy/consistency audit, not a new independent obstruction or a new M-theorem.

## 1. Cross-era scan and question

The scan covered the archived original M-01–M-54 component layer, the consolidated M-75–M-81 families, and the current main-branch claims through M-175. The useful early/late junction is:

- **M-83:** the six normalized matching-leg valuations form the star of the unique valuation-leading physical vertex; on a two-vertex atom with endpoint valuations \(r,s\), the three positive leg valuations are \(r+s,|r-s|,|r-s|\).
- **M-139:** the nine primitive face/body/matching hypotenuses have product \((DZ)^3\), with \(\gcd(D,Z)=1\).
- **M-142:** the nine primitive triangle areas have product \(2DEFGW^2\).
- **M-167:** gives the physical-support valuation profile of that nine-area product.
- **M-172:** combines the area and hypotenuse products into the eighteen-object product.
- **M-173:** the six-leg/eighteen-object quotient has squareclass \([NP]\), and on every odd \(p\mid N_{\rm odd}\) its valuation parity is the parity of the largest physical endpoint valuation.
- **M-175:** the six-leg/nine-area quotient has squareclass \([NPDZ]\), and its local parity distinguishes edge-leading from D-leading diagonal atoms.

This suggests a precise question:

> **Question.** Are M-173's leader-parity character and the nine-hypotenuse product's D-valuation character independent of M-175's diagonal-orientation character, or is the latter exactly determined by the former two? If they are dependent, do the two independent bits recover the labelled endpoint valuation parities on a diagonal atom?

**Answer:** they are exactly dependent, and the two bits do recover both labelled endpoint parities. M-175's local orientation bit is the sum of M-173's leader bit and the D-hypotenuse bit.

## 2. Exact global dependency

Let
\[
L_6=\prod_{\text{six normalized matching legs}}L,\qquad
\Pi_A=\prod_{\text{nine primitive triangle areas}}U,
\]
\[
\Pi_H=\prod_{\text{nine primitive triangle hypotenuses}}K,\qquad
\Pi_{18}=\Pi_A\Pi_H.
\]
Also put \(P=uveq_Aq_Bq_C\), \(Z=EFG/P\), and \(N=\operatorname{sf}(ABCD/2)\).

M-173 gives
\[
\left[\frac{L_6}{\Pi_{18}}\right]=[NP].
\tag{1}
\]
M-139 gives the exact integer product
\[
\Pi_H=(DZ)^3,
\]
so
\[
[\Pi_H]=[DZ].
\tag{2}
\]
Since \(\Pi_{18}=\Pi_A\Pi_H\), division of (1) by (2) gives
\[
\boxed{
\left[\frac{L_6}{\Pi_A}\right]
=\left[\frac{L_6}{\Pi_{18}}\right][\Pi_H]
=[NPDZ].
}
\tag{3}
\]
This is exactly M-175's global squareclass.

**Dependency finding.** At the global squareclass level, M-175 is not independent of M-173 and M-139. It is forced by them. Its direct M-83/M-142/M-167 derivation is a useful independent verification of the same identity, but not a third independent arithmetic restriction.

## 3. Primewise two-bit decoder on physical support

Fix an odd prime \(p\mid N_{\rm odd}\). Write
\[
(a,b,c,d)=(v_p(A),v_p(B),v_p(C),v_p(D)),\qquad
\lambda=\max(a,b,c,d).
\]
Set \(d=0\) when \(p\nmid D\). M-173 says
\[
\ell_p:=v_p(L_6/\Pi_{18})\equiv\lambda\pmod2.
\tag{4}
\]
By M-139, M-163, and \(\Pi_H=(DZ)^3\), the hypotenuse-network bit is
\[
h_p:=v_p(\Pi_H)\equiv d\pmod2.
\tag{5}
\]
Taking the quotient relation (3), or simply using
\(L_6/\Pi_A=(L_6/\Pi_{18})\Pi_H\), yields
\[
\omega_p:=v_p(L_6/\Pi_A)
\equiv \ell_p+h_p
\equiv\lambda+d\pmod2.
\tag{6}
\]
Thus the two quotient observations \((\ell_p,\omega_p)\), with the physical support type known, encode the following:

| Physical support | \(\ell_p\) | \(h_p\) | \(\omega_p=\ell_p+h_p\) |
|---|---:|---:|---:|
| singleton edge \(X\) | 1 | 0 | 1 |
| singleton \(D\) | 1 | 1 | 0 |
| ordinary edge \(XY\) | \(\max(r,s)\bmod2\) | 0 | \(\max(r,s)\bmod2\) |
| diagonal \(XD\), \(x>d\) | \(x\bmod2\) | \(d\bmod2\) | 1 |
| diagonal \(XD\), \(d>x\) | \(d\bmod2\) | \(d\bmod2\) | 0 |

Here \(x=v_p(X)\), and the physical support parity theorem gives \(x+d\) odd on a diagonal atom. Consequently:

- \(\omega_p=1\) exactly on the edge-leading orientation \(x>d\);
- \(\omega_p=0\) exactly on the D-leading orientation \(d>x\);
- \(\ell_p\) is the parity of the larger endpoint valuation.

For a diagonal atom, these two bits recover the **labelled** endpoint parities:
\[
\boxed{d\equiv\ell_p+\omega_p\pmod2,\qquad
x\equiv1+\ell_p+\omega_p\pmod2.}
\tag{7}
\]
Equivalently, if \(\omega_p=1\), then \(x\equiv\ell_p\) and \(d\equiv1-\ell_p\); if \(\omega_p=0\), then \(d\equiv\ell_p\) and \(x\equiv1-\ell_p\).

This fills a small interpretive gap in M-173: its leader bit alone does not label the leader, but the second quotient supplies exactly the missing D-versus-edge orientation. M-83's weighted star still gives the stronger exact valuation data and the physical vertex label; the quotient pair is a compressed global-product fingerprint.

## 4. Outside \(N_{\rm odd}\): what the difference measures

The exact global relation also controls primes outside the odd physical squarefree support. From (3) and (1),
\[
\left[\frac{(L_6/\Pi_A)}{(L_6/\Pi_{18})}\right]=[DZ].
\tag{8}
\]
For \(p\nmid N_{\rm odd}\), one has \(p\nmid D\), since \(D\) is odd and every prime of \(D\) divides \(N_{\rm odd}\). Thus the difference of the two quotient parities is
\[
\omega_p-\ell_p\equiv v_p(Z)\pmod2.
\tag{9}
\]
For example, at a balanced ordinary-edge prime \(p\mid v,x_E\), with
\(c=v_p(v)\) and \(\alpha=v_p(x_E)\), M-173 has parity \(c\), while M-175 has parity \(c+\alpha\); their difference is exactly \(\alpha\). This agrees with the balanced-prime calculation in M-175 and shows that the quotient comparison isolates the normalized matching-square-root factor \(Z\) off the physical support.

## 5. Literature check and novelty boundary

A targeted search for the exact normalized six-leg/nine-area and six-leg/eighteen-object quotients, and for a published prime-local endpoint-orientation decoder, found adjacent but not equivalent material:

- Leech, *A Remark on Rational Cuboids* (1981), treats simultaneous quadratic conditions and derived-cuboid transformations: https://doi.org/10.4153/CMB-1981-058-1
- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), gives divisibility and space-diagonal prime restrictions: https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Plick, *A New Constraint on Perfect Cuboids* (2017), gives modular divisibility conditions on the seven physical segment lengths: https://math.colgate.edu/~integers/r3/r3.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1994), gives Gaussian-integer cuboid parametrization: https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks* (2026), develops the master-tuple/Gaussian E1 framework: https://arxiv.org/abs/2605.00573
- The AMRAL common-hypotenuse programme studies body-diagonal prime support and bounded searches: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

No equivalent paired quotient decoder was located in these inspected sources. However, the identity (3) is an elementary composition of repository product identities, and the dependency (8) is forced by the definitions. Accordingly, this note makes **no independent novelty or priority claim**. The contribution is the explicit dependency diagnosis and the primewise two-bit interpretation. The search is targeted, not exhaustive across MathSciNet/zbMATH, dissertations, or multilingual literature.

## 6. False-positive audit and scope

The tempting interpretation that M-173 and M-175 provide two independent global squareclass restrictions is a **false positive**: their quotient is exactly the nine-hypotenuse product class \([DZ]\), already fixed by M-139.

The stronger interpretive statement is real: on a diagonal atom, the leader-parity bit from M-173 and the D-content bit from M-139 recover both endpoint valuation parities and determine the orientation bit recorded in M-175. This is a decoder for a hypothetical primitive perfect cuboid, not a contradiction.

No assertion is made that any such cuboid exists. The result does not prove E1, force \(T\) to be a square, eliminate a support stratum, or prove perfect-cuboid nonexistence. No computation or Lean formalization is claimed.

## 7. Crosslinks

- M-83: weighted valuation-leader star and exact endpoint valuations.
- M-139: nine-hypotenuse cube-LCM/product law.
- M-142/M-167: nine-area product and physical-support valuation profile.
- M-163: support intersection of the nine hypotenuses with \(N_{\rm odd}\).
- M-172/M-173: eighteen-object product and leader-parity quotient.
- M-175: six-leg/nine-area orientation quotient whose global class is shown here to be dependent.
