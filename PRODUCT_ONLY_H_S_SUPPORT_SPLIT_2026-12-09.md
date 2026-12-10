# Product-only branch: support split between the square factors h and s

**Date:** 2026-12-09  
**Status:** proved conditional local valuation lemma; no branch elimination and no novelty claim.  
**Scope:** a hypothetical cuboid in the product-only normal form, after the square conditions from the valuation synthesis.


> **CRITICAL CORRECTION (2026-12-09):** The initial support-split lemma and its proof through the exact identity \(\gcd(h,s)=h_1\) are retained. The later section beginning “Stronger observation from the defining product for R” contains a false inference: two coordinates being p-adic units does not imply their sum/difference of squares is a p-adic unit. Consequently the claims \(h_1=1\), \(\gcd(h,s)=1\), \(\gcd(s,m)=1\), the unnormalized quotient \(t=(r^2+k)/s^2\), and the downstream LCM/master-tuple conclusions in the remainder of this file are **withdrawn**. Do not use them. The corrected normalization with \(h_1,h_0,s_0\), including the valid quotient \(t=(r^2+k)/s_0^2\), is in PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md.


Let
\[
m=xyz=hr^2,\qquad \kappa=hk,\qquad
S=(r^2-k)s^2,\qquad h^2(r^2+k)=s^2Q,
\]
where \(h=\gcd(m,\kappa)\), \(r^2=m/h\), and \(s^2=S/(r^2-k)\). For every prime \(p\mid m\), primitivity gives exactly one or exactly two coordinates divisible by \(p\).

## The support-split lemma

For a prime \(p\mid m\):

1. If \(p\) divides exactly one of \(x,y,z\), then
   \[
   \boxed{v_p(s)\ge v_p(h).}
   \]
   In particular, the full prime-power contribution of every one-coordinate prime to \(h\) divides \(s\).

2. If \(p\) divides exactly two coordinates with unequal valuations, then
   \[
   \boxed{v_p(s)=0.}
   \]
   Thus such a prime may divide \(h\), but it is coprime to \(s\).

3. If \(p\) divides exactly two coordinates with equal valuations, the good-pair condition gives
   \[
   v_p(Q)=2v_p(h),\qquad v_p(r)=\tfrac12v_p(h)>0,\qquad p\nmid k.
   \]
   Thus \(r^2+k\) is a p-adic unit, and the equation forces \(v_p(s)=0\). The bad-pair case is impossible for a hypothetical cuboid.

Consequently, if \(h_{1}\) is the factor of \(h\) supported on primes dividing exactly one coordinate, then
\[
\boxed{h_1\mid s.}
\]
In fact the three cases show the exact identity \(\boxed{\gcd(h,s)=h_1}\): every one-coordinate prime occurs in \(s\) to at least its exponent in \(h\), and no two-coordinate prime occurs in \(s\).

## Proof

Use
\[
h^2(r^2+k)=s^2Q.
\]

### One-coordinate support

Suppose \(p^a\parallel x\) and \(p\nmid yz\). Then \(Q\equiv y^2z^2\not\equiv0\pmod p\), so \(v_p(Q)=0\). Put \(b=v_p(\kappa)\). Since \(v_p(h)=\min(a,b)\), the square condition on \(m/h\) gives:
- if \(b<a\), then \(v_p(r)=(a-b)/2>0\) and \(p\nmid k\), so \(r^2+k\) is a unit;
- if \(b>a\), then \(p\nmid r\) and \(p\mid k\), so \(r^2+k\) is a unit;
- if \(b=a\), both \(r,k\) are p-adic units, so \(v_p(r^2+k)\ge0\).

Taking valuations in the displayed equation gives
\[
2v_p(s)=2v_p(h)+v_p(r^2+k)\ge2v_p(h).
\]
The same proof works when the unique coordinate is \(y\) or \(z\), since the corresponding reductions of \(Q\) are \(x^2z^2\) and \(-x^2y^2\), both units.

### Two-coordinate unequal support

For example, let \(p^a\parallel x\), \(p^b\parallel y\), \(p\nmid z\), with \(a\ne b\). Then
\[
v_p(\kappa)=\min(a,b),\quad
v_p(h)=\min(a,b),\quad
v_p(r)=|a-b|/2>0,
\]
and \(p\nmid k\), so \(r^2+k\) is a unit. Also \(v_p(Q)=2\min(a,b)=2v_p(h)\), because the lower-valuation one of \(x^2z^2,y^2z^2\) is the unique lowest-order term. The equation therefore gives \(2v_p(s)=0\). For the pairs \((x,z)\) and \((y,z)\), the corresponding lowest-order term in \(Q\) is again unique, with the same valuation.

### Two-coordinate equal support

Suppose \(p^a\parallel x,y\), \(p\nmid z\), with equal exponent \(a\). The bad-pair case is excluded for a hypothetical cuboid by the source's exact pair-bad lemma. In the good case, the normalized factor \(x_0^2+y_0^2\) is a p-adic unit, hence
\[
v_p(\kappa)=v_p(h)=a,\qquad v_p(Q)=2a.
\]
Since \(v_p(m)=2a\), we have \(v_p(m_1)=a\). The already-proved square condition on \(m_1=r^2\) forces \(a\) even and \(v_p(r)=a/2>0\), while \(p\nmid k\). Hence \(r^2+k\) is a p-adic unit. The coupled equation now gives \(v_p(s)=0\). The other coordinate pairs are identical with the appropriate plus/minus normalized factor.

## Why this is not yet a global obstruction

The lemma identifies a clean separation:
- one-coordinate primes in \(h\) are forced into \(s\);
- unequal two-coordinate primes in \(h\) are forbidden from \(s\);
- no two-coordinate prime can divide \(s\), including the equal-valuation good-pair case.

Thus \(\gcd(h,s)=h_1\), and the equal-valuation two-coordinate primes do not provide any hidden common support. The remaining gap is to bound or eliminate the one-coordinate common factor \(h_1\) using the coordinate-size relations and kernel decomposition. This is a structural lemma, not a proof of nonexistence.

## Finite consistency check

A separate exact enumeration through \(x\le1500\) found 20 primitive product-only triples with \(R\) square and \(Q>0\); none passed even the necessary \(m/h\) square test. This is only a bounded observation and is not used in the proof above. It does not replace a global argument.


## Coordinate-difference corollary

