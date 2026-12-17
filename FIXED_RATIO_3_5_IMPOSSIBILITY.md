# The fixed ratio 3/5 is impossible

**Status:** proved by an exact reduction, a two-branch factorization, and a hand-checkable 2-isogeny descent. No computer algebra is used in the proof.

## 1. Exact cuboid reduction

Suppose a perfect cuboid has one edge \(3k\) and space diagonal \(5k\). Its opposite face diagonal is \(4k\). Let the other edges be \(B=ga\), \(C=gb\), where \(g=\gcd(B,C)\) and \(\gcd(a,b)=1\). The opposite face equation gives
\[
a^2+b^2=H^2,\qquad H=4k/g\in\mathbb Z.
\]
If \(U,V\) are the other face diagonals, put \(M=4U/g\), \(N=4V/g\). Their squares are
\[
M^2=25a^2+9b^2,\qquad N^2=9a^2+25b^2.
\]
The quantities \(M,N\) are rational with integer squares, hence are integers. Conversely, every positive integer solution of
\[
\boxed{a^2+b^2=H^2,\quad M^2=25a^2+9b^2,\quad
N^2=9a^2+25b^2,\quad \gcd(a,b)=1} \tag{1}
\]
gives a cuboid with edges \((3H,4a,4b)\) and space diagonal \(5H\). Thus (1) is an exact equivalent system.

Swap \(a,b\) if necessary so that \(a\) is odd and \(b\) is even. Then \(H,M,N\) are odd, and
\[
M^2+16b^2=25H^2,\qquad N^2+16a^2=25H^2. \tag{2}
\]

## 2. The two factorizations and the branch split

The factors
\[
\frac{5H-M}{2},\qquad \frac{5H+M}{2}
\]
are positive integers of opposite parity, with sum \(5H\) and product \(4b^2\). Their common odd prime divisors can only be \(5\): if an odd prime \(q\ne5\) divides both, then \(q\mid M,5H\); (2) gives \(q\mid b\), hence \(q\mid H\), and then \(q\mid a\) from \(H^2=a^2+b^2\), contrary to \(\gcd(a,b)=1\).

Let \(X\) be the odd factor and \(Y\) the even factor. Every odd prime other than \(5\) occurs to an even exponent in whichever factor contains it, because \(XY=4b^2\) is a square and such a prime cannot divide both factors. The valuations at \(5\) have the same parity in the two factors. Also \(v_2(Y)\) is even. Consequently
\[
X=e x^2,\qquad Y=4e y^2,\qquad e\in\{1,5\},
\]
for positive integers \(x,y\). Hence
\[
b=e xy,\qquad 5H=e(x^2+4y^2), \tag{3}
\]
where \(x\) is odd and \(y\) is even.

Apply the same argument to \((5H-N)/2,(5H+N)/2\), whose product is \(4a^2\). Their common odd prime divisors can again only be \(5\). Since \(a\) is odd, the resulting representation has \(u,v\) both odd:
\[
a=e'uv,\qquad 5H=e'(u^2+4v^2),\qquad e'\in\{1,5\}. \tag{4}
\]

There are exactly two possible cases:

