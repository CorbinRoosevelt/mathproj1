# The fixed ratio 3/5 is impossible

**Status:** proved by an exact reduction, an elementary factorization, and a hand-checkable 2-isogeny descent. No computer algebra is used.

## 1. Exact cuboid reduction

Suppose a perfect cuboid has one edge \(3k\) and space diagonal \(5k\). Its opposite face diagonal is \(4k\). Let the other edges be \(B=g a\), \(C=g b\), where \(g=\gcd(B,C)\) and \(\gcd(a,b)=1\). The opposite face equation gives
\[
a^2+b^2=H^2,\qquad H=4k/g\in\mathbb Z.
\]
If \(U,V\) are the other face diagonals, put \(M=4U/g\), \(N=4V/g\). Their squares are integers, so the rational-square lemma makes \(M,N\) integers. Substitution gives the exact equivalent system
\[
\boxed{
a^2+b^2=H^2,\qquad
M^2=25a^2+9b^2,\qquad
N^2=9a^2+25b^2,\qquad
\gcd(a,b)=1.
}\tag{1}
\]
Conversely, every positive integer solution of (1) gives a cuboid with edges \((3H,4a,4b)\) and space diagonal \(5H\).

Interchange \(a,b\) if necessary so that \(a\) is odd and \(b\) even. Then \(H\) is odd, and
\[
M^2+16b^2=25H^2,\qquad N^2+16a^2=25H^2. \tag{2}
\]

## 2. Factorization forces \(5\mid b\)

The two positive integers
\[
(5H-M)/2,\qquad (5H+M)/2
\]
have sum \(5H\) and product \(4b^2\). They are positive because \(M^2=25H^2-16b^2<25H^2\), and they have opposite parity because their sum is odd. Their common odd prime divisors can only be \(5\): if an odd prime \(q\ne5\) divides both, it divides \(5H,M\), and (2) then gives \(q\mid b\); hence \(q\mid H\), and \(H^2=a^2+b^2\) gives \(q\mid a\), contrary to \(\gcd(a,b)=1\).

Order these two factors as odd factor \(X\) and even factor \(Y\). Since \(XY=4b^2\), the preceding gcd property and the even valuation of \(4b^2\) imply
\[
X=e x^2,\qquad Y=4e y^2,\qquad e\in\{1,5\},
\]
for positive integers \(x,y\). Thus \(b=e xy\), with \(x\) odd and \(y\) even. Their sum is \(5H\), so
\[
5H=e(x^2+4y^2).
\]
If \(e=1\), the right side is \(1\pmod8\), while \(5H\equiv5\pmod8\), impossible. Therefore
\[
\boxed{5\mid b,\qquad b=5xy,\qquad H=x^2+4y^2.}\tag{3}
\]

Apply the same argument to the two factors \((5H-N)/2,(5H+N)/2\), whose product is \(4a^2\). Their common odd prime divisors can again only be \(5\). Their common squarefree part is therefore \(e'\in\{1,5\}\). But \(5\mid b\) and \(\gcd(a,b)=1\) imply \(5\nmid a\), so \(e'=1\). Ordering odd and even factors gives odd positive integers \(u,v\) with
\[
\boxed{a=uv,\qquad 5H=u^2+4v^2.}\tag{4}
\]

## 3. A second pair of squares

From (1), (3), and \(H^2=a^2+b^2\),
\[
a^2=(x^2+4y^2)^2-25x^2y^2
=(x^2-y^2)(x^2-16y^2). \tag{5}
\]
Also \(\gcd(x,y)=1\): a prime dividing both would divide \(H=x^2+4y^2\) and \(b=5xy\), hence \(a\), contradicting \(\gcd(a,b)=1\).

Put \(A=x^2-y^2\), \(B=x^2-16y^2\). Then
\[
AB=a^2,\qquad \gcd(A,B)\mid A-B=15y^2,
\]
and \(\gcd(A,y)=1\), so \(\gcd(A,B)\mid15\). The two factors have a common signed squarefree part \(d\) supported on \(3,5\). If \(5\mid d\), then \(25\mid AB=a^2\), so \(5\mid a\), impossible because \(5\mid b\) and \(\gcd(a,b)=1\). Thus \(d\in\{\pm1,\pm3\}\).