Write \(h_1=D_xD_yD_z\), where \(D_x,D_y,D_z\) collect the prime powers in (h_1) whose primes divide only (x,y,z), respectively. Their prime supports are pairwise disjoint. Since (h_1\mid s), one has (h_1^2\mid s^2\), and therefore
\[
d h_1^2\mid S=x^2+y^2-z^2,\qquad d=r^2-k.
\]
For each prime power (p^e\parallel D_x), we have (p^e\mid x) and (p^{2e}\mid S). Subtracting (x^2\), which is divisible by (p^{2e}), gives (p^{2e}\mid y^2-z^2). The other two coordinate supports give the analogous conditions. Hence
\[
\boxed{D_x^2\mid y^2-z^2,\quad
D_y^2\mid x^2-z^2,\quad
D_z^2\mid x^2+y^2.}
\]
This packages the one-coordinate part of the h-divisibility into three simultaneous divisibilities among the face-form expressions. It may be useful alongside the squarefree-kernel factorization of (R), but no contradiction follows from these divisibilities alone.


## WITHDRAWN: invalid “stronger observation” from the defining product for R

There is a simpler fact that collapses the remaining one-coordinate support. If (p) divides exactly one of (x,y,z), then it divides none of
[
x^2+y^2,qquad x^2-z^2,qquad y^2-z^2,
]
because the other two coordinates are p-adic units. Therefore (v_p(R)=0), and since (R=\kappa^2), (v_p(\kappa)=0). In particular (v_p(h)=0).

Thus **no one-coordinate prime divides (h)** at all:
[
oxed{h_1=1.}
]
Combining this with the corrected support-split lemma yields the stronger identity
[
oxed{\gcd(h,s)=1.}
]

This does not require the coordinate-difference corollary; it follows immediately from the three factors defining (R). Accordingly (D_x=D_y=D_z=1), so the three divisibilities in that corollary are vacuous. They should not be presented as a nontrivial new restriction.

The remaining coupled system is therefore a coprime-factor system:
[
m=hr^2,quad \kappa=hk,quad S=(r^2-k)s^2,quad
h^2(r^2+k)=s^2Q,quad \gcd(h,s)=1.
]
This is a cleaner reduction, but the displayed equations still do not by themselves give a contradiction.


## Full coprimality with the coordinate product

The same observation gives more than (\gcd(h,s)=1). For a one-coordinate prime (p\mid m), the defining product gives (v_p(\kappa)=0), so (v_p(h)=0), (v_p(r)=v_p(m)/2>0), and (p\nmid k). Hence (r^2+k) is a p-adic unit. Also (Q) is a p-adic unit. Taking valuations in (h^2(r^2+k)=s^2Q) forces (v_p(s)=0). For two-coordinate primes, the unequal-valuation and equal-valuation good-pair arguments above already force (v_p(s)=0); the bad equal case is impossible.

Consequently every prime dividing (m=xyz) is absent from (s):
[
oxed{\gcd(s,m)=1.}
]
In particular (\gcd(s,r)=\gcd(s,h)=1), since both (r) and (h) divide powers of (m) (indeed (r^2\mid m) and (h\mid m)).

This is the clean form to carry forward. The earlier (h_1,D_x,D_y,D_z) decomposition is vacuous because (h_1=1); it is retained above as a record of the path and correction, not as an independent obstruction.


## Integral common quotient

Because (\gcd(s,h)=1), the coupled equation
[
h^2(r^2+k)=s^2Q
]
implies (s^2\mid r^2+k). Define the positive integer
[
t=\frac{r^2+k}{s^2}.
]
The same equation then gives
[
oxed{r^2+k=t s^2,\qquad Q=t h^2.}
]
Together with (S=(r^2-k)s^2), the hypothetical cuboid therefore forces the simultaneous representation
[
\boxed{
r^2+k=t s^2,qquad
Q=t h^2,qquad
S=(r^2-k)s^2,
}
]
with (\gcd(s,m)=1), (\gcd(r,k)=1), and (0<k<r^2). Since (\gcd(s,r)=1), the first equation also implies (\gcd(s,k)=1): a prime dividing both (s) and (k) would divide (r^2).

This packages the two square equations around a common integer quotient (t). It is a necessary reformulation, not yet a contradiction or an independently established descent.


## Common quotient is coprime to the coordinate product

The common quotient has a further exact support restriction:
\[
\boxed{\gcd(t,m)=1.}
\]
Here is the valuation proof, retaining all coordinate-support cases.

Let \(p\mid m=xyz\). Primitivity implies that \(p\) divides exactly one or exactly two coordinates.

- **Exactly one coordinate.** The three factors defining \(R\) are all \(p\)-adic units, so \(p\nmid\kappa\), hence \(p\nmid h\). The congruence reductions of \(Q\) are respectively \(y^2z^2\), \(x^2z^2\), and \(-x^2y^2\), all nonzero modulo \(p\). Thus \(p\nmid Q\). Since \(Q=t h^2\), it follows that \(p\nmid t\).

- **Exactly two coordinates, with unequal valuations.** For example, let \(p^a\parallel x\), \(p^b\parallel y\), \(p\nmid z\), with \(a<b\). In
  \[
  R=(x^2+y^2)(x^2-z^2)(y^2-z^2),
  \]
  the three factor valuations are \(2a,0,0\). Hence \(v_p(\kappa)=a\), and because \(v_p(m)=a+b\), we have \(v_p(h)=a\). In \(Q=x^2z^2+y^2z^2-x^2y^2\), the unique lowest-valuation term is \(x^2z^2\), so \(v_p(Q)=2a=2v_p(h)\). The equation \(Q=t h^2\) forces \(v_p(t)=0\). The case \(b<a\) and the other coordinate pairs are identical.

- **Exactly two coordinates, with equal valuations.** Suppose \(p^a\parallel x,y\), \(p\nmid z\). Write \(x=p^a x_0\), \(y=p^a y_0\). The equal-valuation bad case \(p\mid x_0^2+y_0^2\) is excluded for a hypothetical cuboid by the existing pair-bad lemma. In the good case, \(x_0^2+y_0^2\) is a p-adic unit. Thus the factor valuations in \(R\) are \(2a,0,0\), giving \(v_p(\kappa)=a=v_p(h)\). The normalized leading term of \(Q/p^{2a}\) is \(z^2(x_0^2+y_0^2)\), a p-adic unit, so \(v_p(Q)=2a=2v_p(h)\). Again \(v_p(t)=0\). The other pairs use the corresponding plus/minus normalized factor.

Every prime dividing \(m\) is therefore absent from \(t\), proving the boxed claim.

Combining this with the prior coprimalities gives
\[
\gcd(t,m)=\gcd(s,m)=1,\qquad
\gcd(t,h)=\gcd(t,r)=1,\qquad
\gcd(s,rhk)=1.
\]
The last equality uses \(\gcd(s,m)=1\), \(h\mid m\), \(r\mid m\), and \(\gcd(s,k)=1\).

