# The s=4 genus-five cover is an étale double cover of its genus-three quotient

**Date:** 2026-12-12  
**Status:** exact function-field identity and ramification calculation. This identifies a two-dimensional Prym variety; it does not determine its rational points.

## 1. The genus-three quotient

Put
[
c=\frac{161}{289},\quad \lambda=c^2=\frac{25921}{83521},\quad
r=1-\lambda=\frac{57600}{83521}=\left(\frac{240}{289}\right)^2.
]
The genus-three quotient of the genus-five curve is
[
D:\quad t^4=\frac{4(u-4\lambda)}{u(u-4)}. \tag{1}
]
Set
[
S=\frac{16\lambda}{u}-2(1+\lambda).
]
A direct substitution gives
[
D:\quad t^4=\frac{(S-2r)(S+2(1+\lambda))}{4(S+2r)}. \tag{2}
]
The four branch values on the (S)-line are (2r,-2(1+\lambda),-2r,\infty), all with exponent coprime to 4. Riemann--Hurwitz gives genus 3.

## 2. The genus-five curve as a quadratic extension

The original genus-five curve is
[
C:\quad t^4=\frac{4(q^2-4\lambda)}{q^2(q^2-4)},\qquad u=q^2. \tag{3}
]
Over the function field of (D), it is obtained by adjoining (q=\sqrt u).

Define
[
Z=\frac{2c\,t^2(u-4)q}{u}.
]
Using (1), exact simplification gives
[
\boxed{Z^2=S^2-4r^2.} \tag{4}
]
Conversely, equation (4) recovers
[
q=\frac{Zu}{2c\,t^2(u-4)}
]
generically. Hence
[
\boxed{\mathbb Q(C)=\mathbb Q(D)\bigl(\sqrt{S^2-4r^2}\bigr).}
]

## 3. The double cover is étale

On (D), the map (S:D\to\mathbb P^1) has degree four. At the unique point (P_+) over (S=2r), the local order of (S-2r) is 4. At the unique point (P_-) over (S=-2r), the local order of (S+2r) is 4. At the unique point (P_\infty) over infinity, (S) has pole order 4.

It follows that
[
\operatorname{div}_D(S^2-4r^2)=4P_++4P_--8P_\infty.
]
Every valuation is even, so the quadratic extension (4) is unramified. It is nontrivial because the original Kummer cover (3) is geometrically connected: its defining function has odd valuations, for example at (q=2c).

Riemann--Hurwitz for this étale degree-two map gives
[
2g(C)-2=2(2g(D)-2),\qquad g(C)=5.
]

## 4. Prym consequence

The étale double cover (C\to D), with (g(D)=3), has a Prym variety
[
\operatorname{Prym}(C/D)=\ker(\operatorname{Nm}:J(C)\to J(D))^0
]
of dimension (g(C)-g(D)=2). Thus the genus-five obstruction is an étale double cover of an explicit cyclic genus-three curve, and its Prym is an abelian surface.

The associated nontrivial 2-torsion class on (J(D)) is represented by the half-divisor
[
2P_++2P_--4P_\infty.
]
It is nontrivial: if it were principal, (S^2-4r^2) would be a square in (\mathbb Q(D)), contradicting connectedness of (3).

## 5. What remains

This gives a concrete Prym target for further arithmetic: determine rational points on (C), or the relevant norm/Prym conditions attached to this nontrivial 2-torsion class on (D). It does not show that the Prym has rank zero, nor that (C(\mathbb Q)) consists only of the degenerate points.
