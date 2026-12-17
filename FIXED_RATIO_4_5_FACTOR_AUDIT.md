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

## 7. Exclude the four branches with \(5\mid a\) or \(5\mid b\)

The four branches
\[
(1,5),\quad(3,15),\quad(5,1),\quad(15,3)
\]
force exactly one of \(a,b\) to be divisible by \(5\). In each, the other leg is not divisible by \(5\), by \(\gcd(a,b)=1\). Hence
\[
H^2=a^2+b^2\not\equiv0\pmod5,
\]
so \(5\nmid H\).

The converse cuboid associated to (1) has edges \((4H,3a,3b)\). It is primitive: \(3\nmid H\), since \(3\mid H\) and \(H^2=a^2+b^2\) would force \(3\mid a,b\); and any common prime divisor of all three edges would then divide \(a,b\), or be \(2\), which is excluded by \(a\) odd. Thus we may apply the following reduction directly with \(k=H\).

Let \(B\) be the one of \(a,b\) divisible by \(5\), and let \(C\) be the other. Write \(B=5U\). Then
\[
C^2+(5U)^2=H^2,\qquad \gcd(C,U)=1,\qquad5\nmid C.
\]
The face diagonal on the face with edges \(4H,3C\) has square
\[
16H^2+9C^2=25(C^2+16U^2).
\]
It follows that \(v^2=C^2+16U^2\) for an integer \(v>0\), and therefore
\[
v^2+(3U)^2=H^2.
\]
Both Pythagorean triples
\[
(C,5U,H),\qquad(v,3U,H)
\]
are primitive. For the second, if a prime divided \(v,3U\), the identity \(v^2=C^2+16U^2\) would force it to divide \(C,U\), contradicting \(\gcd(C,U)=1\).

We now parameterize these two primitive triples, treating both parities of \(U\).

### \(U\) even

For coprime opposite-parity positive integers \(m>n\), \(r>s\), Euclid's parametrization gives
\[
5U=2mn,\quad C=m^2-n^2,\quad H=m^2+n^2,
\]
\[
3U=2rs,\quad v=r^2-s^2,\quad H=r^2+s^2.
\]
Set \(T=H/(mn)\), \(A=C/(mn)\), \(B_0=v/(rs)\). Since \(rs=3mn/5\),
\[
A^2=T^2-4,\qquad B_0^2=\frac{25}{9}T^2-4.
\]
With \(p=(T+A)/2=m/n>1\), we have \(T=p+p^{-1}\). Substitution yields
\[
(3pB_0)^2=25p^4+14p^2+25.
\]

### \(U\) odd

Euclid's parametrization instead gives
\[
C=2mn,\quad 5U=m^2-n^2,\quad H=m^2+n^2,
\]
\[
v=2rs,\quad 3U=r^2-s^2,\quad H=r^2+s^2.
\]
Set \(T=H/(5U)\), \(A=C/(5U)\), \(B_0=v/(3U)\). Then
\[
A^2=T^2-1,\qquad B_0^2=\frac{25}{9}T^2-1.
\]
With \(p=T+A=(m+n)/(m-n)>1\), \(T=(p+p^{-1})/2\), and
\[
(6pB_0)^2=25p^4+14p^2+25.
\]

Thus every one of these four branches yields a rational solution with \(p>1\) of
\[
q^2=25p^4+14p^2+25. \tag{6}
\]

### Hand-checked descent for the quartic

The birational map
\[
X=\frac{q+5}{p^2},\qquad Y=(X^2-25)p,\qquad
x=10X+14,\quad w=10Y
\]
sends (6), for \(p\ne0\), to
\[
E:\quad w^2=x(x-64)(x+36).
\]
The inverse parameter is
\[
p=\frac{10w}{(x-14)^2-2500}. \tag{7}
\]
The exceptional denominator points \(x=64,-36\) correspond to \(X=5,-5\), neither of which can arise from (6) with finite \(p\ne0\).

Write \(E:y^2=x^3-28x^2-2304x\). Its 2-isogenous curve is
\[
E':y^2=x^3+56x^2+10000x.
\]
For \(E\), the possible signed squareclasses are \(\pm1,\pm2,\pm3,\pm6\). The classes \(1,-1\) occur at \(O,(0,0)\). The quartic covering for each of \(d=\pm2\) has, modulo \(25\), right-hand residues
\[
\{2,3,7,8,12,13,17,18,22,23\},
\]
disjoint from the square residues modulo \(25\). For each of \(d=\pm3,\pm6\), the right-hand residues modulo \(9\) are
\[
\{2,3,5,6,8\},
\]
disjoint from the square residues modulo \(9\). Hence \(|\alpha_E|=2\).