**Important limitation.** This is a sharpening of the necessary arithmetic normal form, not a contradiction. It says the same integer \(t\) is simultaneously represented by
\[
t=\frac{r^2+k}{s^2}=\frac{Q}{h^2}
\]
while being coprime to all three original coordinates. The next meaningful target is to exploit this support separation against the explicit three-coordinate expression for \(Q\), rather than to repeat local valuations at primes dividing \(m\).


## Further coprimality inside the reduced parameters

The first quotient equation also gives
\[
\boxed{\gcd(t,k)=1.}
\]
If a prime divided both t and k, then \(r^2+k=t s^2\) would imply that it divides \(r^2\), contradicting \(\gcd(t,r)=1\). Since t is odd, the same equation and \(\gcd(t,r)=1\) imply
\[
\boxed{\gcd(t,r^2-k)=1.}
\]
Indeed, a common prime divisor of t and r²−k also divides r²+k, hence divides 2r² and therefore r, impossible. Thus
\[
\gcd(t,rk(r^2-k)h)=1.
\]
Here h|m, and the previous result gives gcd(t,m)=1. These are exact necessary conditions, but they still do not constrain primes shared by t and s.


## Prime support of the overlap between s and t

The remaining possible overlap between the reduced parameters has a stronger exact description. Recall
\[
r^2+k=t s^2,\quad Q=t h^2,\quad S=(r^2-k)s^2,
\]
with \(\gcd(t,r^2-k)=\gcd(t,h)=1\). Put
\[
F(x,y)=x^4+x^2y^2+y^4.
\]
The polynomial identity
\[
\boxed{F(x,y)=Q+S(x^2+y^2)}
\]
follows by substituting the definitions of \(Q\) and \(S\).

For any prime \(p\mid\gcd(s^2,t)\), write \(a=v_p(s)>0\) and \(b=v_p(t)>0\). The two coprimalities above give
\[
v_p(S)=2a,\qquad v_p(Q)=b.
\]
Consequently the identity for \(F\) implies
\[
v_p(F)\geq\min(2a,b).
\]
Prime by prime, this proves the exact divisibility
\[
\boxed{\gcd(s^2,t)\mid x^4+x^2y^2+y^4.}
\]
This is stronger than merely saying that primes shared by \(s,t\) divide the quartic.

The quartic factors as
\[
x^4+x^2y^2+y^4=(x^2+xy+y^2)(x^2-xy+y^2).
\]
Every prime dividing \(\gcd(s^2,t)\) is coprime to \(xyz\), and the previous local argument shows it is congruent to \(1\pmod3\). In particular it is odd and cannot divide both displayed factors: their difference is \(2xy\), a unit at such a prime. Thus the prime-power contribution of \(\gcd(s^2,t)\) is supported in exactly one of the two Eisenstein norm factors.

**Status and limitation.** This does not force the overlap to be trivial: primes \(p\equiv1\pmod3\) can divide either factor. It converts the unresolved overlap into a divisor of a specific quartic in the original coordinates, with a precise allocation between two coprime factors. No contradiction or descent follows yet.


## Correction: the shared-prime congruence is only 1 modulo 3

An earlier derivation in this note claimed that every prime \(p\mid\gcd(s,t)\) satisfies \(p\equiv1\pmod{12}\). That strengthening is invalid and is withdrawn.

The valid argument gives \(p\ne2,3\), \(p\nmid xyz\), and modulo \(p\)
\[
z^2=x^2+y^2,\qquad
0=Q=z^4-x^2y^2=(z^2-xy)(z^2+xy).
\]
With \(u=x/y\), this yields either \(u^2-u+1=0\) or \(u^2+u+1=0\). Both imply that \(-3\) is a square modulo \(p\), hence \(p\equiv1\pmod3\). The two possible odd residue classes modulo 12 are therefore 1 and 7; no argument here excludes 7.

The additional valid condition is
\[
\boxed{\left(\frac{-k}{p}\right)=1,}
\]
which follows from \(p^3\mid r^2+k\) and \(p\nmid r\). In particular, the earlier assertion \((k/p)=1\) is also not valid uniformly: it holds for \(p\equiv1\pmod{12}\), while \((k/p)=-1\) for \(p\equiv7\pmod{12}\).

## Further p-adic data at a shared prime

If \(p\mid\gcd(s,t)\), put \(a=v_p(s)\) and \(b=v_p(t)\). The first common-quotient equation gives the exact valuation
\[
\boxed{v_p(r^2+k)=b+2a.}
\]
In particular \(-k\) is a nonzero quadratic residue modulo \(p\). Since the preceding result gives \(p\equiv1\pmod{12}\), we have \((-1/p)=1\), and therefore
\[
\boxed{\left(\frac{k}{p}\right)=1.}
\]
So every prime shared by \(s,t\) is simultaneously constrained by
\[
p\equiv1\pmod{12},\quad (k/p)=1,\quad
p^{2a}\mid S,\quad p^b\mid Q,\quad p^{b+2a}\mid r^2+k.
\]
These are compatible local conditions so far; they are not a contradiction. In particular the aggregate \(\gcd(s,t)\) (and \(\gcd(s^2,t)\)) is congruent to 1 modulo 12, with the convention that 1 satisfies this too.


## Every coordinate prime divides r; exact gcd(Q,m)

The valuation cases used in the square-\(m/h\) argument give a further support conclusion that is easy to miss. Let \(p\mid m=xyz\). Primitivity leaves exactly one or exactly two coordinates divisible by \(p\).

- If exactly one coordinate is divisible by \(p\), none of the three factors defining \(R\) is divisible by \(p\), so \(v_p(h)=0\). Hence \(v_p(m/h)=v_p(m)>0\).
- If exactly two coordinates have valuations \(a,b>0\), the factor valuations in \(R\) give \(v_p(h)=\min(a,b)\). (The equal-valuation bad-pair case is excluded; in the good case the normalized pair factor is a unit.) Thus
  \[
  v_p(m/h)=a+b-\min(a,b)=\max(a,b)>0.
  \]

Since \(m/h=r^2\), in either case \(v_p(r)>0\). Therefore
\[
\boxed{\operatorname{rad}(m)=\operatorname{rad}(xyz)\mid r.}
\]
This says the reduced square parameter \(r\) contains every prime in the original edge product, even though its exponents can be smaller.

There is a companion divisibility. For every \(p\mid m\), the same cases give
\[
2v_p(h)\leq v_p(m):
\]
it is immediate when \(v_p(h)=0\), and in the two-coordinate case it is \(2\min(a,b)\leq a+b\). Hence
\[
\boxed{h^2\mid m.}
\]
Combining this with \(m=hr^2\) gives \(h\mid r^2\). Since \(Q=th^2\) and \(\gcd(t,m)=1\), the divisibility \(h^2\mid m\) yields the exact identity
\[
\boxed{\gcd(Q,m)=h^2.}
\]

