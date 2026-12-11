# Nine-triangle cubic hypotenuse law and diagonal-prime valuation conservation

**Date:** 2026-12-11  
**Claim:** M-121  
**Status:** exact synthesis theorem for every hypothetical primitive perfect cuboid with integral body diagonal. The theorem couples all three face, all three body-diagonal, and all three matching-derived primitive Pythagorean triangles. Its primewise diagonal profile is sharper than the six-triangle isolation statement M-119. It is not a nonexistence theorem.

## 1. The nine primitive triangles

Let \(A,B,C\) be the edges of a hypothetical primitive perfect cuboid, normalized by \(\gcd(A,B,C)=1\), with \(E,F,G\) its face diagonals, and \(D\) its integral body diagonal:
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,\quad
D^2=A^2+B^2+C^2.
\]
Set
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\quad Q=q_Aq_Bq_C.
\]
The six physical atoms are pairwise coprime.

There are three face triangles, with primitive hypotenuses
\[
F_v=E/v,\qquad F_u=F/u,\qquad F_e=G/e.
\]
There are three body-diagonal triangles, with primitive hypotenuses
\[
H_A=D/q_A,\qquad H_B=D/q_B,\qquad H_C=D/q_C.
\]
Finally, the three matching-derived triangles
\[
(AD,BC,EF),\quad (BD,AC,EG),\quad (CD,AB,FG)
\]
have primitive hypotenuses
\[
h_A=\frac{EF}{uvq_Bq_C},\quad
h_B=\frac{EG}{veq_Aq_C},\quad
h_C=\frac{FG}{ueq_Aq_B}.
\]
These are all primitive Pythagorean triangles after division by their exact leg gcds.

Define the positive integers from M-116
\[
x_E=\frac{E}{vq_C},\qquad
x_F=\frac{F}{uq_B},\qquad
x_G=\frac{G}{eq_A},\qquad
Z=x_Ex_Fx_G=\frac{EFG}{uveQ}.
\]
Then
\[
F_v=q_Cx_E,\quad F_u=q_Bx_F,\quad F_e=q_Ax_G,
\]
and
\[
h_A=x_Ex_F,\quad h_B=x_Ex_G,\quad h_C=x_Fx_G.
\]

## 2. Theorem (M-121)

Let \(\mathcal H_9\) be the multiset of the nine primitive hypotenuses
\[
\left\{
\frac Ev,\frac Fu,\frac Ge,\frac D{q_A},\frac D{q_B},\frac D{q_C},
h_A,h_B,h_C
\right\}.
\]
Then
\[
\boxed{\prod_{H\in\mathcal H_9}H=(DZ)^3.}\tag{1}
\]
In particular, the product of all nine primitive hypotenuses is an integer cube.

Moreover, for every prime \(p\),
\[
\boxed{\sum_{H\in\mathcal H_9}v_p(H)
=3v_p(D)+3v_p(Z).}\tag{2}
\]
M-116 gives \(\gcd(D,Z)=1\). Thus the prime support splits disjointly into a body-diagonal part and a matching-square-root part: if \(p\mid D\), the sum in (2) is exactly \(3v_p(D)\); if \(p\mid Z\), it is exactly \(3v_p(Z)\); otherwise it is zero.

### Diagonal-prime conservation law

For every odd prime \(p\mid D\), write \(d=v_p(D)\). Then:

1. \(p\) divides none of the three matching-derived hypotenuses \(h_A,h_B,h_C\).
2. If \(p\) has singleton physical support \(\{D\}\), it divides exactly the three body hypotenuses \(H_A,H_B,H_C\), each to exponent \(d\), and divides no face hypotenuse.
3. Otherwise its physical support is one diagonal atom \(XD\), for a unique \(X\in\{A,B,C\}\). Put \(x=v_p(X)\). Then \(x\ne d\), and among the three face hypotenuses exactly the one opposite the atom \(q_X\) is divisible by \(p\), to exponent \(\min(x,d)\). The two body hypotenuses \(H_Y,H_Z\) for \(Y,Z\ne X\) have exponent \(d\), while
   \[
   v_p(H_X)=\max(d-x,0).
   \]
   Consequently
   \[
   \boxed{
   v_p(F_X)+v_p(H_X)=d,\qquad
   v_p(F_X)+v_p(H_A)+v_p(H_B)+v_p(H_C)=3d,
   }\tag{3}
   \]
   where \(F_A=G/e,\ F_B=F/u,\ F_C=E/v\).

In particular, a diagonal prime divides exactly three or four of the nine primitive hypotenuses:
- exactly three when \(x>d\), with occupancy consisting of one face hypotenuse and the two non-\(X\) body hypotenuses;
- exactly four when \(d>x\), with occupancy consisting of one face hypotenuse and all three body hypotenuses.

The matching-derived block is always \(p\)-free. The face contribution exactly compensates for the part of the \(X\)-body hypotenuse removed by the physical gcd \(q_X\).

## 3. Proof

The exact pairwise factorization from M-116 gives
\[
h_Ah_Bh_C=(x_Ex_F)(x_Ex_G)(x_Fx_G)=Z^2.
\]
The face-hypotenuse product is
\[
\frac Ev\frac Fu\frac Ge
=(q_Cx_E)(q_Bx_F)(q_Ax_G)=QZ.
\]
The body-hypotenuse product is
\[
H_AH_BH_C
=\frac{D^3}{Q}.
\]
Multiplying these three identities proves
\[
\prod_{H\in\mathcal H_9}H
=(QZ)\left(\frac{D^3}{Q}\right)Z^2
=D^3Z^3=(DZ)^3.
\]
Taking valuations proves (2).

