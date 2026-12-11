# Local valuation fingerprints of the genus-five half-Kummer sum graph

**Date:** 2026-12-10  
**Claim:** M-28  
**Status:** exact local valuation-parity theorem in the all-odd rank-two Kummer-\(T\) branch, derived from the physical Pythagorean identities and M-25's prime-support classification. It refines M-27. It is not a cuboid obstruction and does not determine full valuations.

## 1. The second \(K_4\): six sums and six difference companions

M-27 identifies the six linear factors in the three genus-five elliptic half-points:
\[
S_{BE}=B+E,\ S_{BG}=B+G,\ S_{BD}=B+D,\ 
S_{EG}=E+G,\ S_{ED}=E+D,\ S_{GD}=G+D.
\]
They are the six edges of a second \(K_4\), on vertices \(B,E,G,D\).

Their exact difference identities are
\[
\begin{array}{c|c|c}
\text{sum}&\text{difference}&\text{product}\\ \hline
B+E&E-B&A^2\\
B+G&G-B&C^2\\
B+D&D-B&F^2\\
E+G&E-G&A^2-C^2\\
E+D&D-E&C^2\\
G+D&D-G&A^2
\end{array}
\]
where \(E^2=A^2+B^2\), \(G^2=B^2+C^2\), \(F^2=A^2+C^2\), and \(D^2=A^2+B^2+C^2\).

Five edges therefore have a square norm product. The exceptional edge \(EG\) has product \(A^2-C^2=(A-C)(A+C)\). This exception matters: its local behavior can remain nontrivial when a prime divides only \(B\).

For every odd prime \(p\), the five square-product identities imply parity equality between the sum and its difference companion. For the exceptional edge,
\[
v_p(E+G)+v_p(E-G)\equiv v_p(A^2-C^2)\pmod2.
\]
These are exact parity identities; no pairwise-coprimality assumption on the six sums is made.

## 2. Local atom-to-sum theorem

Assume the all-odd rank-two Kummer-\(T\) branch, and let \(p\mid N\) be odd. By M-25, \(p\) is supported on exactly one of the six physical gcd atoms \(u=(A,C)\), \(v=(A,B)\), \(e=(B,C)\), \(q_A=(A,D)\), \(q_B=(B,D)\), \(q_C=(C,D)\), or on one singleton among \(A,B,C\); support only on \(D\) is impossible. Put
\[
\mathbf{s}_p=
\big(v_p(B+E),v_p(B+G),v_p(B+D),v_p(E+G),v_p(E+D),v_p(G+D)\big)\bmod2.
\]

Then:
\[
\begin{array}{c|c|c}
\text{support}&\text{unique T-index}&\mathbf{s}_p\\ \hline
u=(A,C)&t_1\text{ or }t_3\text{, selected by larger endpoint valuation}&000000\\
v=(A,B)&t_1\text{ or }t_2\text{, selected by larger endpoint valuation}&(\epsilon_v,0,0,0,0,0)\\
e=(B,C)&t_2\text{ or }t_3\text{, selected by larger endpoint valuation}&(0,\epsilon_e,0,0,0,0)\\
q_A=(A,D)&t_1&(0,0,0,0,0,\epsilon_{q_A})\\
q_B=(B,D)&t_2&(0,0,\epsilon_{q_B},0,0,0)\\
q_C=(C,D)&t_3&(0,0,0,0,\epsilon_{q_C},0)\\
\text{only }A&t_1&000000\\
\text{only }B&t_2&(0,0,0,\eta_B,0,0)\\
\text{only }C&t_3&000000\\
\text{only }D&\text{impossible}&-
\end{array}
\]
where
\[
\epsilon_v=\min(v_p(A),v_p(B))\bmod2,\quad
\epsilon_e=\min(v_p(B),v_p(C))\bmod2,\quad
\epsilon_{q_A}=\min(v_p(A),v_p(D))\bmod2,
\]
\[
\epsilon_{q_B}=\min(v_p(B),v_p(D))\bmod2,\quad
\epsilon_{q_C}=\min(v_p(C),v_p(D))\bmod2,
\]
and \(\eta_B=v_p(E+G)\bmod2\) is not determined by the support label alone. The \(\epsilon\)'s may be zero or one; they are not asserted to be always nonzero.

### Proof