These are global support/exponent identities for every hypothetical cuboid in this branch. They do not by themselves contradict existence. They may be useful when comparing the coordinate factorization of \(Q\) with the reduced parameter \(r\).


## The square parameter is the square root of the edge LCM

The valuation description of \(h\) has a clean coordinate interpretation. Since \(\gcd(x,y,z)=1\), no prime divides all three coordinates. For a prime dividing exactly one coordinate, its valuation in \(h=\gcd(m,\kappa)\) is zero. For a prime dividing exactly two coordinates, say with valuations \(a,b>0\), the defining factors of \(R\) give \(v_p(h)=\min(a,b)\). This is exactly its valuation in the corresponding pairwise gcd and is zero in the other two pairwise gcds. Therefore
\[
\boxed{h=\gcd(x,y)\gcd(x,z)\gcd(y,z).}
\]
The three pairwise gcds are pairwise coprime because the triple gcd is 1. The standard three-variable LCM identity now gives
\[
\operatorname{lcm}(x,y,z)=\frac{xyz}{\gcd(x,y)\gcd(x,z)\gcd(y,z)}=\frac mh.
\]
But \(m/h=r^2\). Hence the square parameter is not merely a square quotient:
\[
\boxed{\operatorname{lcm}(x,y,z)=r^2.}
\]
Equivalently, the largest exponent with which any prime occurs among \(x,y,z\) is even. In particular every edge divides \(r^2\), and \(\operatorname{rad}(xyz)\mid r\).

This is a useful reformulation of the valuation synthesis. It does not add a contradiction by itself; the next question is whether the LCM-square condition interacts with the explicit equation \(Q=th^2\) more strongly than the aggregate product formulation.


## A primitive three-square-difference representation of t

The LCM formulation makes the quotient \(t=Q/h^2\) more concrete. The valuation formula for \(h\) shows that \(h\) divides each of \(xy,xz,yz\): at a prime shared by two coordinates, the exponent of \(h\) is the smaller coordinate exponent, no larger than its exponent in any pair product; at a one-coordinate prime it is zero. Define positive integers
\[
U=\frac{xz}{h},\qquad V=\frac{yz}{h},\qquad W=\frac{xy}{h}.
\]
Then
\[
\boxed{t=U^2+V^2-W^2.}
\]
Moreover \(\gcd(U,V,W)=1\). Indeed, if \(p\) divides exactly one coordinate, one of \(U,V,W\) has p-valuation zero. If \(p\) divides exactly two coordinates with valuations \(a,b\), the three valuations are, up to permutation,
\[
\max(a-b,0),\quad \max(b-a,0),\quad \max(a,b),
\]
so their minimum is zero. Since \(x,y,z,h\) are odd, \(U,V,W\) are odd. Finally \(\gcd(t,UVW)=1\), because every prime dividing \(UVW\) divides \(xyz=m\), whereas \(\gcd(t,m)=1\).

Thus the common quotient is itself a positive integer represented as a difference of three squares by a primitive odd triple, with the represented value coprime to the triple:
\[
\boxed{t=U^2+V^2-W^2,\quad \gcd(U,V,W)=\gcd(t,UVW)=1,\quad U,V,W\text{ odd}.}
\]
This is an exact reformulation, not an obstruction: primitive odd triples with such positive differences can occur. Its possible leverage is the simultaneous second representation \(r^2+k=ts^2\), together with \(\gcd(t,rks h)=1\).


## Literature crosswalk and correction to the common-prime congruence (2026-12-09)

### Comparison with Peschmann's master-tuple gcd structure

Peschmann, *A torsion-intersection proof ...* (arXiv:2604.28072), §2.1–2.2, proves for a master tuple
\[
A=am+bn,\ B=an+bm,\ C=am-bn,\ D=an-bm,
\]
that, with \(g_+=\gcd(A,B)\), \(g_- = \gcd(C,D)\),
\[
\boxed{g_+g_- = \gcd(U_1,U_2),\qquad \gcd(g_+,g_-)=1,}
\]
and factors the perfect-cuboid expression as
\[
f_1=(W_1U_2)^2+(U_1V_2)^2
=(A^2+B^2)(C^2+D^2).
\]
Moreover \(g_+^2\mid A^2+B^2\) and \(g_-^2\mid C^2+D^2\). This is significant prior art for the *methodological shape* of our valuation splitting: a global gcd is separated into coprime pieces supported on opposite sum-of-two-squares factors. It is not literally the same identity as \(h=\gcd(x,y)\gcd(x,z)\gcd(y,z)\), since our \(x,y,z\) are the all-odd variables in Kantharr's three-parameter normal form, not the physical cuboid edges or Peschmann's Euclid parameters.

Peschmann's Theorem 1.2 also says every primitive Euler brick arises from a master tuple \((a,b,m,n)\), with physical edges \((U_1U_2/g,V_1U_2/g,U_1V_2/g)\), exactly one of which is odd. Consequently any hypothetical cuboid in our product-only normal form must also admit such a master tuple after reconstructing its physical edges. However, an explicit algebraic map from Kantharr's \((x,y,z)\) to \((a,b,m,n)\) has not yet been derived here. Do not identify these variables directly.

### Correction: common prime divisors of s and t

An earlier conversational statement that every prime \(p\mid\gcd(s,t)\) satisfies \(p\equiv1\pmod{12}\) was too strong. The proven congruence is only
\[
\boxed{p\equiv1\pmod3.}
\]
Indeed \(p\) is odd, \(p\nmid xyz\), \(p\mid S,Q\). Modulo \(p\), \(z^2=x^2+y^2\), and
\[
0\equiv Q=z^2(x^2+y^2)-x^2y^2
\equiv z^4-x^2y^2=(z^2-xy)(z^2+xy).
\]
Thus for \(u=x/y\ne0\pmod p\), either \(u^2-u+1=0\) or \(u^2+u+1=0\). Both have discriminant \(-3\), so \((-3/p)=1\) unless \(p=3\). The case \(p=3\) is impossible because \(3\nmid xyz\) implies \(x^2\equiv y^2\equiv z^2\equiv1\pmod3\), hence \(S\equiv1\pmod3\). Therefore \(p\equiv1\pmod3\).

There is also the correct Legendre condition from \(p^3\mid r^2+k\): since \(p\nmid r\),
\[
\boxed{\left(\frac{-k}{p}\right)=1.}
\]
As \(p\equiv1\pmod3\) and \(p\) is odd, this allows both residue classes \(p\equiv1,7\pmod{12}\). More precisely, \((k/p)=1\) in the first class and \((k/p)=-1\) in the second. No unconditional \(1\pmod{12}\) conclusion follows.


