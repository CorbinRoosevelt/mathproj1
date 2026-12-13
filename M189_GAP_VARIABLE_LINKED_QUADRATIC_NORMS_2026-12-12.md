# M-189 — Gap variables and linked quadratic norms (exploratory)

**Status:** exact algebraic reformulation; no nonexistence proof. This is an independent exploratory branch.

## Setup

For a hypothetical primitive perfect cuboid, let edges be \(x,y,z\), face diagonals \(u,v,w\), and body diagonal \(D\). Relabel so \(x\) is odd and \(y,z\) are even. Set
\[
\alpha=D-u,\quad \beta=D-v,\quad \gamma=D-w,\quad
t=u+v+w-2D.
\]
The triangle inequality gives \(t>0\). From \(u^2+v^2+w^2=2D^2\),
\[
t^2=2(\alpha\beta+\beta\gamma+\gamma\alpha).
\]
As \(\beta,\gamma,t\) are even, put \(\beta=2b,\gamma=2c,t=2h\). Then
\[
h^2=\alpha(b+c)+2bc. \tag{M189.1}
\]
Direct substitution in \(x^2=D^2-u^2\), \(y^2=D^2-v^2\), \(z^2=D^2-w^2\) gives
\[
x^2=\alpha(\alpha+4(b+c+h)), \tag{M189.2}
\]
\[
(y/2)^2=b(\alpha+b+2c+2h), \tag{M189.3}
\]
\[
(z/2)^2=c(\alpha+2b+c+2h). \tag{M189.4}
\]
These are necessary identities for a primitive cuboid.

## Difference-of-squares identities

Writing \(Y=y/2,\ Z=z/2\), equations (M189.1)–(M189.4) imply
\[
(\alpha+2h)^2-x^2=8bc,
\]
\[
(b+h)^2-Y^2=\alpha c,\qquad
(c+h)^2-Z^2=\alpha b. \tag{M189.5}
\]

## Linked norms in \(\mathbb Z[\sqrt{-2}]\)

Put \(m=b+c,\ d=b-c\). Then (M189.1) is equivalent to
\[
d^2+2h^2=m(m+2\alpha), \tag{M189.6}
\]
and
\[
\alpha^2+2h^2=(\alpha+2b)(\alpha+2c). \tag{M189.7}
\]
Thus
\[
N(d+h\sqrt{-2})=m(m+2\alpha),\qquad
N(\alpha+h\sqrt{-2})=(\alpha+2b)(\alpha+2c).
\]
The same coefficient \(h\) occurs in both norms. However, these identities are algebraically dependent: using \(m^2-d^2=4bc\) and (M189.1),
\[
(\alpha+2b)(\alpha+2c)=(\alpha+m)^2-d^2.
\]
So applying unique factorization separately to the two norms does not, by itself, give a descent.

## Correct coprimality statement

The primitive-edge condition proves the joint gcd statement
\[
\gcd(\alpha,b,c)=1.
\]
Indeed, a prime dividing all three variables divides \(x,Y,Z\) by (M189.2)–(M189.4), hence divides all three edges.

It does **not** prove pairwise coprimality of \(\alpha,b,c\), nor pairwise coprimality of \(\alpha,b,c,h\). For example, a prime dividing \(\alpha,b\) divides \(x\) and \(y\), but primitiveness of \(\gcd(x,y,z)=1\) does not exclude a common divisor of just two edges. The earlier pairwise-coprimality inference was invalid and must not be used.

The next note, M-190, retains these possible common factors and proves a compatible factorization of the linked norms. It obtains a square-or-twice-square alternative for \(m=b+c\) or \(m+2\alpha\), but no contradiction.

**No descent or proof of nonexistence is claimed.**
