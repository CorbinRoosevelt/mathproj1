# M-191 — Pairwise-coprime squarefree kernels dividing the body diagonal

**Status:** unconditional necessary theorem for a hypothetical primitive perfect cuboid in the standard parity normalization. It is a structural restriction, not a contradiction.

## 1. Three square products

Use M-189's gap variables, with \(D=\alpha+2b+2c+2h\), \(Y=y/2\), \(Z=z/2\). The three edge-square equations can be written
\[
x^2=\alpha(2D-\alpha),\qquad
Y^2=b(D-b),\qquad
Z^2=c(D-c). \tag{1}
\]
Also
\[
h^2=\alpha(b+c)+2bc,\qquad
\gcd(\alpha,b,c)=1. \tag{2}
\]
The joint gcd follows because a prime dividing \(\alpha,b,c\) divides \(x,Y,Z\), hence all three edges. No pairwise coprimality is assumed.

Let \(\delta_\alpha,\delta_b,\delta_c\) be the positive squarefree kernels of \(\alpha,b,c\). From (1), the squarefree kernels of the two factors in each product agree:
\[
\operatorname{sf}(\alpha)=\operatorname{sf}(2D-\alpha)=\delta_\alpha,
\]
\[
\operatorname{sf}(b)=\operatorname{sf}(D-b)=\delta_b,\qquad
\operatorname{sf}(c)=\operatorname{sf}(D-c)=\delta_c. \tag{3}
\]

## 2. No prime \(3\bmod4\) occurs in any kernel

Let \(p\equiv3\pmod4\) be odd.

If \(p\mid\alpha\) and \(p\mid2D-\alpha\), then
\[
h\equiv-(b+c)\pmod p,\qquad h^2\equiv2bc\pmod p.
\]
Hence \(b^2+c^2\equiv0\pmod p\). Neither \(b\) nor \(c\) can vanish modulo \(p\): if, say, \(p\mid b\), the two displayed congruences force \(p\mid h,c\), contradicting \(\gcd(\alpha,b,c)=1\). Thus \(-1\) would be a square modulo \(p\), impossible.

If \(p\mid b\) and \(p\mid D-b\), then
\[
\alpha+2c+2h\equiv0\pmod p,\qquad h^2\equiv\alpha c\pmod p.
\]
Neither \(\alpha\) nor \(c\) can vanish modulo \(p\), since either vanishing, together with these equations, forces both to vanish and contradicts (2). Squaring the first congruence and using the second gives
\[
\alpha^2+4c^2\equiv0\pmod p,
\]
again making \(-1\) a square. The argument for \(p\mid c,D-c\) is symmetric.

Therefore no prime \(p\equiv3\pmod4\) can divide both factors in any product in (1). Since each product is a square, every such prime has even valuation in each of \(\alpha,b,c\). Also \(D\) is odd, so \(D-b,D-c\) are odd; (1) then forces \(v_2(b)\) and \(v_2(c)\) to be even. Thus
\[
\delta_\alpha,\delta_b,\delta_c
\quad\text{are odd and have only prime factors }p\equiv1\pmod4. \tag{4}
\]
In particular, each of \(\alpha,b,c\) is a sum of two squares.

## 3. The three squarefree kernels are pairwise coprime

Suppose an odd prime \(p\) divides both \(\delta_\alpha\) and \(\delta_b\). Then \(p\mid\alpha,b\), and (2) gives \(p\mid h\). By the joint gcd condition, \(p\nmid c\). Consequently
\[
2D-\alpha=\alpha+4(b+c+h)\equiv4c\not\equiv0\pmod p,
\]
\[
D-b=\alpha+b+2c+2h\equiv2c\not\equiv0\pmod p.
\]
The first two square products in (1) then force \(v_p(\alpha)\) and \(v_p(b)\) to be even, contradicting \(p\mid\delta_\alpha\delta_b\).

The same argument with \((\alpha,c)\) shows
\(\gcd(\delta_\alpha,\delta_c)=1\).

If \(p\mid\delta_b,\delta_c\), then \(p\mid b,c\), so (2) gives \(p\mid h\), while the joint gcd condition gives \(p\nmid\alpha\). Hence
\[
D-b\equiv D-c\equiv\alpha\not\equiv0\pmod p.
\]
The last two square products in (1) force \(v_p(b)\) and \(v_p(c)\) even, again a contradiction.