## Explicit transformation to Peschmann master-tuple coordinates (2026-12-09)

This section derives the bridge from the all-odd product-only variables to the standard master tuple. It uses the normal-form definitions in Kantharr `Basic.lean` and `Converse.lean`, together with Peschmann's exhaustive master-tuple parametrization.

Let the primitive physical cuboid edges be \((A,B,C)\), with \(A\) the unique odd edge, and let \(E,F,G,D\) be its two face diagonals adjacent to \(A\), its remaining face diagonal, and its space diagonal:
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2.
\]
The product-only coordinates are \(x=E-B\), \(y=F-C\), \(z=D-G\).

For the master tuple put
\[
U_1=a^2-b^2,\ V_1=2ab,\ W_1=a^2+b^2,\qquad
U_2=m_0^2-n^2,\ V_2=2m_0n,\ W_2=m_0^2+n^2,
\]
where \(m_0,n\) are master parameters (not the product \(m=xyz\)). Let \(g=\gcd(U_1,U_2)\), \(u=U_1/g\), \(v=U_2/g\). Then \(\gcd(u,v)=1\), and Peschmann's formulas give
\[
A=guv,\quad B=vV_1,\quad C=uV_2,
\quad E=vW_1,\quad F=uW_2.
\]
Thus the exact coordinate transformation is
\[
\boxed{x=v(a-b)^2,\qquad y=u(m_0-n)^2.}
\]
For the remaining coordinate, using \(A^2=(D-G)(D+G)\),
\[
\boxed{z=\frac{g^2u^2v^2}{D+G}},
\]
where
\[
D=\frac{\sqrt{(W_1U_2)^2+(U_1V_2)^2}}{g},\qquad
G=\frac{\sqrt{(V_1U_2)^2+(U_1V_2)^2}}{g}.
\]
Both roots are integers for a perfect cuboid. Equivalently, \(D^2=E^2+C^2\) and \(G^2=B^2+C^2\).

Several consequences follow immediately:
\[
\boxed{xy=uv\big((a-b)(m_0-n)\big)^2,\qquad uv=A/g.}
\]
In particular, if \(\operatorname{sf}(N)\) denotes the squarefree kernel of a positive integer,
\[
\boxed{\operatorname{sf}(x)=\operatorname{sf}(v),\quad
\operatorname{sf}(y)=\operatorname{sf}(u),\quad
\gcd(\operatorname{sf}(x),\operatorname{sf}(y))=1.}
\]
Equivalently no prime can divide both \(x\) and \(y\) to odd valuation. This does *not* say \(\gcd(x,y)=1\) or that \(\gcd(x,y)\) is a square; a common prime may occur to an even exponent in one coordinate.

Combining this map with the product-only valuation theorem gives a particularly concrete compatibility condition on a master tuple:
\[
A=rs=guv,\qquad r^2=\operatorname{lcm}(x,y,z),\qquad \gcd(s,xyz)=1,
\]
where \(x=v(a-b)^2\), \(y=u(m_0-n)^2\), and \(z=A^2/(D+G)\). Thus the square-LCM condition is not merely a statement about arbitrary odd triples: it constrains the two Euclid parameter pairs and the space-/face-diagonal difference simultaneously.

This is an exact coordinate bridge, not yet an obstruction. It does not prove that the square-LCM condition is automatic for master tuples, nor that it is impossible. The next useful question is whether the simultaneous square conditions defining \(D,G\), together with the coprime squarefree kernels of \(x,y\), force a restriction on \(z\) or on the master-tuple gcd split \(g=g_+g_-\).


### Sharpening: the square factor divides both Euclid parameter sums

The previous conclusion \(s\mid g_-\) can be strengthened to
\[
\boxed{s\mid\gcd(a+b,m_0+n).}
\]
Here \(m_0,n\) denote the second master Euclid pair, to distinguish \(m_0\) from the product-only \(m=xyz\).

Proof prime by prime. Let \(p^e\Vert s\). Since \(\gcd(s,xyz)=1\), and \(v\mid x\), \(u\mid y\), we have \(p\nmid u v\). As \(s\mid g\), it follows that \(p^e\mid g\), hence \(p^e\mid U_1=gu\) and \(p^e\mid U_2=gv\). But \(x=v(a-b)^2\) and \(p\nmid x,v\), so \(p\nmid a-b\); therefore \(p^e\mid(a+b)\), because \(U_1=(a-b)(a+b)\). Similarly \(y=u(m_0-n)^2\) and \(p\nmid y,u\) imply \(p\nmid m_0-n\), hence \(p^e\mid(m_0+n)\). This holds for every prime power in \(s\), proving the divisibility.

Also \(\gcd(a+b,m_0+n)\mid g_-\): modulo any common divisor, \(a\equiv-b\) and \(m_0\equiv-n\), so both \(am_0-bn\) and \(an-bm_0\) vanish. Thus the earlier \(s\mid g_-\) follows as a corollary. Peschmann's Corollary 2.3 then gives the further necessary condition
\[
\boxed{s^2\mid (am_0-bn)^2+(an-bm_0)^2
=(a^2+b^2)(m_0^2+n^2)-4abm_0n.}
\]

This is the strongest master-coordinate restriction obtained from the coprimality \(\gcd(s,xyz)=1\) so far. It is still a necessary condition, not a contradiction.


### Exact support refinements for the master gcd split

The same sign analysis gives two useful refinements.

First, for every odd prime \(p\mid g_+\), the congruences \(a^2\equiv b^2\) and \(m_0^2\equiv n^2\pmod p\) give signs \(a\equiv\epsilon b\), \(m_0\equiv\delta n\). The conditions \(p\mid am_0+bn\) and \(p\mid an+bm_0\) force \(\epsilon=-\delta\): if the signs agreed, both plus-combinations would be nonzero multiples of \(2bn\pmod p\). Thus either \(p\mid a-b\) or \(p\mid m_0-n\), so
\[
\boxed{\operatorname{rad}(g_+)\mid\operatorname{rad}(xy).}
\]
This sharpens the earlier support-in-\(xyz\) statement: no prime divisor of \(g_+\) can occur only in \(z\).

Second, for every \(p\mid s\), the already proved \(p\mid a+b,m_0+n\), together with \(\gcd(a,b)=\gcd(m_0,n)=1\), implies \(p\nmid abm_0n\). Hence
\[
\boxed{\gcd(s,abm_0n)=1,\qquad s\mid\gcd(a+b,m_0+n).}
\]
The latter divisibility is stronger and more explicit than \(s\mid g_-\). In particular, the square factor \(s\) is a common divisor of the *sums* of the two coprime Euclid pairs, while being coprime to all four parameters themselves.


