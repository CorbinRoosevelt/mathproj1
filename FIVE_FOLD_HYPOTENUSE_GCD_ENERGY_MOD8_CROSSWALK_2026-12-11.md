# M-133 / M-140 cross-theorem audit: the five-fold hypotenuse gcd energy is 1 modulo 8

**Date:** 2026-12-11  
**Type:** exact cross-theorem corollary found by scanning the early and late main-branch theorem families.  
**Status:** hand proof from M-133 and M-140. This is a new recorded connection in the repository, not a new independent M-number and not a perfect-cuboid obstruction.

## 1. The pattern and question

M-133 is an early local theorem about shared normalized face diagonals:
\[
p\mid r_{EF}r_{EG}r_{FG}\quad\Longrightarrow\quad p\equiv1\pmod8.
\]
M-140 is a later global theorem giving the complete \(k\)-fold gcd-energy spectrum of the nine primitive face/body/matching hypotenuses. In its notation,
\[
\mathfrak G_5=R,\qquad
\mathfrak G_4=R^5\Delta,\qquad
\frac{\mathfrak G_2}{\mathfrak G_1}=R^4\Delta,
\]
where
\[
R=\gcd(h_A,h_B,h_C)=r_{EF}r_{EG}r_{FG},
\qquad \Delta=\gcd(Q,T).
\]

The cross-family question is:

> **Does the early \(1\bmod8\) restriction on every prime shared by two normalized face diagonals force a congruence on one of the later higher gcd-energy invariants? In particular, what is the residue of the five-fold gcd energy \(\mathfrak G_5\)?**

The answer is exact:
\[
\boxed{\mathfrak G_5=R\equiv1\pmod8.}
\]
Moreover,
\[
\boxed{\mathfrak G_4\equiv\Delta\pmod8,\qquad
\frac{\mathfrak G_2}{\mathfrak G_1}\equiv\Delta\pmod8.}
\]
Thus the four-fold energy and the normalized pairwise energy have the same residue modulo \(8\), and the five-fold energy is always \(1\bmod8\).

## 2. Proof

By M-124, the three overlap factors \(r_{EF},r_{EG},r_{FG}\) are pairwise coprime and
\[
R=r_{EF}r_{EG}r_{FG}.
\]
By M-133, every prime divisor of each of these three factors is \(1\bmod8\). Hence every prime divisor of \(R\) is \(1\bmod8\), and therefore
\[
R\equiv1\pmod8.
\]
This includes the case \(R=1\).

M-140 gives \(\mathfrak G_5=R\), so
\[
\mathfrak G_5\equiv1\pmod8.
\]
It also gives \(\mathfrak G_4=R^5\Delta\) and
\[
\mathfrak G_2/\mathfrak G_1=R^4\Delta.
\]
Since \(R\equiv1\bmod8\), both \(R^5\) and \(R^4\) are \(1\bmod8\). Therefore
\[
\mathfrak G_4\equiv\Delta
\equiv\mathfrak G_2/\mathfrak G_1\pmod8.
\]
All quantities here are positive integers by M-140. This proves the assertions. \(\square\)

## 3. What is genuinely added

This is a bridge between two theorem families that were previously recorded separately:

- **M-133 (local quadratic reciprocity):** primes in the matching/face overlap \(R\) are all \(1\bmod8\).
- **M-140 (global subset-gcd spectrum):** the five-fold energy is exactly \(R\), while the four-fold and normalized pairwise energies contain \(R^5\Delta\) and \(R^4\Delta\).

The consequence is not merely that the overlap factors have a residue restriction: it identifies a directly defined statistic of the nine-hypotenuse network, namely its five-fold gcd energy, as a unit congruent to \(1\bmod8\). It also shows that two different energy levels read the same residual diagonal-overlap class \(\Delta\) modulo \(8\).

This is a derived cross-theorem corollary. It does not create a new independent theorem family, and it does not require E1, Kummer rank, a nonsingularity assumption, or computation.

## 4. False-positive boundary and limitations

The congruence does **not** imply \(R=1\). A nontrivial product of primes all congruent to \(1\bmod8\) is itself \(1\bmod8\). Nor does it determine \(\Delta\), force \(\Delta\) to be a square, or imply that any gcd energy is trivial.

In particular, this does not prove E1, exclude a perfect cuboid, or show that the M-132 singular matching/face core cannot occur. It is a necessary congruence on a hypothetical primitive perfect cuboid.

## 5. Literature check

The targeted search asked whether the exact five-fold gcd energy of the nine primitive face/body/matching hypotenuses, or its forced residue \(1\bmod8\), appears in the perfect-cuboid literature.

The sources found/inspected provide adjacent ingredients:
- The standard perfect-cuboid literature describes the seven integer lengths and the simultaneous Pythagorean conditions, but the searched sources did not formulate the nine primitive triangle hypotenuse family or its five-fold subset-gcd energy.
- The AMRAL body-diagonal programme studies Gaussian prime support and common-hypotenuse restrictions, not this five-fold gcd-energy residue.
- Standard quadratic reciprocity explains the local \(1\bmod8\) prime restriction once M-133's two face-diagonal congruences are established; it does not by itself identify the global five-fold energy.

No equivalent aggregate statement was located in this targeted search. The proof above answers the question directly by composing M-133 with M-140. This is a candidate-new repository crosswalk relative to the inspected corpus, not an absolute priority claim; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

References inspected:
- [Wolfram MathWorld, Euler Brick](https://mathworld.wolfram.com/EulerBrick.html)
- [Wolfram MathWorld, Perfect Cuboid](https://mathworld.wolfram.com/PerfectCuboid.html)
- [AMRAL, Which body diagonals a perfect cuboid can have](https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/)
- [Korec, Lower Bounds for Perfect Rational Cuboids (1992)](https://dml.cz/handle/10338.dmlcz/132903)
- [Roberts, Some Constraints on the Existence of a Perfect Cuboid (2010)](https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf)

## 6. Dependencies

- M-124: pairwise-coprime overlap factors and \(R=r_{EF}r_{EG}r_{FG}\).
- M-133: every prime dividing \(r_{EF}r_{EG}r_{FG}\) is \(1\bmod8\).
- M-140: \(\mathfrak G_5=R\), \(\mathfrak G_4=R^5\Delta\), and \(\mathfrak G_2/\mathfrak G_1=R^4\Delta\).

No new M-number is assigned because the result is a short exact corollary of those three claims.
