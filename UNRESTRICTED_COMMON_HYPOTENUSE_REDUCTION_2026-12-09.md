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