### Four-factor identity for Peschmann's gcds

For completeness, the four cross-gcd factorization used above follows directly from sums and differences. Since the two Euclid parameter pairs have opposite parity, each of \(am_0+bn, an+bm_0\) and \(am_0-bn, an-bm_0\) has opposite parity, so their gcds are odd. Hence taking sums and differences does not change the gcd:
\[
\begin{aligned}
g_+&=\gcd(am_0+bn,an+bm_0)\\
&=\gcd((a+b)(m_0+n),(a-b)(m_0-n))\\
&=\gcd(a+b,m_0-n)\,\gcd(a-b,m_0+n)=d_{+-}d_{-+},\\[2mm]
g_-&=\gcd(am_0-bn,an-bm_0)\\
&=\gcd((a-b)(m_0+n),(a+b)(m_0-n))\\
&=\gcd(a-b,m_0-n)\,\gcd(a+b,m_0+n)=d_{--}d_{++}.
\end{aligned}
\]
The product-of-cross-gcds step uses that all four parameter sums/differences are odd and \(\gcd(a-b,a+b)\mid2\), \(\gcd(m_0-n,m_0+n)\mid2\); the resulting four cross-gcd factors are pairwise coprime. Thus
\[
\boxed{g=d_{++}d_{--}d_{+-}d_{-+}}
\]
with pairwise-coprime factors, and the product-only square factor \(s\) lies in the distinguished \(d_{++}\) factor.


### The residual common-sum factor has square dividing z

Put \(d_{++}=\gcd(a+b,m_0+n)\). We proved \(s\) is its full factor supported outside \(xyz\), so \(d_{++}=s q\) with \(\gcd(s,q)=1\). Then
\[
\boxed{q^2\mid z.}
\]
Proof prime by prime. Let \(p^e\Vert d_{++}\), and put \(e_1=v_p(a+b)\), \(e_2=v_p(m_0+n)\), so \(e=\min(e_1,e_2)\). Since \(p\) is odd and \(p\mid a+b,m_0+n\), it divides neither \(a-b\) nor \(m_0-n\). Hence
\[
v_p(U_1)=e_1,\quad v_p(U_2)=e_2,\quad v_p(g)=e,
\]
\[
v_p(x)=e_2-e,\qquad v_p(y)=e_1-e,
\]
and, since \(A=guv\),
\[
v_p(A)=\max(e_1,e_2).
\]
If \(p\mid s\), then \(p\nmid xyz\), so \(p\nmid r\) from \(r^2=\operatorname{lcm}(x,y,z)\). As \(A=rs\), this forces \(v_p(s)=v_p(A)=\max(e_1,e_2)\). But \(s\mid g\) gives \(v_p(s)\le e=\min(e_1,e_2)\); therefore \(e_1=e_2=e\), and the full \(p^e\) is in \(s\).

If \(p\nmid s\), the unitary-support characterization of \(s\) gives \(v_p(s)=0\), hence \(v_p(r)=\max(e_1,e_2)\). The square-LCM identity now says
\[
\max(v_p(x),v_p(y),v_p(z))=2\max(e_1,e_2).
\]
But \(\max(v_p(x),v_p(y))=|e_1-e_2|<2\max(e_1,e_2)\), so necessarily
\[
v_p(z)=2\max(e_1,e_2)\ge2e.
\]
Thus every prime power in \(q=d_{++}/s\) occurs squared in \(z\), proving \(q^2\mid z\).

Combining this with the four-factor identity, put \(d_0=d_{--}d_{+-}d_{-+}=g/d_{++}\). Since \(d_{--}^2\mid\gcd(x,y)\), \(d_{+-}^2\mid y\), and \(d_{-+}^2\mid x\), pairwise coprimality gives \(d_0^2\mid xy\). Since \(q^2\mid z\) and \(\gcd(q,d_0)=1\), we conclude
\[
\boxed{(g/s)^2=(d_0q)^2\mid xyz=m.}
\]
This is a new compact necessary condition on the master gcd relative to the product-only volume. It does not yet contradict the known divisibility \(h^2\mid m\), but gives an independent square divisor of \(m\) with an explicit master-tuple factorization.


## Novelty audit and refined residual-factor valuations (2026-12-09)

### Prior-art assessment

A targeted search of Peschmann's arXiv:2604.28072, Cipollini's arXiv:2609.14526, and the public yachi Lean corpus found the following overlap:

- The coprime split \(g_+g_-=\gcd(U_1,U_2)\), with \(g_+^2\mid R\) and \(g_-^2\mid L\), is already Peschmann, Theorem 2.1 and Corollary 2.3. It is prior art for the general gcd-splitting method.
- The four cross-gcd factors \(d_{++},d_{--},d_{+-},d_{-+}\) are a sign-factor refinement of that theorem. Their existence is elementary from sums and differences. Do not claim the bare four-factor decomposition as a novel theorem.
- The coordinate formulas \(x=v(a-b)^2\), \(y=u(m_0-n)^2\), and the subsequent support analysis are a more specialized bridge to the product-only normal form. No exact match for the full support statement or the residual divisibility \(q^2\mid z\) was found in the sources checked.
- The combined result \((g/s)^2\mid xyz\) is a synthesis of the four-factor divisibilities, not an independent obstruction. Its exact product-only interpretation may be new, but priority is unestablished.
- The refinements below, especially \(q^2\mid xyz/h\), were not located in the sources checked. This is a candidate contribution, not a verified novelty claim. The search was targeted and cannot certify absence from all literature or code.

Relevant sources: Peschmann, *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072; Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526; yachi/lean-playground, PerfectCuboid files and master-tuple formalization.

### The factor d_{--} is deeply contained in h

Recall \(d_{--}=\gcd(a-b,m_0-n)\). Then
\[
\boxed{d_{--}^{,2}\mid\gcd(x,y)\mid h.}
\]
For \(p^e\Vert d_{--}\), set \(\alpha=v_p(a-b)\), \(\delta=v_p(m_0-n)\), so \(e=\min(\alpha,\delta)\). Since p divides neither corresponding sum and \(v_p(g)=e\), the coordinate formulas give
\[
v_p(x)=2\alpha+\delta-e\ge2e,\qquad
v_p(y)=2\delta+\alpha-e\ge2e.
\]
Thus \(p^{2e}\mid\gcd(x,y)\), proving the claim prime by prime. Since \(h=\gcd(x,y)\gcd(x,z)\gcd(y,z)\), the second divisibility follows.

In particular \(d_{--}^4\mid xyz\), using \(h^2\mid xyz\).

### Exact valuation of h at primes in q