Since \(x\) is odd and \(y\) even,
\[
B\equiv1\pmod8,\qquad AB=a^2\equiv1\pmod8,
\]
so \(A\equiv1\pmod8\). Writing \(A=dR^2\), \(B=dS^2\) with \(R,S\) odd forces \(d\equiv1\pmod8\). Of \(\pm1,\pm3\), only \(d=1\) has that residue. Hence
\[
\boxed{x^2-y^2=R^2,\qquad x^2-16y^2=S^2}
\tag{6}
\]
for positive integers \(R,S\). In particular \(R>S>0\).

Let \(t=(R-S)/y\), a nonzero rational number. Since
\[
(R-S)(R+S)=15y^2,
\]
we have \(R/y=(t+15/t)/2\). From \(x^2=R^2+y^2\), setting \(w=2tx/y\) gives
\[
w^2=t^4+34t^2+225=(t^2+9)(t^2+25). \tag{7}
\]
Thus a hypothetical cuboid yields a rational point on
\[
E:\quad Y^2=X(X+9)(X+25),\qquad X=t^2>0,\quad Y=tw. \tag{8}
\]

## 4. Exact 2-isogeny descent on \(E\)

Write
\[
E:y^2=x^3+34x^2+225x.
\]
Its 2-isogenous curve is
\[
E':y^2=x^3-68x^2+256x=x(x-4)(x-64).
\]

For a curve \(y^2=x^3+Ax^2+Bx\), the standard 2-isogeny descent map sends \(O\) to \(1\), \((0,0)\) to the squareclass of \(B\), and any other point to the squareclass of its \(x\)-coordinate. Its image is represented by signed squarefree divisors of \(B\). The rank formula is
\[
2^{\operatorname{rank}E(\mathbb Q)}
=\frac{|\alpha_E(E(\mathbb Q))|\,|\alpha_{E'}(E'(\mathbb Q))|}{4}. \tag{9}
\]

### The dual image has size one

For \(E'\), the real locus has \(x\ge0\), while its descent coefficient \(256\) is a square. Its image can therefore contain only the positive squareclass \(1\). It contains \(1\), so
\[
|\alpha_{E'}(E'(\mathbb Q))|=1.
\]

### The image for \(E\) has size four

The possible classes are
\[
\pm1,\ \pm3,\ \pm5,\ \pm15,
\]
since \(B=225\). A point in class \(d\) with \(d=\pm3,\pm5\) would give coprime integers \(U,V\), not both even, and an integer \(Z\) satisfying
\[
Z^2=dU^4+34U^2V^2+\frac{225}{d}V^4. \tag{10}
\]
If \(U,V\) have opposite parity, the right side is \(3\) or \(5\pmod8\), impossible for a square.

If both are odd, write \(U^2\equiv1+8r\) and \(V^2\equiv1+8s\pmod{64}\). Substitution in (10) gives
\[
\begin{array}{c|c}
d&Z^2\pmod{64}\\\hline
3&48\\
-3&20+32(r+s)\\
5&20+32(r+s)\\
-5&48
\end{array}
\]
Every listed residue is \(20,48,\) or \(52\pmod{64}\), none of which is a square modulo \(64\). Hence the classes \(\pm3,\pm5\) are absent.

The remaining four classes are all attained:
\[
\begin{array}{c|c}
1&O\\
-1&(-9,0)\\
15&(15,120)\\
-15&(-15,30).
\end{array}
\]
Therefore \(|\alpha_E(E(\mathbb Q))|=4\). Equation (9) now proves
\[
\boxed{\operatorname{rank}E(\mathbb Q)=0.}
\]

### Determine the rational points

The discriminant is \(2^{12}3^4 5^4\), so \(7\) and \(11\) are primes of good reduction. Direct counts give
\[
\#E(\mathbb F_7)=\#E(\mathbb F_{11})=8.
\]
For every prime \(\ell\), choose one of \(7,11\) different from \(\ell\); injectivity of reduction on prime-to-\(\ell\) torsion bounds the \(\ell\)-primary rational torsion by \(8\). Thus the total rational torsion order divides \(8\).

The eight points
\[
O,\ (0,0),\ (-9,0),\ (-25,0),\
(15,\pm120),\ (-15,\pm30)
\]
are distinct points on \(E\). They are therefore all its rational points, since its rank is zero.

The only positive \(x\)-coordinates are \(0\) and \(15\). But (8) requires \(X=t^2>0\), and \(15\) is not a rational square. This contradiction proves:

\[
\boxed{\text{No perfect cuboid has edge/body-diagonal ratio }3/5.}
\]

No Magma, computer algebra, or bounded search is used in this proof.
