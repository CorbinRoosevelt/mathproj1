# Additional literature review: Gaussian hypotenuse arithmetic and MacLeod's rational-cuboid elliptic curves

**Date:** 2026-12-10  
**Branch:** `research/internet-update-2026-12-09`  
**Scope:** incremental review of Korec (1992), MacLeod (2015), and the adjacent almost-cuboid / parallelepiped literature. This supplements, rather than replaces, the Leech–Bremner–van Luijk–Korec (1983/1984) review.

## 1. Ivan Korec (1992): *Lower bounds for perfect rational cuboids*

Bibliography: *Mathematica Slovaca* 42(5) (1992), 565–582; MR1202174; [DML-CZ record and full PDF](https://dml.cz/handle/10338.dmlcz/132903).

The full primary PDF was read. It is materially more than a computational lower-bound paper. Theorem 1 reports, conditional on a primitive perfect rational cuboid:
- if (q) is a prime divisor of the body diagonal (z) and (z=nq), then (n>11\cdot10^6);
- (z>8\cdot10^9);
- the greatest edge exceeds (4\cdot10^9).

The first two bounds are computational; the edge bound follows from the diagonal bound and (z<\sqrt3 x_{\max}). The paper explicitly describes its number-theoretic reductions and gives detailed program-run records, rather than a fully modern independently reproducible certificate.

More structurally:

1. **Primitive normalization and parity.** The edges are taken pairwise coprime. One edge is odd; the other two edges and the corresponding even face diagonal are divisible by four, while the other face diagonals and (z) are odd.
2. **Body-diagonal prime support.** Lemma 2.1 proves every prime divisor (p\mid z) satisfies (p\equiv1\pmod4). The proof uses the three Pythagorean equations and primitivity: a prime (3\bmod4) dividing (z) would divide all three edges.
3. **Gaussian allocation.** Lemma 2.2 factors (x+iy) in \(\mathbb Z[i]\) when (n^2q^2=x^2+y^2), partitions the Gaussian prime factors between the two rational factors (n,q), and obtains explicit representations
   \[
   n^2=a^2+(4b)^2,\qquad q^2=u^2+(4v)^2,
   \]
   with the associated bilinear formulas for (x,y). Lemma 2.3 parametrizes the odd-coordinate solutions when the prime factor is a prime power.
4. **A classical quartic obstruction.** Theorem 2.4 invokes the impossibility of nonzero integer solutions to (x^4+18x^2y^2+y^4=z^2), tracing it to Pocklington and supplying a correction to an error in Pocklington's broader coefficient list.
5. **Simultaneous parameterization and the face-equation identity.** Theorem 3.1 applies the Gaussian allocation to all three body-diagonal right triangles, with a common n,q and three allocation labels k_i. Theorem 3.2's quadratic equation is not an additional compatibility condition: its proof starts from (x_1/4)^2+(x_2/4)^2=(y_3/4)^2, exactly the existing face equation x_1^2+x_2^2=y_3^2. In physical coordinates this is B^2+C^2=G^2. Theorem 3.3 derives modular/valuation consequences of that same parameter equation.
6. **Diagonal factor restrictions.** Theorem 5.1 proves that (z) cannot be a prime power or a product of two primes.

**Novelty boundary.** Korec 1992 is prior art for: the (p\equiv1\pmod4) support restriction on primes dividing the body diagonal; Gaussian-integer allocation of split prime factors; parity-normalized Gaussian representations; and multi-face compatibility of the resulting representations. These mechanisms must not be advertised as new in M-75 or M-79. The paper does not give the six physical gcd atoms (u,v,e,q_A,q_B,q_C), their K4 incidence matrix, the M-22 observation decoder, or the repository's specific atom-indexed (q_A/q_B/q_C) torsion-sign to Peschmann-E1 residual-orientation map. The last interface remains the narrow candidate-new question; the generic Gaussian factorization is old.

The 1992 result is distinct from Korec's 1983–84 least-edge auxiliary-variable sieve. Do not merge their parameterizations or attribute the 1992 Gaussian factor allocation to the 1983 variables.

## 2. Allan MacLeod (2015): *On Two of John Leech's Unsolved Problems Concerning Rational Cuboids*

Bibliography: *Glasnik Matematički* 50(70) (2015), 269–277, DOI [10.3336/gm.50.2.02](https://doi.org/10.3336/gm.50.2.02). The full primary PDF was read.

Start with a classical rational cuboid / Euler brick:
\[
X^2+Y^2=A^2,\quad X^2+Z^2=B^2,\quad Y^2+Z^2=C^2.
\]
MacLeod studies two extensions of this system:

- **Problem 1.1:** find (T) with (T^2-X^2,T^2-Y^2,T^2-Z^2) all squares.
- **Problem 1.2:** find (T) with (T^2-A^2,T^2-B^2,T^2-C^2) all squares.

A perfect cuboid with body diagonal (D) would solve both, since its defining equations give both triples of square differences. The converse is false: either auxiliary problem alone does not impose (X^2+Y^2+Z^2=\square).

### First elliptic curve: constructing the classical rational cuboid

Using three Euclidean parameters (e,f,g\in\mathbb Q) for the three face Pythagorean triples, MacLeod obtains
\[
d^2=e^2f^4+(e^4-4e^2+1)f^2+e^2,
\]
birational to
\[
v^2=u(u+4e^2)(u+(e^2-1)^2).
\]
The torsion subgroup is \(\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z\); the torsion points do not yield a nontrivial classical cuboid. A rank-one example at (e=5/2) gives the Euler brick ((X,Y,Z)=(240,252,275)).

This is further prior art for combining three Euclid parameter pairs into an elliptic curve and using its rational points to generate classical rational cuboids. It does not impose the body-diagonal square condition.

### Second elliptic curve: the two square-difference extensions

For a chosen pair (I,J), the condition that (T^2-I^2) and (T^2-J^2) are squares leads to
\[
w^2=z(z-I^2)(z-J^2).
\]
MacLeod uses rational points on this curve to construct candidate (T)'s, then tests the third square condition.

The paper proves Theorem 5.1: **every classical rational cuboid satisfies Problem 1.2 over \(\mathbb Q\)**. Thus the simultaneous square-difference condition from the three *face diagonals* is automatic for every Euler brick and cannot by itself obstruct a perfect cuboid. In contrast, the paper reports extensive computation without finding a solution to Problem 1.1, but does not prove that Problem 1.1 is impossible.

**Novelty boundary.** MacLeod is prior art for the elliptic-curve construction of classical rational cuboids from three Euclidean parameters, and for a second elliptic curve governing common square-difference extensions. The theorem that Problem 1.2 is always solvable removes that condition as a potential obstruction. The negative computational outcome for Problem 1.1 is not a theorem. The paper does not identify the six physical gcd atoms, the M-22 decoder, the genus-five master-tuple Kummer edge states, or the Peschmann E1 common-content factor (H=q_Bq_C).

## 3. Allan J. MacLeod (2013): *Computation of Perfect “Almost-Cuboids”*

Bibliography: *Glasnik Matematički* 48(68) (2013), 23–29, DOI [10.3336/gm.48.1.02](https://doi.org/10.3336/gm.48.1.02). Full primary PDF read.

The object is a parallelepiped with **four rectangular faces**, not a rectangular cuboid. The reduction leads to the quartic
\[
Y^2=X^4+(4q^2-2a^2)X^2+a^4
\]
and the elliptic curve
\[
V^2=U(U+a^2)(U+q^2).
\]
The paper constructs rational almost-cuboids and studies torsion/rank phenomena. These are useful neighboring elliptic-curve methods, but the geometric object differs: none of the conclusions is a theorem about the full rectangular perfect-cuboid problem.

## 4. Sawyer–Reiter (2011): perfect parallelepipeds

Bibliography: *Mathematics of Computation* 80 (2011), 1037–1040; arXiv:0907.0220. The primary paper gives an explicit perfect parallelepiped and a brute-force search strategy based on perfect parallelogram faces and a final three-dimensional realizability test. Its nonrectangular example and its subfamily with two rectangular faces are not perfect cuboids. This is relevant when interpreting MacLeod's “almost-cuboid” geometry, but not as a solution to the cuboid problem.

## 5. Jean Lagrange (1983): sets of (n) squares with every (n-1) sum square

Bibliography: *Mathematics of Computation* 41(164) (1983), 675–681, DOI [10.2307/2007702](https://doi.org/10.2307/2007702). This generalizes the equal-sums-of-squares setting and gives constructive formulas and tables for (n\le8). It is adjacent to the (n=3) Euler-brick equations and higher-dimensional square-sum configurations, but it does not impose the perfect-cuboid body-diagonal condition in the (n=3) case. It should be treated as a source for generalized square-sum construction, not as a direct obstruction to a perfect cuboid.

## 6. Consequences for the repository's active claims

- **M-75:** retain the six physical atoms and exact physical-to-master/E1 support pullback as the candidate refinement. Do not claim split-prime support (p\equiv1\pmod4), Gaussian factor allocation, or three-face Gaussian representation compatibility as new; Korec 1992 proves these.
- **M-76:** MacLeod's use of two elliptic curves and common square-difference extensions is related background, but does not replace the repository's all-odd rank-two Kummer-(T) branch. Do not claim generic elliptic parameterization of square differences as new.
- **M-77:** the six-bit decoder remains a cuboid-specific observation dictionary, not new abstract linear algebra. Lagrange's general square-sum constructions are adjacent prior art, not the same six-atom inverse.
- **M-78:** MacLeod 2015 has no genus-five Kummer or Picard content; it does not alter the narrow physical-atom-to-Cipollini-Kummer candidate.
- **M-79:** Korec 1992 substantially narrows any novelty claim about Gaussian prime allocation and simultaneous body-triangle parameterization. Its Theorem 3.2 is the existing face equation B^2+C^2=G^2, not an extra lambda constraint. Keep novelty confined to the exact physical (q_A,q_B,q_C) and master-coordinate map into Peschmann's already-known E1 common-content/residual factors. MacLeod 2015's second elliptic curve is a distinct auxiliary construction and does not prove the E1 residual square conditions.
- **M-81:** no new Picard-group or global cuboid-surface result is supplied by these papers.

## 7. Source and evidence notes

Primary sources read:
- Korec 1992 full PDF: https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- MacLeod 2015 full PDF: https://hrcak.srce.hr/file/221046
- MacLeod 2013 full PDF: https://hrcak.srce.hr/file/151844
- Sawyer–Reiter 2011 full PDF: https://www.ams.org/mcom/2011-80-274/S0025-5718-2010-02400-7/S0025-5718-2010-02400-7.pdf
- Lagrange 1983 full PDF: https://electronicsandbooks.com/edt/manual/Magazine/M/Mathematics%20of%20Computation/1960-2002/pdf/1983_v041_n164/2007702.pdf

Access/review caveats:
- Korec's reported numerical bounds depend on computations described in the article; this review has not independently recreated his historical program.
- MacLeod's unsuccessful search for Problem 1.1 is computational evidence only.
- The 2013 almost-cuboid and Sawyer–Reiter parallelepiped papers concern non-cuboid geometries.
- Lagrange's (n)-square problem is a generalization/neighboring construction, not a direct perfect-cuboid theorem.


## Korec Theorem 5.1: new composition with M-94 (M-95)

Korec 1992, Theorem 5.1, p. 579, proves that a perfect rational cuboid's body diagonal is neither a prime power nor a product of two primes. The prime-power exclusion is the only part used here. M-94 shows that the conditional four-prime equality case for N_odd forces the body diagonal to be a prime power; therefore Korec's theorem eliminates that equality case and upgrades M-93 to the conditional bound omega(N_odd)>=5. This is a cross-source composition; the diagonal theorem itself is prior art. Full proof and dependency caveats: FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md.
