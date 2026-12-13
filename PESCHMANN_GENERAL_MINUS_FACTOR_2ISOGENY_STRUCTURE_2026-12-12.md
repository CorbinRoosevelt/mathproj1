# General rational 2-isogeny structure of the minus Prym factor

Date: 2026-12-12

This note records a uniform calculation for the minus elliptic factor in the Peschmann genus-five square-value cover. It generalizes the shape of the (s=4) calculation, but **does not assert that the rank is always zero**.

Let (s=a/b), with (a,binmathbb Q), (ab(a^2-b^2)
e0), and put
[
d=a^2+b^2,qquad
c=rac{a^4-6a^2b^2+b^4}{d^2}.
]
Then
[
2(1+c)=rac{4(a^2-b^2)^2}{d^2}
       =left(rac{2(a^2-b^2)}dight)^2,
qquad
2(1-c)=rac{16a^2b^2}{d^2}
       =left(rac{4ab}dight)^2.
]

The minus quartic factor is
[
E_-^{(4)}:quad eta^2=h^4-2ch^2+1.
]
The standard quartic-to-cubic map
[
X=2rac{eta+1}{h^2},qquad
Y=2hleft(left(rac{eta+1}{h^2}ight)^2-1ight)
]
gives
[
Y^2=(X^2-4)(X-2c).
]
After translating (x=X+2), this becomes
[
E:quad y^2=x(x-4)(x-r),qquad
r=2(1+c)=rac{4(a^2-b^2)^2}{d^2}.
]
Thus (E) has full rational 2-torsion, and its three roots are (0,4,r). Moreover, (r) and (4-r) are both rational squares:
[
r=left(rac{2(a^2-b^2)}dight)^2,qquad
4-r=left(rac{4ab}dight)^2.
]

The point above (h=1), with (eta=4ab/d), maps to
[
P=left(
rac{4(a+b)^2}{d},
rac{16ab(a+b)^2}{d^2}
ight).
]
It is a rational point of order four: direct duplication on (E) gives
[
2P=(4,0).
]
The other sign (eta=-4ab/d) gives another rational half of ((4,0)):
[
P'=left(
rac{4(a-b)^2}{d},
-rac{16ab(a-b)^2}{d^2}
ight),qquad 2P'=(4,0).
]
These formulae are valid whenever the displayed denominators are nonzero; exceptional parameter values where the quartic degenerates must be treated separately.

For the 2-isogeny with kernel ((0,0)), write
[
E: y^2=x^3+A x^2+B x,quad A=-(4+r),quad B=4r.
]
The 2-isogenous curve is
[
E': y^2=x^3-2A x^2+(A^2-4B)x
=xigl(x+(2+sqrt r)^2igr)
   igl(x+(2-sqrt r)^2igr).
]
Since (sqrt r=2(a^2-b^2)/d), this simplifies to
[
E':quad
y^2=xleft(x+rac{16a^4}{d^2}ight)
       left(x+rac{16b^4}{d^2}ight).
]
In particular, the isogenous curve also has full rational 2-torsion. This is a useful uniform input for a complete 2-isogeny descent: both curves are split, and the original curve has a visible rational 4-torsion point.

**What this does not prove.** The rational 4-torsion point is not a rank bound. The (s=4) rank-zero result used additional local exclusions in the two Kummer images. Those exclusions must be redone as functions of (a,b); they cannot be inferred from the square identities above. In particular, no uniform rank-zero statement is claimed here.

For the previously treated (s=4) specialization, (a=4,b=1,d=17), so (r=900/289). Scaling (x) by (289/4) recovers the integral cubic (y^2=x(x-225)(x-289)) used in the rank-zero descent.