If \(p\nmid X Y\), then \(X+Y\) is a unit unless both summands are units and their sum is divisible. In the latter case, when \((X+Y)(Y-X)\) has even valuation, exactly one of the two factors is divisible by the odd prime, and the sum valuation is even. If \(p\mid X,Y\) and the two valuations differ, then both sum and difference have valuation equal to their minimum. If the two valuations are equal to (m), while the product ((X+Y)(Y-X)) has valuation (2r>2m), oddness of (p) forces one normalized sum/difference to be a unit and the other to have valuation (2(r-m)). Thus in either case the parity of (v_p(X+Y)) is (m\bmod2).

The atom cases now follow from the six product identities and the physical square equations.

- **\(u=(A,C)\):** put \(a=v_p(A)\), \(c=v_p(C)\). M-18 gives \(a+c\) odd, so \(a\ne c\). The other two lengths \(B,D\) are units, as are \(E,G\). The five square products have valuations \(2a,2c,2\min(a,c),2c,2a\); the exceptional product has valuation \(v_p(A^2-C^2)=2\min(a,c)\). All six are even, so each corresponding sum valuation is even.
- **\(v=(A,B)\):** \(a+b\) is odd, and \(E^2=A^2+B^2\) gives \(v_p(E)=\min(a,b)\). Thus (v_p(B+E)\equiv\min(a,b)\pmod2): if (a<b), the valuations of (B,E) differ and the sum has valuation (a); if (a>b), both have valuation (b), and the product identity with valuation (2a) forces the sum/difference valuations to be (b) and (2a-b) in some order, both congruent to (b) modulo 2. Among the other five sums, \(B+G,B+D,E+G,E+D\) are units. The remaining sum \(G+D\) is a sum of units whose product with its difference is \(A^2\), so its valuation is even.
- **\(e=(B,C)\):** cyclically, \(G^2=B^2+C^2\) gives \(v_p(G)=\min(v_p(B),v_p(C))\), so \(v_p(B+G)\equiv\min(v_p(B),v_p(C))\pmod2\) by the equal/unequal valuation lemma above; all other sums have even valuation. Here \(A,E,D\) are units, and the remaining unit-pair sums have square-product companions.
- **\(q_A=(A,D)\):** Here \(p\) divides \(A,D,G\), since \(D^2-G^2=A^2\); \(B,C,E\) are \(p\)-units. Put \(a=v_p(A)\), \(d=v_p(D)\). M-18 gives \(a+d\) odd, so \(a\ne d\), and \(v_p(G)=\min(a,d)\). The sum \(G+D\) therefore has parity \(\min(a,d)\bmod2\) by the equal/unequal valuation lemma. The other five sums are units or have even valuation by the square-product identities.
- **\(q_B=(B,D)\):** \(A,C,E,G\) are units and \(A^2+C^2=F^2\) is divisible by \(p\), so \(A^2-C^2\equiv2A^2\not\equiv0\pmod p\). Thus \(E+G\) is a unit. Since \(v_p(B)+v_p(D)\) is odd, the two exponents differ and \(v_p(B+D)=\min(v_p(B),v_p(D))\); all other sums are units.
- **\(q_C=(C,D)\):** \(A,B,G\) are units while \(E\) is nonunit, since \(E^2=A^2+B^2\equiv0\pmod p\). The sum \(E+D\) has parity \(\min(v_p(C),v_p(D))\bmod2\), using \(D^2-E^2=C^2\). If (c<d), then (v_p(E)=c<d) and the sum has valuation (c); if (c>d), then (v_p(E)=v_p(D)=d), and the sum/difference valuations are (d) and (2c-d) in some order, both congruent to (d) modulo 2. The other sums are units or have even valuation by the square-product identities.
- **Singleton \(A\):** \(B,C,D,E,G\) are units. Every product companion has even valuation; \(A^2-C^2\) is a unit. Thus all six sum valuations are even.
- **Singleton \(B\):** \(A,C,D,E,G\) are units. The five square-product identities have unit products in this singleton-B stratum, so the five nonexceptional sums are units. Only \(E+G\) can have positive valuation, governed by \(A^2-C^2\); its parity is the free bit \(\eta_B\).
- **Singleton \(C\):** \(A,B,D,E,G\) are units. The exceptional product \(A^2-C^2\) is a unit, and the other five product valuations are even. Hence all six sum valuations are even.

The T-index column is M-24/M-25. The valuation-parity column is the additional sum-graph calculation. \(\square\)

## 3. The Kummer matrix on the six sum classes