For the diagonal-prime statement, \(D\) is odd in a primitive perfect cuboid. The M-116 coprimality \(\gcd(D,Z)=1\) implies that every \(p\mid D\) divides none of \(x_E,x_F,x_G\). Hence it divides none of \(h_A,h_B,h_C\).

The physical six-atom support theorem says that a prime dividing \(D\) has either singleton support \(\{D\}\) or support \(XD\) for exactly one \(X\in\{A,B,C\}\).

If the support is \(\{D\}\), then \(q_A,q_B,q_C\) and \(E,F,G\) are \(p\)-units. Thus all three face hypotenuses are \(p\)-units, while \(v_p(H_A)=v_p(H_B)=v_p(H_C)=d\). This proves item 2.

Now suppose the support is \(AD\); the other two cases follow by cyclic permutation. Put \(a=v_p(A)\). The support-parity theorem gives \(a+d\) odd, so \(a\ne d\). Since
\[
G^2=D^2-A^2,
\]
the two terms on the right have unequal valuations, and therefore
\[
v_p(G)=\min(a,d).
\]
As \(q_A=\gcd(A,G)\), it follows that
\[
v_p(q_A)=\min(a,d).
\]
Pairwise coprimality of the six physical atoms gives \(p\nmid q_Bq_Cuve\). Thus
\[
v_p(F_v)=v_p(E/v)=0,\quad
v_p(F_u)=v_p(F/u)=0,\quad
v_p(F_e)=v_p(G/e)=\min(a,d).
\]
The body hypotenuses satisfy
\[
v_p(H_A)=d-\min(a,d)=\max(d-a,0),\quad
v_p(H_B)=v_p(H_C)=d.
\]
This proves the asserted face/body support and exponent formulas. Their sum is
\[
\min(a,d)+\max(d-a,0)+d+d=3d,
\]
and
\[
v_p(F_e)+v_p(H_A)=\min(a,d)+\max(d-a,0)=d.
\]
If \(a>d\), the own body hypotenuse is a unit and the occupancy is three; if \(d>a\), it is divisible and the occupancy is four. The strict inequality excludes any tie. This proves the theorem. \(\square\)

## 4. What is genuinely added beyond M-118 and M-119

M-118 couples only the three matching-derived and three body-diagonal hypotenuses:
\[
h_Ah_Bh_CH_AH_BH_C=(DZ)^2T.
\]
M-119 isolates primes of \(D\) from the matching block and gives their two-or-three occupancy inside the body block.

M-121 adds the omitted face-triangle block and proves two extra facts:
- the exact nine-factor product is a cube, not merely a squareclass statement;
- on a diagonal atom \(XD\), the unique face-hypotenuse valuation is exactly complementary to the \(X\)-body-hypotenuse valuation. This sharpens the six-hypotenuse two/three body occupancy to a three/four occupancy law across all nine triangles.

The conservation identity is not obtained by treating the three body Gaussian representations independently: it uses the exact physical atom attached to each face hypotenuse and the strict endpoint valuation comparison in \(G^2=D^2-A^2\) (or its cyclic analogues).

## 5. Prior-art comparison and novelty boundary

A targeted literature check searched for the nine primitive triangles, the exact normalized product in (1), the primewise \(3v_p(D)\) law, and the face/body complementary valuation formula (3). The primary sources inspected establish the standard seven cuboid lengths and their Pythagorean equations, the three body triangles sharing the body diagonal, Gaussian parametrizations of cuboids, and common-hypotenuse prime restrictions. I did not locate the nine-normalized-hypotenuse cube identity or the diagonal-prime face/body compensation law in those sources.

Relevant comparisons:
- Korec, *Lower bounds for perfect rational cuboids* (1992), especially the common-body-hypotenuse equations and prime restrictions: https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), Gaussian-integer parametrization of cuboid equations: https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Wolfram MathWorld, *Perfect Cuboid*, standard seven-length formulation: https://mathworld.wolfram.com/PerfectCuboid.html
- AMRAL, *Which body diagonals a perfect cuboid can have* (2026), common-hypotenuse/Gaussian prime-factor framework: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

This is a **candidate novel synthesis relative to the inspected corpus**, not an absolute priority claim. The proof is a short exact composition of M-116's pairwise matching factorization, M-117's body gcd lattice, and the physical six-atom support theorem. The contribution is the nine-triangle cubic invariant and its primewise face/body compensation profile, not a new Pythagorean parametrization or Gaussian UFD theorem. A broader MathSciNet/zbMATH, dissertation, and multilingual search remains outstanding.

## 6. Scope and limitations

- The theorem is conditional on a hypothetical primitive perfect cuboid with integral body diagonal; it does not assert that one exists.
- It is unconditional in the odd prime \(p\mid D\), with no Kummer rank or E1 hypothesis.
- It does not prove \(T\) is a square, prove E1, or rule out a perfect cuboid.
- The exact cube law is a strict synthesis of established repository theorems; it is not an independent obstruction.
- The primewise diagonal allocation uses the six-atom support theorem and the primitive-cuboid parity fact \(D\) odd.
- No statement about the distribution of primes dividing \(Z\) among the face and matching blocks is claimed beyond (2).

## 7. Dependencies

- M-116: THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md.
- M-117: FOUR_STAR_GAUSSIAN_ACTIVATION_THEOREM_2026-12-10.md.
- M-119: SIX_TRIANGLE_DIAGONAL_PRIME_ISOLATION_THEOREM_2026-12-11.md.
- Six-atom physical support theorem and pairwise coprimality of \(u,v,e,q_A,q_B,q_C\).
- The face/body cuboid equations displayed in Section 1.

\(\square\)
