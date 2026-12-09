# An unrestricted common-hypotenuse reduction

**Date:** 2026-12-09  
**Scope:** the full primitive perfect-cuboid problem; no bounded fiber list or external package is assumed.  
**Status:** exact reformulation and elementary lemmas; not a nonexistence proof.

## 1. Normalize and relabel symmetrically

Suppose a perfect cuboid exists. Divide its three edges by their common gcd; the face diagonals and space diagonal divide by the same gcd, so we may assume

\[
\gcd(x,y,z)=1.
\]

Let
\[
u^2=y^2+z^2,\qquad
v^2=z^2+x^2,\qquad
w^2=x^2+y^2,
\]
and let
\[
D^2=x^2+y^2+z^2.
\]
Here each of \(u,v,w,D\) is a positive integer. The identities
\[
D^2-u^2=x^2,\quad D^2-v^2=y^2,\quad
D^2-w^2=z^2
\]
give the equivalent system
\[
\boxed{u^2+v^2+w^2=2D^2,\qquad
D^2-u^2,\ D^2-v^2,\ D^2-w^2\text{ are positive squares}.}
\]
Conversely, any positive integers \(u,v,w,D\) satisfying these conditions produce a perfect cuboid by taking the three square roots as the edges. Indeed, the displayed sum identity forces the sum of the three edge squares to be \(D^2\). This is an unrestricted equivalence, not a restriction to a parametrized family.

This puts the space diagonal \(D\) in the role of a *common hypotenuse*: the three Pythagorean triples are
\[
(x,u,D),\qquad (y,v,D),\qquad (z,w,D).
\]

## 2. Exact gcd identity for each common-hypotenuse triple

For any integer Pythagorean triple
\[
r^2+s^2=D^2,
\]
one has
\[
\boxed{\gcd(D,r)=\gcd(D,s).}
\]
Proof: if \(p^k\mid D\) and \(p^k\mid r\), then
\[
p^{2k}\mid D^2-r^2=s^2,
\]
so \(p^k\mid s\). The reverse implication is symmetric. This holds prime by prime, including the full gcd exponents.

Consequently define
\[
h_x=\gcd(D,x)=\gcd(D,u),\quad
h_y=\gcd(D,y)=\gcd(D,v),\quad
h_z=\gcd(D,z)=\gcd(D,w).
\]
Then each of
\[
(x/h_x,u/h_x,D/h_x),\quad
(y/h_y,v/h_y,D/h_y),\quad
(z/h_z,w/h_z,D/h_z)
\]
is a primitive Pythagorean triple.

## 3. The three scaling factors are pairwise coprime

The integers \(h_x,h_y,h_z\) are pairwise coprime.

For example, if a prime \(p\) divided both \(h_x\) and \(h_y\), it would divide \(D,x,y\). Since
\[
D^2=x^2+y^2+z^2,
\]
it would also divide \(z\), contradicting \(\gcd(x,y,z)=1\). The other pairs are identical.

Since each \(h_i\mid D\) and the three are pairwise coprime, their product divides \(D\). Thus there is a positive integer \(h_0\) such that
\[
\boxed{D=h_0h_xh_yh_z.}
\]
This decomposition is valid for every primitive perfect cuboid, including cases where one or more of the face Pythagorean triples are nonprimitive. It is important not to assume those three triples are individually primitive.

## 4. Euclidean parameters for all three triples

The standard parity argument gives one odd edge and two even edges. Relabel so that \(x,y\) are even and \(z\) is odd. The space diagonal \(D\) is odd. The opposite face diagonals \(u,v\) are odd and \(w\) is even.