Since none of the kernels is even, this proves
\[
\boxed{\gcd(\delta_\alpha,\delta_b)=
\gcd(\delta_\alpha,\delta_c)=
\gcd(\delta_b,\delta_c)=1.} \tag{5}
\]

## 4. A squarefree product divides \(D\)

By (3), \(\delta_\alpha\) divides both \(\alpha\) and \(2D-\alpha\), hence divides \(2D\). It is odd, so \(\delta_\alpha\mid D\). Likewise,
\[
\delta_b\mid b,\ D-b\quad\Longrightarrow\quad\delta_b\mid D,
\]
\[
\delta_c\mid c,\ D-c\quad\Longrightarrow\quad\delta_c\mid D.
\]
Together with pairwise coprimality (5),
\[
\boxed{\delta_\alpha\delta_b\delta_c\mid D.} \tag{6}
\]
The three factors on the left are pairwise-coprime, odd, squarefree integers whose prime divisors are all \(1\bmod4\).

## 5. A normalized three-sum-of-two-squares system

Write
\[
\alpha=\delta_\alpha a_1^2,\quad
b=\delta_b b_1^2,\quad
c=\delta_c c_1^2.
\]
By (3), there are positive integers \(a_2,b_2,c_2\) such that
\[
2D-\alpha=\delta_\alpha a_2^2,\quad
D-b=\delta_b b_2^2,\quad
D-c=\delta_c c_2^2.
\]
Since the three \(\delta\)'s are pairwise coprime and their product divides \(D\), write
\[
D=\delta_\alpha\delta_b\delta_c D_0.
\]
The three equations in (1) now give the exact system
\[
a_1^2+a_2^2=2\delta_b\delta_c D_0,
\]
\[
b_1^2+b_2^2=\delta_\alpha\delta_c D_0,
\qquad
c_1^2+c_2^2=\delta_\alpha\delta_b D_0, \tag{7}
\]
and the edges are
\[
x=\delta_\alpha a_1a_2,\qquad
Y=\delta_b b_1b_2,\qquad
Z=\delta_c c_1c_2. \tag{8}
\]
Thus the squarefree factors attached to the three edges are pairwise coprime and appear in a crossed pattern in three sums of two squares. No coprimality is asserted for the six auxiliary coordinates \(a_1,a_2,b_1,b_2,c_1,c_2\).

## 6. Prime allocation across edges and face diagonals

The divisibilities above have a direct geometric meaning:
\[
\delta_\alpha\mid\gcd(D,x,u),\qquad
\delta_b\mid\gcd(D,y,v),\qquad
\delta_c\mid\gcd(D,z,w). \tag{9}
\]
For example, if \(p\mid\delta_\alpha\), then \(p\mid\alpha,2D-\alpha\), hence \(p\mid D,x,u\). It cannot divide \(y\) or \(z\), since \(p\mid D,x\) together with either one would force all three edges divisible by \(p\). It cannot divide \(v\) or \(w\), since \(p\mid x,v\) forces \(p\mid z\), while \(p\mid x,w\) forces \(p\mid y\), again contradicting primitive edges. The other two cases are symmetric.

Thus each prime in \(\delta_\alpha\delta_b\delta_c\) is assigned to exactly one edge and its opposite face diagonal:
\[
\delta_\alpha\delta_b\delta_c\mid D,\qquad
\delta_\alpha\delta_b\delta_c\mid xyz,\qquad
\delta_\alpha\delta_b\delta_c\mid uvw. \tag{10}
\]
The three prime supports are disjoint.

## 7. What this does and does not give

The system (7) is a more structured target than the original gap equations: the three coefficients \(\delta_\alpha,\delta_b,\delta_c\) are pairwise coprime, odd, squarefree, and supported on primes \(1\bmod4\). The remaining challenge is to use the shared \(D_0\) and the original Pythagorean face relations to force an incompatibility.

This is a genuine consequence of all three edge-square conditions simultaneously. It replaces the invalid pairwise-coprimality claim about \(\alpha,b,c,h\) with a valid pairwise-coprimality theorem about their squarefree kernels. It does not force any \(\delta\) to exceed \(1\), and it does not contradict the existence of \(D\).

**No descent or proof of nonexistence is claimed.**
