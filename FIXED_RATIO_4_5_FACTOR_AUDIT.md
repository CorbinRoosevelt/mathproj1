# Fixed ratio 4/5 — exact reduction and two-factor audit

**Status: exploratory.** This note records an audited factorization of the exact simultaneous-square system. It does not prove or disprove the existence of a 4/5 perfect cuboid. In particular, no branch is discarded merely because \(5\mid k\).

## 1. Exact reversible reduction

Suppose a perfect cuboid has a chosen edge \(4k\) and space diagonal \(5k\). The opposite face diagonal is \(3k\). Let the other edges be \(B=ga\), \(C=gb\), where \(g=\gcd(B,C)\) and \(\gcd(a,b)=1\). Then \(B^2+C^2=9k^2\), so \(H=3k/g\) is an integer and
\[
a^2+b^2=H^2.
\]
If the other two face diagonals are \(U,V\), the quantities \(M=3U/g\), \(N=3V/g\) are integers by the rational-square lemma and satisfy
\[
M^2=25a^2+16b^2,\qquad N^2=16a^2+25b^2.
\]
Conversely, every positive integer solution of
\[
\boxed{a^2+b^2=H^2,\quad M^2=25a^2+16b^2,\quad
N^2=16a^2+25b^2,\quad \gcd(a,b)=1} \tag{1}
\]
gives a cuboid with edges \((4H,3a,3b)\), face diagonals \(3H,M,N\), and space diagonal \(5H\). Thus (1) is exact and reversible.

Swap \(a,b\) if necessary so \(a\) is odd and \(b\) even. Write \(b=2c\). Then \(H,M\) are odd and \(N\) is even, and
\[
M^2+9b^2=25H^2,\qquad N^2+9a^2=25H^2.
\]

## 2. First factorization: the \(M\)-equation

Since \(5H>M>0\),
\[
F_-=\frac{5H-M}{2},\qquad F_+=\frac{5H+M}{2}
\]
are positive integers of opposite parity. Their sum and product are
\[
F_-+F_+=5H,\qquad F_-F_+=\frac{25H^2-M^2}{4}=9c^2.
\]

If an odd prime \(q\) divides both \(F_-\) and \(F_+\), then \(q\mid5H\), \(q\mid M\), and \(q\mid9c^2\). If \(q\ne3,5\), it follows that \(q\mid H,c\), hence \(q\mid a\) from \(H^2=a^2+4c^2\), contradicting \(\gcd(a,2c)=1\). Therefore every common odd prime divisor is among \(3,5\).

Because the product \(9c^2\) is a square, the two factors have the same squarefree part. The common-prime observation shows that this squarefree part is a positive divisor \(d\mid15\). The even factor has even 2-adic valuation because the product is a square and the other factor is odd. Thus there are positive integers \(x,y\), of opposite parity, such that
\[
F_-=d x^2,\qquad F_+=d y^2
\]
(up to interchanging \(x,y\)), and
\[
\boxed{5H=d(x^2+y^2),\qquad b=\frac{2dxy}{3},\qquad d\in\{1,3,5,15\}.} \tag{2}
\]
The divisibility \(3\mid dxy\) is automatic from the integer \(b\); it must not be dropped when \(d=1\) or \(5\).

## 3. Second factorization: the \(N\)-equation

Here \(5H>N>0\), and both factors
\[
G_-=5H-N,\qquad G_+=5H+N
\]
are positive odd integers. Their sum and product are
\[
G_-+G_+=10H,\qquad G_-G_+=25H^2-N^2=9a^2.
\]