Applying Euclid's parametrization separately to the three *primitive reductions* gives coprime positive pairs \((m_1,n_1),(m_2,n_2),(m_3,n_3)\), each with opposite parity and \(m_i>n_i\), such that
\[
\begin{aligned}
D/h_x&=m_1^2+n_1^2,&
x/h_x&=2m_1n_1,&
u/h_x&=m_1^2-n_1^2,\\
D/h_y&=m_2^2+n_2^2,&
y/h_y&=2m_2n_2,&
v/h_y&=m_2^2-n_2^2,\\
D/h_z&=m_3^2+n_3^2,&
z/h_z&=m_3^2-n_3^2,&
w/h_z&=2m_3n_3.
\end{aligned}
\]
In particular, using \(D=h_0h_xh_yh_z\),
\[
\boxed{
\begin{aligned}
m_1^2+n_1^2&=h_0h_yh_z,\\
m_2^2+n_2^2&=h_0h_xh_z,\\
m_3^2+n_3^2&=h_0h_xh_y.
\end{aligned}}
\]
The remaining compatibility equations are exactly
\[
\begin{aligned}
(h_x(m_1^2-n_1^2))^2
 &= (2h_y m_2n_2)^2+(h_z(m_3^2-n_3^2))^2,\\
(h_y(m_2^2-n_2^2))^2
 &= (2h_x m_1n_1)^2+(h_z(m_3^2-n_3^2))^2,\\
(2h_zm_3n_3)^2
 &= (2h_xm_1n_1)^2+(2h_ym_2n_2)^2.
\end{aligned}
\]
These equations plus the three sum-of-two-squares identities are a complete parametrized restatement. No cases are discarded.

## 5. Prime divisors of the space diagonal

A short local argument gives the classical restriction that every prime divisor of \(D\) is congruent to \(1\pmod4\).

Let \(p\mid D\) be an odd prime. If \(p\equiv3\pmod4\), then from
\[
x^2+u^2=D^2
\]
we have \(x^2+u^2\equiv0\pmod p\). Since \(-1\) is not a quadratic residue modulo such a prime, this forces \(p\mid x\) and \(p\mid u\). But \(u^2=y^2+z^2\), so the same argument forces \(p\mid y,z\), contradicting primitivity. Hence \(p\equiv1\pmod4\). Also \(D\) is odd, so
\[
\boxed{\text{every prime factor of }D\text{ is }1\pmod4.}
\]
This is a known necessary condition (see Tim S. Roberts, *Some constraints on the existence of a perfect cuboid*, 2010); the proof is included here to make the reduction self-contained.

A second consequence of the same argument is that for each \(p\mid D\), at most one of \(x,y,z\) is divisible by \(p\). Otherwise \(p\mid D,x,y\) would force \(p\mid z\). Equivalently, the three gcds \(h_x,h_y,h_z\) are pairwise coprime, as proved above. Moreover, for each coordinate pair,
\[
p\mid x\iff p\mid u,\quad
p\mid y\iff p\mid v,\quad
p\mid z\iff p\mid w
\qquad (p\mid D).
\]

## 6. What this does and does not buy us

The reduction gives a clean way to keep *all* nonprimitive face triples in view: their common scaling factors are not arbitrary; they are pairwise coprime divisors of the same odd integer \(D\). It also separates the problem into three primitive Euclidean parameter pairs coupled by three exact compatibility equations.

It does **not** yet force \(h_x=h_y=h_z=1\), does not bound \(h_0\), and does not yield a contradiction. Any argument that assumes all three face triples are primitive would omit legitimate cases unless it first proves those scale factors are 1.

### Next arithmetic target

Study the three pairwise-coprime scale factors and the residual factor \(h_0\) through the six cross-compatibility equations, especially their prime-adic valuations at primes dividing \(h_xh_yh_z\) and at primes dividing \(h_0\). The common-hypotenuse formulation makes the prime support explicit and avoids committing to a finite list of parameter fibers.

## References