For \(E'\), the quadratic factor \(x^2+56x+10000\) is everywhere positive, so real points have \(x\ge0\); the only possible classes are \(1,2,5,10\). Classes \(1,5\) occur at \(O\) and \((20,480)\). For \(d=2,10\), the covering quartics have right-hand residues modulo \(16\), respectively,
\[
\{2,8\},\qquad\{8,10\},
\]
neither containing a square residue. Thus \(|\alpha_{E'}|=2\). The 2-isogeny rank formula gives
\[
2^{\operatorname{rank}E(\mathbb Q)+2}=2\cdot2,
\qquad \operatorname{rank}E(\mathbb Q)=0.
\]

The discriminant is \(2^{24}3^45^4\). Direct counts give
\[
\#E(\mathbb F_7)=8,\qquad \#E(\mathbb F_{11})=16.
\]
Prime-to-characteristic injectivity of reduction bounds the rational torsion subgroup by \(8\). The eight distinct points
\[
O,\ (0,0),\ (64,0),\ (-36,0),\
(144,\pm1440),\ (-16,\pm160)
\]
lie on \(E\), so they exhaust \(E(\mathbb Q)\). Under (7), the inverse parameters at the relevant affine points are
\[
\begin{array}{c|c}
(x,w)&p\\ \hline
(0,0)&0\\
(144,\pm1440)&\pm1\\
(-16,\pm160)&\mp1.
\end{array}
\]
The points \(x=64,-36\) have zero denominator in (7) and cannot come from a finite quartic parameter, as already noted. The point at infinity is not in the affine image either. Therefore no point on (6) has \(p>1\), contradiction.

**Conclusion for this part:** all four branches with exactly one of \(a,b\) divisible by \(5\) are impossible.

## 8. Eliminate the apparent \((3,3)\), \((3,15)\), and \((15,3)\) branches modulo 3

The 5-adic subsection above examined \((3,3)\) and found \(5\mid H\). That calculation is correct but missed the simpler decisive obstruction: whenever \(3\mid d\), equation (2) gives
\[
5H=d(x^2+y^2)\quad\Longrightarrow\quad3\mid H.
\]
But \(a^2+b^2=H^2\) with \(\gcd(a,b)=1\) makes \(3\nmid H\). Indeed, if \(3\mid H\), then \(a^2+b^2\equiv0\pmod3\); since the only square residues modulo \(3\) are \(0,1\), this forces \(3\mid a,b\), a contradiction.

Thus all three remaining modulo-\(16\) branches with \(3\mid d\),
\[
(3,3),\qquad(3,15),\qquad(15,3),
\]
are impossible. The branch \((1,1)\) was already eliminated by the two-factor modulo-\(3\) comparison in §5. Consequently the only possible squarefree branches are
\[
\boxed{(d,d')=(1,5)\quad\text{or}\quad(5,1).}
\]

In either surviving branch exactly one of \(a,b\) is divisible by \(5\): \(d'=5\) forces \(5\mid a\) in the first, while \(d=5\) forces \(5\mid b\) in the second. Coprimality makes the other leg a 5-adic unit, so \(5\nmid H\). These are precisely the two cases already excluded by the quartic descent in §7.

Therefore every branch of the exact factorization has been eliminated. The exceptional fixed ratio \(4/5\) is impossible.

## 9. Final audit status and scope

**Proved:** the exact reversible system (1); both factorizations; common odd prime support \(\{3,5\}\); squarefree parameters \(d,d'\mid15\); the modulo-\(16\) branch list; the modulo-\(3\) elimination of \((1,1)\); the modulo-\(3\) elimination of every branch with \(3\mid d\); and the hand-checked 2-isogeny descent excluding the two remaining branches \((1,5),(5,1)\).

**Theorem:** no perfect cuboid has edge-to-space-diagonal ratio \(4/5\).

**Scope:** this is a fixed-ratio exclusion only. It does not solve the unrestricted perfect-cuboid problem.

**Audit note:** the 5-adic analysis of the \((3,3)\) branch in §6 is a correct but unnecessary detour; §8 eliminates that branch immediately modulo \(3\). The modulo-\(25\) fourth-power condition is soluble and is not used as an obstruction.## 9. Audit status and next target

**Proved here:** the exact reversible system (1); both factorizations; the restriction of common odd prime divisors to \(3,5\); squarefree parameters \(d,d'\mid15\); the modulo-\(16\) branch list; the modulo-\(3\) elimination of \((1,1)\); the initial 5-adic analysis; and the exclusion of the four branches with exactly one of \(a,b\) divisible by \(5\), using the fully audited quartic and hand-checked 2-isogeny descent.

**Not proved:** impossibility of the remaining \((3,3)\) branch. This branch has \(5\mid H\), so the old quartic reduction does not apply. No global descent for it has yet been found.

**Next concrete task:** develop a global descent for the remaining \((3,3)\) branch, preserving
\[
a=uv,\quad b=2xy,\quad
5H=3(x^2+y^2),\quad 10H=3(u^2+v^2),\quad
a^2+b^2=H^2,\quad\gcd(a,b)=1.
\]
The modulo-\(25\) condition \((u/x)^4\equiv21\pmod{25}\) is soluble and is not an obstruction.