If an odd prime \(q\) divides both factors, then \(q\mid5H,N\) and \(q\mid9a^2\). If \(q\ne3,5\), then \(q\mid H,a\), hence \(q\mid b\) from \(H^2=a^2+b^2\), contradicting \(\gcd(a,b)=1\). Thus common prime divisors are again restricted to \(3,5\). The product is a square, so the factors have the same positive squarefree part \(d'\mid15\). There are positive odd integers \(u,v\) such that
\[
G_-=d'u^2,\qquad G_+=d'v^2
\]
(up to interchanging them), and
\[
\boxed{10H=d'(u^2+v^2),\qquad a=\frac{d'uv}{3},\qquad
d'\in\{1,3,5,15\}.} \tag{3}
\]
Again, \(3\mid d'uv\) is a necessary integrality condition.

## 4. A genuine but limited branch restriction modulo 16

Equating the two expressions for \(H\) in (2) and (3) gives
\[
2d(x^2+y^2)=d'(u^2+v^2). \tag{4}
\]
Because \(x,y\) have opposite parity,
\[
x^2+y^2\pmod{16}\in\{1,5,9,13\}.
\]
Because \(u,v\) are odd,
\[
u^2+v^2\pmod{16}\in\{2,10\}.
\]
Checking (4) for \(d,d'\in\{1,3,5,15\}\) leaves exactly
\[
(d,d')\in
\{(1,1),(1,5),(3,3),(3,15),(5,1),(5,5),(15,3),(15,15)\}.
\]
Coprimality of \(a,b\) excludes the pairs \((5,5)\) and \((15,15)\), since \(5\mid d,d'\) would imply \(5\mid a,b\). Thus the current factorization analysis leaves six branches:
\[
\boxed{(d,d')\in\{(1,1),(1,5),(3,3),(3,15),(5,1),(15,3)\}.} \tag{5}
\]

This is only a necessary branch restriction. It does not yet rule out any of the six branches, and it does not imply the old quartic reduction. The factors \(3\) and \(5\) must be retained until their valuations and the integrality conditions in (2)–(3) have been fully resolved.

## 5. A 3-adic elimination of the branch \((1,1)\)

If \(d=d'=1\), integrality in (2)–(3) requires \(3\mid xy\) and \(3\mid uv\). Thus at least one variable in each pair is divisible by \(3\). Reducing
\[
5H=x^2+y^2,\qquad 10H=u^2+v^2
\]
modulo \(3\), if exactly one of \(x,y\) is divisible by \(3\), then \(H\equiv2\pmod3\); if both are divisible, then \(H\equiv0\). If exactly one of \(u,v\) is divisible by \(3\), then \(H\equiv1\pmod3\); if both are divisible, then \(H\equiv0\).

The two expressions for \(H\) therefore cannot agree if exactly one variable in each pair is divisible by \(3\). If both variables in one pair are divisible, equality forces both variables in the other pair to be divisible as well. Then \(a=uv/3\) and \(b=2xy/3\) are both divisible by \(3\), contradicting \(\gcd(a,b)=1\). Hence \((d,d')=(1,1)\) is impossible.

For \((d,d')=(1,5)\), the calculation is consistent when exactly one of \(x,y\) and exactly one of \(u,v\) is divisible by \(3\): both formulas give \(H\equiv2\pmod3\). For \((5,1)\), both give \(H\equiv1\pmod3\). If both variables in either pair were divisible by \(3\), then \(H\equiv0\), forcing both variables in the other pair to be divisible too and hence \(3\mid a,b\); so exactly one variable in each pair is divisible by \(3\) in these two branches.

The three branches with \(3\mid d,d'\), namely \((3,3),(3,15),(15,3)\), automatically give \(3\mid H\) and are not eliminated by this argument. Therefore the necessary branch list is reduced from six to five:
\[
\boxed{(d,d')\in\{(1,5),(3,3),(3,15),(5,1),(15,3)\}.}
\]
This does not eliminate any of the five branches.

## 6. Initial 5-adic branch audit

In the four branches \((1,5),(3,15),(5,1),(15,3)\), exactly one of \(a,b\) is divisible by \(5\): the factor \(d'\) forces \(5\mid a\) in the first two, while \(d\) forces \(5\mid b\) in the latter two; coprimality prevents the other leg from also being divisible by \(5\). These branches therefore retain the divisibility cases that the former M-211 reduction discarded.

The remaining branch \((3,3)\) has
\[
a=uv,\quad b=2xy,\quad 5H=3(x^2+y^2),\quad
10H=3(u^2+v^2).
\]
Reducing modulo \(5\) gives \(x^2+y^2\equiv u^2+v^2\equiv0\pmod5\). Neither pair can have a coordinate divisible by \(5\): if one coordinate in either pair were divisible, the sum congruence would force the other to be divisible, and then \(5\mid a,b\), contrary to coprimality. Thus \(x,y,u,v\) are all units modulo \(5\). The Pythagorean equation then gives
\[
a^2\equiv-1,\quad b^2\equiv-4\pmod5,
\]
so \(H\equiv0\pmod5\). Consequently \(25\mid x^2+y^2\) and \(25\mid u^2+v^2\). Modulo \(25\), the equations imply
\[
(u/x)^4\equiv-4\equiv21\pmod{25}.
\]
This is **not** a contradiction: \(17^4\equiv21\pmod{25}\). Thus this first higher-precision test does not eliminate \((3,3)\). It is important not to misstate the fourth-power residues modulo \(25\); the unit fourth powers are \(\{1,6,11,16,21\}\).

No 5-adic branch has been eliminated by this audit. The four one-leg-divisible-by-5 branches and the \((3,3)\) branch remain open.

## 7. Audit status and next target

**Proved here:** the exact reversible system (1); both factorizations; the restriction of common odd prime divisors to \(3,5\); the squarefree parameters \(d,d'\mid15\); the six-branch necessary condition (5), the 3-adic elimination of (1,1) leaving five branches, and the initial 5-adic analysis (which eliminates none).

**Not proved:** any impossibility result for \(4/5\); elimination of any of the five remaining branches; a complete parametrization by two Pythagorean triples; or validity of the former quartic \(q^2=25p^4+14p^2+25\) for every hypothetical cuboid.

**Next concrete task:** analyze the five branches with the divisibility constraints \(3\mid dxy\), \(3\mid d'uv\), \(\gcd(a,b)=1\), and the original Pythagorean identity. Continue with exact higher 5-adic analysis of the four one-leg-divisible branches and investigate whether the ((3,3)) branch has a global descent; the modulo-25 test alone does not obstruct it.