Order the six sum classes as \((BE,BG,BD,EG,ED,GD)\). In additive \(\mathbb F_2\)-notation, M-27 gives
\[
\begin{aligned}
\delta(Q_{UV})&=(BE+BG,\ BE+EG,\ BG+EG),\\
\delta(Q_{UW})&=(BE+BD,\ BE+ED,\ BD+ED),\\
\delta(Q_{VW})&=(BG+BD,\ BG+GD,\ BD+GD).
\end{aligned}
\]
Stacking these gives a \(9\times6\) matrix of rank **5**, not 6. Its kernel is generated by
\[
(1,1,1,1,1,1).
\]
Indeed, each elliptic half sees only pairwise sums of the three edge classes on its triangle; the overlapping triangles force a common shift of all six edge classes to be invisible. Thus the three pairwise elliptic Kummer images recover the six sum classes only up to a common square-class twist.

This is a second occurrence of the same *type* of gauge ambiguity seen in M-20, but it is not the same quotient: M-20 acts on three opposite-edge classes of the physical gcd \(K_4\), while this \(9\times6\) map acts on six sum classes of the genus-five \(K_4\).

## 4. What this adds—and what it does not

- M-27's six factors have exact difference companions, five with square products and one with \(A^2-C^2\).
- In the all-odd rank-two T branch, every odd \(p\mid N\) has the local sum-parity pattern in §2.
- The half-point Kummer matrix has a one-dimensional common-twist kernel. It cannot by itself recover all six sum square classes.
- The exceptional singleton-\(B\) bit and the five \(\epsilon\)-bits show why support labels alone do not determine the full half-Kummer image.
- No claim is made that the six sums are pairwise coprime.
- No global Selmer contradiction, height bound, or perfect-cuboid obstruction follows yet.

The next task is to combine the \(9\times6\) half-Kummer map with the fourth quotient \(E_\Sigma\), then compare the resulting local Kummer conditions with the M-25 prime-index partition. Any obstruction must be proved on the simultaneous four-quotient image; treating the quotients independently loses the genus-five correlation.


## M-29 crosslink — fourth quotient completes the face system

The fourth elliptic half `Q_Sigma` has Kummer coordinates on the remaining triangle `(E+G,E+D,G+D)`. M-29 proves these three rows lie in the span of the first nine pairwise-quotient rows, so the full four-quotient map remains rank 5 with the same common-twist kernel. The four elliptic quotients correspond to all four faces of the sum K4. See `GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md`.


## M-30 two-face corollary

Applying the four-quotient matrix to M-28's at-most-one-nonzero sum-parity vector shows that any nonzero local bit produces nontrivial Kummer vectors on exactly the two elliptic faces incident to that sum edge. In particular the corrected `q_A` row is the `G+D` edge. See `GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md`.


## M-32 torsion valuation magnitude crosslink

The M-28 table gives the local sum-K4 parity fingerprint, while M-32 independently supplies the exact magnitude of the unique torsion valuation selected by the same physical support: endpoint gap on u,v,e, endpoint sum on q_A,q_B,q_C, and lone valuation on singleton A/B/C. The missing sign is still the factor-choice variable that must be coupled to these sum-edge parities.

## M-34 combined prime fingerprint
The M-28 sum-edge parity row is now joined to the physical support-to-T-index and exact valuation-magnitude data in `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md`. In particular, a zero sum-edge state does not mean the prime has no torsion contribution: `u` and singleton `A/C` still select a unique nonunit `t_i` with the M-32 magnitude.



## M-46 sparse-image corollary
The common all-one kernel of the full four-quotient Kummer matrix is not an ambiguity on the M-28 local image: that image has Hamming weight at most one, so the Kummer map is injective on its seven admissible states. See LOCAL_KUMMER_SPARSE_IMAGE_COMMON_TWIST_RECOVERY_2026-12-10.md.


## Crosslink to E1 common-content parity

For q_B support, the only possible sum-edge bit is BD and it equals v_p(q_B) mod 2. For q_C support, the only possible bit is ED and it equals v_p(q_C) mod 2. M-44/M-48 identify these exact atom valuations with v_p(H), where H=gcd(R,L)=q_Bq_C. Therefore the E1 square condition R/H,L/H square forces both Brahmagupta norm valuations v_p(R),v_p(L) to have the same parity as the corresponding Kummer edge bit. The defect form without the square condition is recorded in `KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md`. This does not determine the edge bit to be 1 and does not resolve the q_B/q_C residual unit selector.