Write \(d_{++}=sq\), \(\gcd(s,q)=1\). Let \(p^e\Vert q\), and set
\[
\alpha=v_p(a+b),\qquad \gamma=v_p(m_0+n),\qquad e=\min(\alpha,\gamma).
\]
Since p is in q rather than s, the support characterization gives p|xyz and \(\alpha\ne\gamma\). The coordinate formulas give
\[
v_p(x)=\gamma-e,\qquad v_p(y)=\alpha-e.
\]
The previously proved residual-factor valuation gives
\[
v_p(z)=2\max(\alpha,\gamma).
\]
One of x,y is a p-unit, and the other has valuation \(|\alpha-\gamma|\), strictly smaller than the valuation of z. Therefore exactly one pairwise gcd involving z contributes, and
\[
\boxed{v_p(h)=|\alpha-\gamma|.}
\]
This gives an exact local description of the q-part inside h. In particular q need not divide h: its p-exponent is \(\min(\alpha,\gamma)\), while the h-exponent is \(|\alpha-\gamma|\).

Subtracting these valuations from the product valuation gives
\[
v_p(xyz/h)=2\max(\alpha,\gamma)\ge2\min(\alpha,\gamma)=2v_p(q).
\]
As this holds for every p|q,
\[
\boxed{q^2\mid xyz/h.}
\]
This is stronger than q²|z alone: the residual common-sum factor remains squared in the volume after removing the full pairwise-gcd product.

### Combined placement of the master gcd factors

With \(d_0=d_{--}d_{+-}d_{-+}\), the established results now read
\[
d_{--}^2\mid h,\qquad d_{+-}^2\mid y,\qquad
d_{-+}^2\mid x,\qquad q^2\mid z,
\]
and
\[
\boxed{(g/s)^2=(d_0q)^2\mid xyz,\qquad q^2\mid xyz/h.}
\]
The first three coordinate-specific divisibilities are pairwise support-separated at the level of the four d-factors. The q-factor has the additional exact h-valuation above. These are necessary conditions only; no contradiction has been derived.


## Learning from the fiber papers: transferred Kummer structure (2026-12-09)

This section records a deliberate proof-method transfer, not just a literature comparison.

### What the papers actually do

Peschmann's method is not simply "find a rank-zero elliptic curve." The chain is:

1. Parametrize every primitive Euler brick by a unique master tuple.
2. Fix the second Euclid pair \((m_0,n)\), producing a genus-three curve \(H_{m_0,n}\) whose rational points encode the first pair \((a,b)\).
3. Use the Klein-four involutions to obtain degree-two maps from this genus-three curve to three elliptic quotients.
4. If one quotient has rank zero, its rational points are torsion. Since a degree-two quotient with no rational ramification has at most two rational preimages per rational torsion point, the rational-point count on the genus-three curve is bounded by twice the torsion order.
5. The eight known rational points are all degenerate cuboids. If the bound is eight, the fiber is eliminated.

The important reusable idea is the *cover-to-quotient point-count argument*, including careful treatment of rational ramification and lift counts. It is not a valuation argument.

Cipollini adds a second, more arithmetic route. A perfect specialization gives a rational point on the genus-five curve
\[
C_{U,V,W}:\quad y_U^2=T^2+U^2,\quad
y_V^2=T^2+V^2,\quad y_W^2=T^2+W^2,
\]
where \((U,V,W)=(m_0^2-n^2,2m_0n,m_0^2+n^2)\) is the fixed Pythagorean triple of the fiber. Each pair of equations maps to a split elliptic curve
\[
E_{ij}:Y^2=X(X+U_i^2)(X+U_j^2).
\]
The point \(P_{ij}=(T^2,T y_i y_j)\) has the explicit rational half
\[
Q_{ij}=((T+y_i)(T+y_j),(T+y_i)(T+y_j)(y_i+y_j)).
\]
Thus a hypothetical cuboid supplies *correlated 2-divisibility data on three elliptic curves*, not just three unrelated square conditions. Cipollini's Kummer parity lemma says the three root-coordinate square classes are homomorphisms and that doubling forces the corresponding Kummer coordinates to be squares. This feeds exact 2-descent, finite Selmer survivor classes, and then covers / rank / local-global arguments.

The p-adic height sieve is a terminal method for certain remaining fibers, not a universal black box. Its stated all-order tail estimate is load-bearing for a subset of cases and is deferred to the companion proof package in the manuscript. A third-party machine review flags this as a point requiring independent verification; that review is not peer review and its criticism should be treated as a lead to inspect, not as an established flaw.

### Exact transfer into our product-only coordinates

Use the already-derived bridge
\[
U_1=a^2-b^2=gu,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m_0^2-n^2=gv,\quad V_2=2m_0n,\quad W_2=m_0^2+n^2,
\]
with \(g=\gcd(U_1,U_2)\), \(u=U_1/g\), \(v=U_2/g\), and
\[
x=v(a-b)^2,\qquad y=u(m_0-n)^2.
\]
Cipollini's direct genus-five parameter and first square root are
\[
T=\frac{U_2V_1}{U_1}=\frac vu V_1,
\qquad y_U=\frac{U_2W_1}{U_1}=\frac vu W_1.
\]
Consequently the two linear factors are exactly
\[
\boxed{T+y_U=\frac vu(a+b)^2,\qquad
T-y_U=-\frac vu(a-b)^2.}
\]
Since
\[
\frac xy=\frac vu\left(\frac{a-b}{m_0-n}\right)^2,
\]
their positive squareclasses are fixed by the product-only coordinates:
\[
\boxed{[T+y_U]=[x/y],\qquad
[-(T-y_U)]=[x/y]\quad\text{in }\mathbb Q^*/\mathbb Q^{*2}.}
\]
Equivalently, the first Euclid pair's two linear factors in the direct-curve construction carry exactly the squareclass of the ratio of our two product-only coordinates. This is a genuine bridge from the product-only squarefree-kernel separation to the Kummer coordinates used in the fiber paper.

For each pair \((i,j)\), the explicit half-point has
\[
X(Q_{ij})=(T+y_i)(T+y_j).
\]
Thus for the \((U,V)\) quotient,
\[
[X(Q_{UV})]=[x/y]\,[T+y_V]
\quad\text{in }\mathbb Q^*/\mathbb Q^{*2}.
\]
The analogous expressions for \((U,W)\) are also available. The unresolved part is to express/control the other factors \([T+y_V]\), \([T+y_W]\) in terms of \(h,r,s,t\) or the master gcd factors. This is the concrete next Kummer calculation; merely knowing \(q^2\mid xyz/h\) does not determine those classes.

### Why the fiber methods do not immediately give a global proof