- Tim S. Roberts, [Some constraints on the existence of a perfect cuboid](https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf), *Australian Mathematical Society Gazette* (2010). The paper proves, among other constraints, that all prime factors of the space diagonal are \(1\pmod4\).
- René Peschmann, [Quartic reductions and elliptic obstructions for perfect Euler bricks](https://arxiv.org/abs/2604.09328) (2026), for a different two-Euclid-pair reduction and the residual genus-3 square-value problem.
- Stéphane Yelle, [An Elementary Obstruction to the Existence of a Perfect Cuboid](https://arxiv.org/abs/2602.00239) (2026). Its arXiv version explicitly presents exploratory gluing strategies and does **not** claim a global impossibility proof.


## 7. Divisibility constraints carried by the scaling factors

The gcd identity gives more than a convenient normalization. Since
\[
h_x\mid x,\quad h_x\mid D,\quad h_x=\gcd(D,u),
\]
we also have \(h_x\mid u\), and therefore
\[
\boxed{h_x^2\mid y^2+z^2.}
\]
Likewise,
\[
h_y^2\mid x^2+z^2,\qquad
h_z^2\mid x^2+y^2.
\]
Furthermore, \(\gcd(h_x,yz)=\gcd(h_y,xz)=\gcd(h_z,xy)=1\). For example, if a prime divided both \(h_x\) and \(y\), it would divide \(D,x,y\), hence also \(z\), contradicting primitive edges.

Consequently the following are *simultaneous* square-root congruences:
\[
\begin{aligned}
(yz^{-1})^2&\equiv -1\pmod {h_x^2},\\
(xz^{-1})^2&\equiv -1\pmod {h_y^2},\\
(xy^{-1})^2&\equiv -1\pmod {h_z^2}.
\end{aligned}
\]
The inverses exist by the coprimality just proved. These congruences are not additional independent conditions once the original Pythagorean equations are imposed, but they isolate exactly where the scale factors sit: each is a modulus on which a *different ratio of the other two edges* is a square root of -1.

At an odd prime \(p\mid h_x\), write \(\alpha=v_p(D)\), \(\beta=v_p(x)\), and \(\gamma=v_p(u)\). From \(x^2+u^2=D^2\), if \(\beta\ne\gamma\), the nonarchimedean valuation of the left side is \(2\min(\beta,\gamma)\), so
\[
\min(\beta,\gamma)=\alpha.
\]
If \(\beta=\gamma\), the two terms can cancel p-adically; this is precisely the exceptional regime that must not be discarded. In particular, one cannot assume that \(v_p(x)=v_p(u)=v_p(D)\). The exact gcd identity only says
\[
\min(\alpha,\beta)=\min(\alpha,\gamma).
\]

**Possible next step:** use the pairwise coprime moduli \(h_x^2,h_y^2,h_z^2\) and the three inverse-square congruences together with the Euclidean parameter equations. A valid descent would need to control the equal-valuation cancellation case as well as primes dividing the residual factor \(h_0\); simply assuming primitive face triples would miss it.


## 8. Exact valuation split at a prime of a scale factor

Fix an odd prime \(p\mid h_x\), and put
\[
\alpha=v_p(D),\qquad
\beta=v_p(x),\qquad
\gamma=v_p(u),\qquad
\delta=v_p(h_x).
\]
By the gcd identity,
\[
\delta=\min(\alpha,\beta)=\min(\alpha,\gamma).
\]
There are exactly two regimes.

**Regime A: \(\delta<\alpha\).** The two minima force
\[
\beta=\gamma=\delta.
\]
Write
\[
x=p^\delta X,\quad u=p^\delta U,\quad D=p^\delta H.
\]
Then \(p\nmid XU\), \(v_p(H)=\alpha-\delta\), and
\[
X^2+U^2=H^2.
\]
In particular,
\[
\boxed{(XU^{-1})^2\equiv-1\pmod {p^{2(\alpha-\delta)}}.}
\]
At the same time, since \(u^2=y^2+z^2\) and \(p\nmid yz\),
\[
\boxed{(yz^{-1})^2\equiv-1\pmod {p^{2\delta}}.}
\]
Thus the exponent \(\alpha\) is split into two complementary exponents \(\delta\) and \(\alpha-\delta\), with square roots of \(-1\) arising from two different edge ratios. The congruence modulo \(p^0=1\) is understood as vacuous when \(\delta=0\).

**Regime B: \(\delta=\alpha\).** Here \(p^\alpha\mid x,u,D\). The reduced triple
\[
(x/p^\alpha)^2+(u/p^\alpha)^2=(D/p^\alpha)^2
\]
has a \(p\)-unit hypotenuse. At least one of its two legs is a \(p\)-unit: if both were divisible by \(p\), its left side would be divisible by \(p^2\), while its right side is a unit. The other reduced leg may or may not be divisible by \(p\). Independently, \(p^{2\alpha}\mid y^2+z^2\), so
\[
(yz^{-1})^2\equiv-1\pmod {p^{2\alpha}}.
\]

The two regimes are exhaustive. In particular, the tempting simplification “the residual exponent in \(D/h_x\) is always zero” is false: Regime A allows \(p\mid h_x\) and \(p\mid h_0\) simultaneously. Conversely, when \(p\nmid h_xh_yh_z\), the prime lies wholly in the residual part and each of the three common-hypotenuse triples gives a square-root-of-\(-1\) congruence modulo \(p^{2\alpha}\).

This is a local structural lemma, not yet a contradiction. Its potential use is to couple the two complementary root congruences with the Euclidean identities
\[
m_1^2+n_1^2=D/h_x,\qquad
x/h_x=2m_1n_1,\qquad
u/h_x=m_1^2-n_1^2.
\]
A descent based on \(p\)-adic valuations must preserve both regimes and their boundary cases.

## 9. Established restriction on the prime factorization of \(D\)

Korec proved that the body diagonal of a perfect rational cuboid is neither a prime power nor a product of two primes. The original result is Theorem 5.1 of I. Korec, “Lower bounds for perfect rational cuboids,” *Mathematica Slovaca* 42 (1992), 565–582. Its proof uses a finite computation as part of the paper's lower-bound programme; this is an established published theorem, not a result of the present note.

Combined with the prime-divisor restriction in §5, it follows that the space diagonal is not a prime power and is not squarefree with exactly two prime factors. In particular, its prime factorization has at least two distinct prime divisors and at least three prime factors counted with multiplicity. This does **not** imply three distinct prime divisors: the shape \(p^2q\) is a genuine next case.

The common-hypotenuse factorization \(D=h_0h_xh_yh_z\) offers a way to organize these primes by their edge support. For any prime \(p\mid D\), it divides at most one of \(h_x,h_y,h_z\); if it divides none, it occurs in the residual part. The valuation split in this section describes the case where it divides one scale factor and may also divide the residual part.

Reference: I. Korec, [Lower bounds for perfect rational cuboids](https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf), *Mathematica Slovaca* 42 (1992), 565–582, especially Theorem 5.1.


## 10. Gaussian-prime state of the three common-hypotenuse triples

The local valuation split can be encoded exactly in the Gaussian integers. Fix a prime \(p\mid D\), write \(e=v_p(D)\), and choose a Gaussian prime \(\pi\) with \(p=\pi\bar\pi\). Set
\[
T_x=x+iu,\qquad T_y=y+iv,\qquad T_z=z+iw.
\]
For each \(j\in\{x,y,z\}\), define
\[
A_j=v_\pi(T_j),\qquad B_j=v_{\bar\pi}(T_j),\qquad
\delta_j=v_p(h_j).
\]
Because \(T_j\bar T_j=D^2\), and because divisibility of \(T_j\) by the rational integer \(p^k=\pi^k\bar\pi^k\) is equivalent to divisibility of both integer coordinates by \(p^k\), we obtain
\[
\boxed{A_j+B_j=2e,\qquad \min(A_j,B_j)=\delta_j.}
\]
Equivalently,
\[
\boxed{\{A_j,B_j\}=\{\delta_j,2e-\delta_j\}.}
\]
This includes the balanced case \(\delta_j=e\), where \(A_j=B_j=e\).

The pairwise-coprimality theorem for \(h_x,h_y,h_z\) says that at most one of \(\delta_x,\delta_y,\delta_z\) is positive. Thus the local Gaussian state at every prime \(p\mid D\) has this form:

- either all three triples are fully polarized, with exponent pairs \((0,2e)\) or \((2e,0)\);
- or exactly one triple has a partially balanced pair \((\delta,2e-\delta)\), with \(1\leq\delta\leq e\), while the other two remain fully polarized.

The choice of which coordinate of each ordered pair receives the larger exponent depends on the chosen Gaussian prime \(\pi\); conjugating \(\pi\) reverses all orientations. The unordered exponent-pair statement is canonical.

This gives a compact prime-by-prime encoding of the common-hypotenuse factorization, retaining the possibility that a prime divides both one edge's scale factor and the residual factor. It is a local classification only: the three cross-relations \(u^2=y^2+z^2\), \(v^2=x^2+z^2\), and \(w^2=x^2+y^2\) still have to be imposed globally. A proof of nonexistence would need to show that no collection of these local states can satisfy all three relations simultaneously.


## 11. Additional formalized restrictions from an independent Lean project

A separate public Lean 4 development, [yachi/lean-playground](https://github.com/yachi/lean-playground), contains proof files for two further restrictions:

1. **No edge is a product of powers of at most two distinct primes.** Its `EdgeTwoPrimes.lean` states that every edge has at least three distinct prime factors, with no primitivity assumption. The file gives a proof based on the three Pythagorean relations containing a fixed edge and a residual Diophantine equation.
2. **No face diagonal is a prime power.** Its `DiagonalPrimePower.lean` proves this for every face diagonal, again without assuming primitivity.

In the notation of this note, the first restriction applies to each of \(x,y,z\), and the second to each of \(u,v,w\). These are stronger than the basic common-hypotenuse gcd constraints and should be included in any eventual global descent. In particular, none of the three Euclidean parameterizations may produce a face diagonal that is a prime power.

The Lean source is a machine-checkable proof artifact, but this project has not been built or independently checked as part of the present repository update. I therefore record these as externally formalized results and do not claim to have independently verified their compilation here.

- [EdgeTwoPrimes.lean](https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/EdgeTwoPrimes.lean)
- [DiagonalPrimePower.lean](https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/DiagonalPrimePower.lean)
- [PrimeSupport.lean](https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/PrimeSupport.lean), which gives a complete local prime-support classification for the seven lengths.

These restrictions still do not solve the global problem: they constrain the prime support of individual lengths, but do not yet force incompatible supports across all six Pythagorean relations.


## 12. The 2-adic signature of the three even common-hypotenuse legs

Relabel the primitive cuboid so that \(x,y\) are even and \(z\) is odd. Then \(w\) is even, while \(u,v,D\) are odd, and the three even legs of the common-hypotenuse triples
\[
(x,u,D),\qquad (y,v,D),\qquad (z,w,D)
\]
are exactly \(x,y,w\). They satisfy the internal Pythagorean relation
\[
x^2+y^2=w^2.
\]

For any positive integers \(X,Y,Z\) with \(X^2+Y^2=Z^2\), put \(a=v_2(X)\), \(b=v_2(Y)\), and suppose \(a\leq b\). Then
\[
\boxed{b\geq a+2,\qquad v_2(Z)=a.}
\]
Indeed, if \(b=a\), division by \(2^{2a}\) gives two odd squares whose sum is \(2\pmod 8\), impossible for a square. If \(b=a+1\), the reduced sum is \(1+4\pmod 8\), also impossible. Thus \(b\geq a+2\); after division by \(2^{2a}\), the sum is \(1\pmod 8\), so the reduced hypotenuse is odd and \(v_2(Z)=a\).

Applying this to \(x^2+y^2=w^2\) yields the exact pattern
\[
\boxed{\{v_2(x),v_2(y),v_2(w)\}=\{r,r,s\},\quad s\geq r+2,}
\]
where the two entries equal to \(r\) are one of the edges and the face diagonal \(w\). In particular, it is not possible for the two even edges to have equal 2-adic valuation.

This translates directly into the Euclidean parameters of §4. Since \(D,h_x,h_y,h_z\) are odd and
\[
x/h_x=2m_1n_1,\quad y/h_y=2m_2n_2,\quad w/h_z=2m_3n_3,
\]
we have
\[
\boxed{\{v_2(m_1n_1),v_2(m_2n_2),v_2(m_3n_3)\}
=\{q,q,r'\},\quad r'\geq q+2.}
\]
More precisely, if \(v_2(x)<v_2(y)\), then
\[
v_2(m_1n_1)=v_2(m_3n_3),\qquad
v_2(m_2n_2)\geq v_2(m_1n_1)+2,
\]
and the symmetric statement holds if \(v_2(y)<v_2(x)\). Because each Euclid pair is coprime and of opposite parity, the valuation of its product is exactly the valuation of its unique even member.

This is an unrestricted necessary condition on the three Euclid pairs. It is a genuine constraint on the full parameterization, but it does not by itself force a contradiction: the three even parameters can have precisely this valuation pattern. It is useful as a first gate before attempting odd-prime compatibility or a global descent. A closely related valuation gate is used in the recent fixed-factorization analysis of \(D=p^2q\), but the lemma above requires no factorization hypothesis on \(D\).


## 13. Modularly forced edge divisors

There is a simple local test that applies directly to the four square conditions. For a prime \(p\), let \(S_p\) be the set of quadratic residues modulo \(p\), including zero. If
\[
a=x^2,\quad b=y^2,\quad c=z^2\pmod p,
\]
then a perfect cuboid requires
\[
a,b,c,\ a+b,a+c,b+c,\ a+b+c\in S_p.
\]
Thus, if every unordered triple \(a,b,c\in S_p\) satisfying these four sum conditions contains zero, at least one edge is divisible by \(p\).

An exact enumeration gives the following small-prime results:

| Prime \(p\) | \(|S_p|\) | Number of admissible unordered residue triples | Conclusion |
|---:|---:|---:|---|
| 3 | 2 | 2 | \(3\mid xyz\) |
| 5 | 3 | 4 | \(5\mid xyz\) |
| 7 | 4 | 7 | \(7\mid xyz\) |
| 11 | 6 | 11 | \(11\mid xyz\) |
| 19 | 10 | 28 | \(19\mid xyz\) |

For \(p=7\), the complete admissible list is
\[
(0,0,0),(0,0,1),(0,0,2),(0,0,4),
(0,1,1),(0,2,2),(0,4,4).
\]
Every triple contains zero. This confirms Roberts's divisibility conclusion, while correcting a minor omission in the list printed in his proof: \((0,1,1)\) also satisfies all four square-residue conditions. The omission does not affect the theorem's conclusion.

The corresponding enumeration for \(p=19\) has 28 admissible unordered triples; all contain zero. This independently verifies the modular conclusion stated by Roberts for 19. The 3-, 5-, and 11-divisibility restrictions are also included in Roberts's discussion of previously known constraints.

I added [forced_edge_divisors_modular_scan.py](forced_edge_divisors_modular_scan.py), a standard-library script that performs the exact residue test for every prime up to a requested bound using integer bitsets. Running it with the default limit 5000 returns exactly
\[
\boxed{3,5,7,11,19.}
\]
This last statement is a **bounded computational observation**, not a theorem that no larger prime can pass the same test. The five individual divisibility conclusions are exact: they follow from exhaustive enumeration of the finite residue sets for those five primes.

The forced primes need not divide the same edge. Since the cuboid is primitive, no prime can divide all three edges, but this local argument alone does not determine how the five primes are distributed among the three edges. That allocation problem is a possible bridge to the pairwise-coprime scale factors \(h_x,h_y,h_z\), although the forced-edge primes need not divide \(D\).

Reference for the 7- and 19-divisibility theorems and the cited earlier 3-, 5-, and 11-divisibility constraints: Tim S. Roberts, [Some constraints on the existence of a perfect cuboid](https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf), *Australian Mathematical Society Gazette* (2010), pp. 29–31.


## 14. A stopping criterion for the residue-only prime search

The residue test in §13 has a clear mathematical ceiling. Modulo 13, the nonzero quadratic residues
\[
S_{13}=\{1,3,4,9,10,12\}
\]
contain the triple
\[
(a,b,c)=(1,3,9).
\]
Its three pair sums and total sum are
\[
a+b=4,\quad a+c=10,\quad b+c=12,\quad a+b+c=0\pmod {13},
\]
all quadratic residues. Thus the four square conditions are compatible modulo 13 with none of \(x,y,z\) divisible by 13. This is an explicit local counterexample to any claim that the elementary quadratic-residue test forces 13 to divide an edge.

For comparison, exact enumeration gives 18 admissible unordered triples modulo 13, and the displayed one is among the nine with all entries nonzero. Modulo 17 there are 45 admissible unordered triples, including \((1,1,15)\), also with no zero entry. These examples show why continuing the prime scan is not a promising route to a global theorem: already at 13 the local obstruction disappears, and it does not reappear at 17.

**Research decision:** do not spend further effort extending the one-prime quadratic-residue scan. It has recovered known small-prime divisibility constraints, but the local conditions quickly admit nonzero edge-square residues. To make progress, a future modular argument must couple different primes or incorporate stronger information (for example, the exact gcd/valuation structure of the three Pythagorean triples); another larger finite list of primes would not be meaningful progress.


## 15. Cross-face sign compatibility at a prime supported on one edge

The Gaussian encoding in §10 can be tested against the cross-face equations locally. Fix an odd prime \(p\mid h_x\), and write \(e=v_p(D)\), \(\delta=v_p(h_x)\). Pairwise coprimality gives \(p\nmid h_yh_z\), and the primitive-edge argument gives \(p\nmid yz\). In particular,
\[
p^\delta\mid x,u,\qquad p^\delta\mid D.
\]
The three cross-face equations imply
\[
v^2=x^2+z^2\equiv z^2\pmod {p^{2\delta}},\qquad
w^2=x^2+y^2\equiv y^2\pmod {p^{2\delta}},
\]
and
\[
u^2=y^2+z^2\equiv0\pmod {p^{2\delta}}.
\]
Since \(p\nmid yz\), these give sign choices
\[
v\equiv\varepsilon z\pmod {p^{2\delta}},\qquad
w\equiv\kappa y\pmod {p^{2\delta}},
\]
where \(\varepsilon,\kappa\in\{+1,-1\}\) (the two roots of each unit square congruence are distinct for odd p). Also, after choosing a square root \(r\) of \(-1\) modulo \(p^{2\delta}\), the last congruence gives
\[
y\equiv\eta r z\pmod {p^{2\delta}}
\]
for some \(\eta\in\{+1,-1\}\).

Now evaluate the Gaussian coordinates at the two roots \(i= r\) and \(i=-r\). Modulo \(p^{2\delta}\),
\[
\begin{array}{ll}
T_y(r)=y+rv\equiv rz(\eta+\varepsilon),&
T_y(-r)=y-rv\equiv rz(\eta-\varepsilon),\\
T_z(r)=z+rw\equiv z(1-\kappa\eta),&
T_z(-r)=z-rw\equiv z(1+\kappa\eta).
\end{array}
\]
Thus exactly one of the two prime-ideal evaluations of \(T_y\) vanishes modulo \(p^{2\delta}\), and exactly one of those of \(T_z\) vanishes. This is consistent with the polarized Gaussian exponent pairs for \(T_y,T_z\), since \(p\nmid h_yh_z\): their exponent pairs are \((0,2e)\) or \((2e,0)\). The sign choices determine which prime ideal receives the exponent \(2e\).

**What this does and does not establish.** This is a genuine cross-face compatibility check: it identifies the Gaussian orientation of the two triples not supported on \(h_x\) in terms of the signs in the three face congruences. But it gives no contradiction. All four choices of \((\varepsilon,\kappa)\) are algebraically allowed, and the lower bound \(2\delta\) on the vanishing evaluations is compatible with their total valuation \(2e\) because \(\delta\leq e\). In particular, this local calculation does not prove that the Gaussian orientations at different primes are globally incompatible.

The useful next question is whether the sign choices can be lifted coherently beyond \(p^{2\delta}\) while satisfying the exact integer equations, not merely their reductions. Any claimed obstruction must use more than the first Hensel-level sign information recorded here.


## 16. Literature audit: the Gaussian/common-hypotenuse route is already developed

A literature search on 2026-12-09 found a close and substantially more developed public research line. This changes the priority of the present investigation.

### 16.1 Direct overlap: common hypotenuse, Gaussian prime states, and 2-adic gates

The November 2026 manuscript *Which body diagonals a perfect cuboid can have: prime powers, products of two primes, and the 22 open orbits of \(p^2q\)* explicitly uses the same structural reformulation: the three edges and three face diagonals are six legs of right triangles with common hypotenuse \(g\), and the three even legs themselves form a Pythagorean triple. It writes the prime factors as Gaussian splits \(p_i=\pi_i\bar\pi_i\), encodes representations by Gaussian divisors, and reduces the \(g=p^2q\) case to seven even-leg states and 105 possible internal Pythagorean relations. Conjugation of a Gaussian prime pairs the relations into 57 orbits.

Its §5.3 proves a detailed 2-adic valuation lemma for those seven Gaussian even-leg states and uses it to eliminate 20 additional orbits. The paper reports 35 of 57 orbits closed and 22 still open. It expressly does **not** claim that \(p^2q\) is impossible or that the unrestricted perfect-cuboid problem is solved.

This is very close to the direction pursued in §§10, 12 and 15 here. In particular:
- the Gaussian-prime allocation viewpoint is not new;
- the common-hypotenuse/internal-even-leg Pythagorean relation is not new;
- deriving 2-adic restrictions on the even legs and using them to filter candidate Pythagorean relations is not new;
- the explicit local sign congruences in §15 are a local reformulation of the same compatibility problem, not a demonstrated new obstruction.

The cited manuscript distinguishes the original research programme from a subsequent recomputation. Its authorship/contribution statement attributes the seven-state system and 2-adic gate to the programme, and the orbit-by-orbit checking/corrections to the recomputation. The public page reports that the 22 remaining \(p^2q\) orbits are an exact open frontier for that case.

### 16.2 A related higher-multiplicity family

A public 21 November 2026 package, *Perfect Cuboid × PITC — R19*, addresses the selected family \(g=p^2q^2\). Its summary reports 12 Gaussian even-leg states, 660 directed Pythagorean relations, 344 conjugacy orbits and 179 full classes. It reports eliminating 159 classes through prime-valuation and 2-adic gates, while the remaining 20 classes inherit descent claims from earlier rounds. The package explicitly says it does not establish the unrestricted problem and that the 179/179 subfamily claim is still a proof candidate requiring full mathematical review. The hosting page further says it has not itself rerun or reviewed the package.

This is evidence that the same general Gaussian-state/valuation programme has been extended beyond \(p^2q\), but its stated verification boundary must be respected.

### 16.3 Other relevant literature

- W. J. A. Colman's 1994 paper, *A Perfect Cuboid in Gaussian Integers*, constructs perfect cuboids over Gaussian integers. It is an early use of Gaussian-integer parametrization in a related setting, but it is not a proof about positive integer perfect cuboids and does not appear to contain the present common-hypotenuse prime-allocation descent.
- Chris Busenhart, Lorenz Halbeisen, Norbert Hungerbühler and Oliver Riesen (2021), *On primitive solutions of the Diophantine equation \(x^2+y^2=M\)*, gives explicit Gaussian-integer formulas for primitive representations when \(M\) is a product of powers of primes congruent to 1 modulo 4. This is background for the Gaussian representation step, not a cuboid compatibility theorem.
- Stéphane Yelle's February 2026 arXiv preprint, *An Elementary Obstruction to the Existence of a Perfect Cuboid*, studies common-face gluing through triangular remainders and divisibility propagation, explicitly avoiding Gaussian factorization. Its abstract may sound stronger, but the text says it is exploratory and does not claim a definitive impossibility result; its conclusion is limited to the gluing strategies analyzed. It is a distinct formulation of the compatibility problem, not an established solution.

### 16.4 Research decision

Do not continue treating the general Gaussian-state framework, common-hypotenuse reduction, or basic 2-adic even-leg gate as a fresh route. The public \(p^2q\) manuscript already develops these in much greater depth and leaves 22 explicit orbits unresolved; the \(p^2q^2\) package pushes a similar programme further, with stated proof-boundary caveats.

The only potentially distinct part of our recent work is the particular scale-factor formulation \(D=h_0h_xh_yh_z\), its pairwise-coprime edge support, and the complementary local valuation split when \(p\mid h_x\) and \(p\mid h_0\). The literature search above does not establish that this exact bookkeeping is absent from the programme's source packages; absence from the summaries is not evidence of novelty. Before investing further, compare these formulas directly with the programme's underlying packages. If they translate into its existing seven-state orbits without adding a stronger invariant, stop this line rather than duplicate it.

**Status:** literature overlap established; novelty of the scale-factor refinement unestablished; no new global theorem obtained.


## 17. Novelty check on the scale-factor refinement

The scale-factor bookkeeping in §§2, 8 and 10 is not an independent Gaussian invariant. It is exactly the rational-prime content of each Gaussian integer already used in the common-hypotenuse method.

For example, let \(T_x=x+iu\), let \(p=\pi\bar\pi\), and put \(e=v_p(D)\). Then
\[
A_x=v_\pi(T_x),\qquad B_x=v_{\bar\pi}(T_x),\qquad A_x+B_x=2e.
\]
By unique factorization in \(\mathbb Z[i]\), both \(\pi^k\) and \(\bar\pi^k\) divide \(T_x\) exactly when the rational integer \(p^k\) divides both coordinates \(x,u\). Consequently
\[
\min(A_x,B_x)=v_p(\gcd(x,u))=v_p(h_x)=\delta_x.
\]
Thus
\[
\{A_x,B_x\}=\{\delta_x,2e-\delta_x\}
\]
is simply the Gaussian-prime form of the gcd scale factor. The same holds cyclically. The residual exponent in \(h_0\) is just \(e-\delta_x-\delta_y-\delta_z\), and at most one of the three \(\delta_j\) is nonzero.

This identifies the §10 Gaussian state and the §8 valuation split with the ordinary local factorization of the Gaussian representation. The two complementary exponents in §8 do not constitute a new independent constraint: they are the two sides of the same pair \((\delta,2e-\delta)\). Likewise, the sign information in §15 is the local choice of which conjugate Gaussian prime carries the larger exponent, expressed through the three face equations.

**Conclusion of the audit:** the scale factors are useful notation and the proofs in §§2 and 8 are valid elementary bookkeeping, but the current work has not found an invariant beyond the Gaussian prime allocation framework already used in the cited common-hypotenuse programme. There is no justification for claiming novelty or continuing this route as though its central mechanism were new. Further work on it is warranted only if a concrete argument resolves at least one of the published open relation classes or applies uniformly without fixing a factorization type of \(D\).