- \(e=e'=1\) is impossible modulo \(8\): (3) gives \(5H=x^2+4y^2\equiv1\pmod8\), hence \(H\equiv5\pmod8\); (4) gives \(5H=u^2+4v^2\equiv5\pmod8\), hence \(H\equiv1\pmod8\).
- \(e=e'=5\) is impossible because (3) and (4) would make \(5\mid a,b\), contrary to \(\gcd(a,b)=1\).

Thus precisely one of \(e,e'\) is \(5\). This branch split is essential; neither factorization alone forces its squarefree part to be \(5\).

## 3. Both branches force the same pair of squares

### Case I: \(e=5,\ e'=1\)

Equations (3)–(4) give
\[
b=5xy,\quad H=x^2+4y^2,\quad a=uv,\quad 5H=u^2+4v^2.
\]
From \(H^2=a^2+b^2\),
\[
a^2=(x^2+4y^2)^2-25x^2y^2
=(x^2-y^2)(x^2-16y^2). \tag{5}
\]
Also \(\gcd(x,y)=1\): a prime dividing both divides \(H\) and \(b\), and then \(a\), contradicting \(\gcd(a,b)=1\).

Put \(A=x^2-y^2\), \(B=x^2-16y^2\). Since \(AB=a^2\),
\[
\gcd(A,B)\mid A-B=15y^2,\qquad \gcd(A,y)=1,
\]
so \(\gcd(A,B)\mid15\). Their common signed squarefree part is therefore \(d\in\{\pm1,\pm3,\pm5,\pm15\}\). A factor \(5\) in \(d\) would imply \(25\mid AB=a^2\), hence \(5\mid a\), impossible because \(5\mid b\) and \(\gcd(a,b)=1\). Thus \(d\in\{\pm1,\pm3\}\).

Now \(x\) is odd and \(y\) even, so \(B\equiv1\pmod8\) and \(AB=a^2\equiv1\pmod8\), whence \(A\equiv1\pmod8\). Writing \(A=dR^2,B=dS^2\), with \(R,S\) odd, gives \(d\equiv1\pmod8\). Among \(\pm1,\pm3\), only \(d=1\) has this residue. Therefore
\[
x^2-y^2=R^2,\qquad x^2-16y^2=S^2,\qquad R>S>0. \tag{6}
\]

### Case II: \(e=1,\ e'=5\)

Now
\[
a=5uv,\quad H=u^2+4v^2,\quad b=xy,\quad 5H=x^2+4y^2,
\]
where \(u,v\) are odd. The Pythagorean equation gives
\[
b^2=(u^2+4v^2)^2-25u^2v^2
=(u^2-v^2)(u^2-16v^2). \tag{7}
\]
We have \(\gcd(u,v)=1\): if a prime divided both, it would divide \(a=5uv\) and \(H=u^2+4v^2\), hence \(b\), contradicting \(\gcd(a,b)=1\).

Put \(A=u^2-v^2\), \(B=u^2-16v^2\). Then \(\gcd(A,v)=1\) and
\[
\gcd(A,B)\mid A-B=15v^2,
\]
so \(\gcd(A,B)\mid15\). Their common signed squarefree part \(d\) is supported on \(3,5\) and a sign. If \(5\mid d\), then \(25\mid AB=b^2\), hence \(5\mid b\), impossible because \(5\mid a\) and \(\gcd(a,b)=1\). Thus \(d\in\{\pm1,\pm3\}\).

Here \(u,v\) are odd, so \(B=u^2-16v^2\equiv1\pmod8\). Writing \(B=dS^2\) with \(S\) odd forces \(d\equiv1\pmod8\), hence \(d=1\). Thus \(B=S^2>0\); since \(AB=b^2>0\), also \(A=R^2>0\). As \(A-B=15v^2\), we have \(R>S>0\), and
\[
u^2-v^2=R^2,\qquad u^2-16v^2=S^2. \tag{8}
\]

### The common elliptic consequence

In either case there are positive integers \(z,h,R,S\) satisfying
\[
z^2-h^2=R^2,\qquad z^2-16h^2=S^2,\qquad
R^2-S^2=15h^2,\qquad R>S>0,
\]
where \((z,h)=(x,y)\) in Case I and \((z,h)=(u,v)\) in Case II.

Set \(t=(R-S)/h>0\). Since
\[
(R-S)(R+S)=15h^2,
\]
we have \(R/h=(t+15/t)/2\). From \(z^2=R^2+h^2\), put \(w=2tz/h\). Direct expansion gives
\[
w^2=t^4+34t^2+225=(t^2+9)(t^2+25).
\]
Thus either branch gives a rational point
\[
(X,Y)=(t^2,tw)\in E(\mathbb Q),\qquad
E:\ Y^2=X(X+9)(X+25),\qquad X=t^2>0. \tag{9}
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
For a curve \(y^2=x^3+Ax^2+Bx\), the standard 2-isogeny descent map sends \(O\) to \(1\), \((0,0)\) to \([B]\), and any other point to the squareclass of its \(x\)-coordinate. Its image is represented by signed squarefree divisors of \(B\). The rank formula is
\[
2^{\operatorname{rank}E(\mathbb Q)}
=\frac{|\alpha_E(E(\mathbb Q))|\,|\alpha_{E'}(E'(\mathbb Q))|}{4}. \tag{10}
\]

### The dual descent image is exactly \(\{1\}\)

For \(E'\), a real point has \(x\ge0\), by the sign of \(x(x-4)(x-64)\). Its descent classes are therefore positive; since \(B'=256\), the only possible squareclasses are \(1\) and \(2\).

The class \(2\) is impossible. Its covering quartic would require a primitive projective integer pair \((U,V)\) and an integer \(Z\) satisfying
\[
Z^2=2U^4-68U^2V^2+128V^4.
\]
Modulo \(3\), every nonzero pair \((U,V)\) gives the right side congruent to \(2\): if exactly one coordinate is nonzero this is immediate, and if both are nonzero it is \(2+1+2=5\equiv2\pmod3\). But \(2\) is not a square modulo \(3\). Thus class \(2\) is absent. The identity class is present, so
\[
|\alpha_{E'}(E'(\mathbb Q))|=1. \tag{11}
\]

### The descent image for \(E\) has size four

The possible signed classes are
\[
\pm1,\ \pm3,\ \pm5,\ \pm15,
\]
since \(B=225\). A point in class \(d=\pm3,\pm5\) would give coprime integers \(U,V\), not both even, and an integer \(Z\) satisfying
\[
Z^2=dU^4+34U^2V^2+(225/d)V^4. \tag{12}
\]
If \(U,V\) have opposite parity, the right side is \(3\) or \(5\pmod8\), impossible for a square.

If both are odd, write \(U^2\equiv1+8r\), \(V^2\equiv1+8s\pmod{64}\). Substitution in (12) gives
\[
\begin{array}{c|c}
d&Z^2\pmod{64}\\\hline
3&48\\
-3&20+32(r+s)\\
5&20+32(r+s)\\
-5&48
\end{array}
\]
Every listed residue is \(20,48,\) or \(52\pmod{64}\), none of which is a square modulo \(64\). Hence \(\pm3,\pm5\) are absent.

The remaining four classes are attained:
\[
\begin{array}{c|c}
1&O\\
-1&(-9,0)\\
15&(15,120)\\
-15&(-15,30).
\end{array}
\]
Therefore \(|\alpha_E(E(\mathbb Q))|=4\). Equations (10)–(11) prove
\[
\boxed{\operatorname{rank}E(\mathbb Q)=0.}
\]

## 5. Determine the rational points of \(E\)

The discriminant is \(2^{12}3^4 5^4\), so \(7,11\) are primes of good reduction. Direct counts give
\[
\#E(\mathbb F_7)=\#E(\mathbb F_{11})=8.
\]
For every prime \(\ell\), choose one of \(7,11\) different from \(\ell\). Injectivity of reduction on prime-to-\(\ell\) torsion bounds the \(\ell\)-primary rational torsion by \(8\). In particular, every odd-primary torsion subgroup is trivial and the 2-primary subgroup has order at most \(8\). Thus \(|E(\mathbb Q)_{\rm tors}|\le8\).

The eight distinct points
\[
O,\ (0,0),\ (-9,0),\ (-25,0),\
(15,\pm120),\ (-15,\pm30)
\]
lie on \(E\). Since the rank is zero, these are all of \(E(\mathbb Q)\).

The only positive \(x\)-coordinate among these points is \(15\), which is not a rational square. But (9) requires \(X=t^2>0\). This contradiction proves
\[
\boxed{\text{No perfect cuboid has edge/body-diagonal ratio }3/5.}
\]

The proof uses no Magma, computer algebra, or bounded search.
