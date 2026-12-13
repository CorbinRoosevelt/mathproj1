# M-189 — Gap variables and linked quadratic norms (exploratory)

**Status:** exact algebraic reformulation; no nonexistence proof. This is an independent exploratory branch, not a conclusion drawn from the repository's increasing M-number sequence.

## Setup

For a hypothetical primitive perfect cuboid, let edges be (x,y,z), face diagonals (u,v,w), and body diagonal (D). Relabel so (x) is odd and (y,z) even. Set
[
\alpha=D-u,\quad \beta=D-v,\quad \gamma=D-w,\quad
t=u+v+w-2D.
]
The triangle inequality gives (t>0). From (u^2+v^2+w^2=2D^2),
[
t^2=2(\alpha\beta+\beta\gamma+\gamma\alpha).
]
As (eta,gamma,t) are even, put (eta=2b,gamma=2c,t=2h). Then
[
h^2=\alpha(b+c)+2bc. 	ag{M189.1}
]
Direct substitution in (x^2=D^2-u^2), (y^2=D^2-v^2), (z^2=D^2-w^2) gives
[
x^2=\alpha(\alpha+4(b+c+h)), 	ag{M189.2}
]
[
(y/2)^2=b(\alpha+b+2c+2h), 	ag{M189.3}
]
[
(z/2)^2=c(\alpha+2b+c+2h). 	ag{M189.4}
]
These are necessary identities for a primitive cuboid.

## Difference-of-squares identities

Writing (Y=y/2,Z=z/2), equations (M189.1)–(M189.4) imply
[
(\alpha+2h)^2-x^2=8bc,
quad
(b+h)^2-Y^2=\alpha c,
quad
(c+h)^2-Z^2=\alpha b. 	ag{M189.5}
]

## Linked norms in (mathbb Z[sqrt{-2}])

Put (m=b+c,d=b-c). Then (M189.1) is equivalent to both
[
d^2+2h^2=m(m+2\alpha), 	ag{M189.6}
]
and
[
\alpha^2+2h^2=(\alpha+2b)(\alpha+2c). 	ag{M189.7}
]
Thus
[
N(d+h\sqrt{-2})=m(m+2\alpha),qquad
N(\alpha+h\sqrt{-2})=(\alpha+2b)(\alpha+2c).
]
The same coefficient (h) occurs in both norms. However, these identities are algebraically dependent: using (m^2-d^2=4bc) and (M189.1),
[
(\alpha+2b)(\alpha+2c)=(\alpha+m)^2-d^2.
]
So applying unique factorization separately to the two norms does not, by itself, give a descent.

## Coprimality observation and caution

A common divisor of two of (alpha,b,c) would, through (M189.2)–(M189.4), divide two cuboid edges, contradicting primitiveness (with the factor 2 handled by the parity normalization). Equation (M189.1) then also excludes a common odd prime of (h) with any one of (alpha,b,c). This suggests pairwise coprimality of (alpha,b,c,h); a fully polished proof must explicitly handle the 2-adic cases before this is used in any factorization argument.

If an odd prime divides both (A=\alpha+2b) and (B=\alpha+2c), it divides (b-c). Such common divisors must not be discarded: the norm factorization does not establish (gcd(A,B)=1).

## Open target

The possible new leverage is not merely the prime splitting condition for (-2). It is the simultaneous square conditions (M189.2)–(M189.4), together with the two linked norm representations sharing (h). The unresolved question is whether ideal-factor allocation in (mathbb Z[sqrt{-2}]), with common ideal divisors treated correctly, forces a further compatibility or descent.

**No contradiction, descent, or proof of nonexistence is claimed.**