The genus-three quotient method needs a fixed fiber and a rank-zero/torsion computation on an elliptic quotient. The genus-five method needs rank/Selmer information and correlated local conditions on the three elliptic quotients. None of these rank bounds follows from the elementary identities \(Q=th^2\), \(r^2+k=ts^2\), or \((g/s)^2\mid xyz\) alone.

The productive global question is therefore not "can we push the same valuation at another prime?" It is whether the product-only squareclass identities force the three elliptic Kummer classes into a restricted 2-Selmer subspace uniformly in the fiber parameters. If so, one might get a global descent; if not, the methods may still help fiber-by-fiber but will not solve the unbounded parameter problem.

### Source-reading record

- Peschmann, arXiv:2604.28072: §2.1–2.3 (master-tuple gcd and factorization), §3 (genus-three curve and elliptic quotients), §4.2–4.5 (torsion intersection and rank-zero certification).
- Cipollini, arXiv:2609.14526: §1 (master-tuple and genus-five curve), Lemma 4 (Kummer parity), §2 (full 2-descent and infinity-class elimination), §3 (p-adic height sieve).
- yachi/lean-playground: `MasterTuple.lean`, `MasterTupleGcd.lean`, `Fiber.lean`, and `FiberPairs.lean` document/formalize the master-tuple reduction, gcd split, genus-three quotient and pair-curve descent. The README is an index, not a substitute for checking each proof file.


### Sharpening the Kummer bridge: the first factor is exactly the squareclass of xy

The preceding transfer can be made more intrinsic. Since
\[
T+y_U=\frac vu(a+b)^2,\qquad
x=v(a-b)^2,\quad y=u(m_0-n)^2,
\]
and \(u,v\) are coprime, we obtain
\[
\boxed{[T+y_U]=[v/u]=[xy]\in\mathbb Q^*/\mathbb Q^{*2}.}
\]
Here \([N]\) denotes the squareclass of a nonzero rational number. In terms of the physical cuboid, \(T=B/u\), \(y_U=E/u\), and \(E-B=x\), so
\[
T+y_U=\frac{B+E}{u}=\frac{A^2}{ux}
=\frac{r^2s^2}{ux}.
\]
The last equality uses \((E-B)(E+B)=A^2\) and \(A=rs\). Thus the product-only squareclass \([xy]\) is exactly the Kummer squareclass of the positive linear factor \(T+y_U\) in Cipollini's construction.

For the other two roots, in physical diagonal notation,
\[
y_V=G/u,\qquad y_W=D/u,
\]
so
\[
T+y_V=(B+G)/u,\qquad T+y_W=(B+D)/u.
\]
Their products with the corresponding negative factors are
\[
(T+y_V)(T-y_V)=-C^2/u^2,\qquad
(T+y_W)(T-y_W)=-F^2/u^2.
\]
These identities constrain their paired squareclasses, but do not yet determine either positive class from \(x,y,z,h,r,s,t\). That is the precise missing arithmetic input for making the three elliptic Kummer conditions interact with the product-only normal form.


### The three common-leg descents in our coordinates

The Lean formalization `FiberPairs.lean` and `Descent.lean` expose a second useful route that is more elementary in its input than the genus-five construction. Fix the second Euclid pair and write
\[
U=U_2=m_0^2-n^2=gv,\quad
V=V_2=2m_0n,\quad W=W_2=m_0^2+n^2.
\]
The physical edges are
\[
A=guv=Uu,\quad B=vV_1,\quad C=uV.
\]
Thus choose the common-leg pair of edges \(X=C=Vu\), \(Z=A=Uu\), and third edge \(Y=B\). The perfect-cuboid equations give all three:
\[
\boxed{
B^2+U^2u^2=E^2,\quad
B^2+V^2u^2=G^2,\quad
B^2+W^2u^2=D^2.
}
\]
The first is the face through \(A,B\); the second is the face through \(B,C\); the third is the space diagonal because \(F=uW\) and \(B^2+F^2=D^2\).

Multiplying by \(V^2\) gives the three simultaneous common-leg systems
\[
(VB)^2+U^2(Vu)^2=(VE)^2,
\]
\[
(VB)^2+V^2(Vu)^2=(VG)^2,
\]
\[
(VB)^2+W^2(Vu)^2=(VD)^2.
\]
Consequently the same nonzero solution \((M,e)=(VB,Vu)\) exists for each pair
\[
(V,W),\qquad (U,W),\qquad (U,V).
\]
This is exactly the three-pair reduction formalized in `FiberPairs.lean`. In particular the rational parameter in the two-right-triangles descent is
\[
\frac Me=\frac{VB}{Vu}=\frac Bu=T.
\]
So the genus-five curve's parameter T is also the common-leg ratio used by the elementary 2-descent.

For a coprime positive pair \(p<q\), the common-leg problem is the existence of nonzero rational \(T\) such that \(T^2+p^2\) and \(T^2+q^2\) are squares. It corresponds to the split elliptic curve
\[
Y^2=X(X+p^2)(X+q^2),\qquad X=T^2.
\]
The generic descent in `Descent.lean` starts from such a solution, writes the two square roots as
\[
T=\frac p2\left(k-\frac1k\right)
=\frac q2\left(j-\frac1j\right),
\]
clears coprime numerators and denominators, obtains a divisor \(\lambda\mid pq\), splits the four coprime numerator factors, and derives a positive \(\sigma\mid(q^2-p^2)\lambda'^2\). A 2-descent then says the half-point must lie in a torsion Kummer class if the 2-Selmer group is exhausted by torsion; the torsion translate gives a strictly smaller solution, contradiction. The essential hypothesis is not merely rank zero: the method needs the 2-Selmer image to be exactly the torsion image (equivalently in the paper's stated setup, rank zero and \(\Sha[2]=0\)). The finite congruence certificate checks the remaining algebraic cases, not an arbitrary bounded search.

### What this suggests for the unbounded problem

Every hypothetical cuboid in our product-only branch supplies three simultaneous common-leg solutions, for the three pairs \((V,W),(U,W),(U,V)\), and the same parameter T. The fiber papers eliminate a fiber whenever at least one corresponding elliptic curve has the needed rank/Selmer property. This gives a concrete global target:

\[
\text{Can the product-only constraints force at least one of these three curves
to have torsion-only 2-Selmer image, uniformly in }(m_0,n)?
\]

There is no proof of that at present; it is a genuine arithmetic rank/Selmer question, not a consequence of the valuations already established. Our extra input is the squareclass identity
\[
[T+y_U]=[xy],
\]
and the pairwise-coprime squarefree kernels of x and y. The next test should be to compute the three 2-Selmer/Kummer images symbolically in terms of the master parameters and see whether this product-only class excludes one of the non-torsion classes for every fiber. If it does not, the method still gives a principled fiber-by-fiber program but not a global contradiction.
