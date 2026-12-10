# Rational pencil through the coordinate node: exact branch count

Date: 2026-12-09  
Branch: `research/internet-update-2026-12-09`

## Statement

Let a hypothetical product-only cuboid give rational coordinates (x>y>z>0). Put
[
c=y/xinmathbb Q,qquad 0<c<1,qquad t=z/x.
]
The projective point ([x:y:z]) lies on the line through the rational branch node (P_z=[0:0:1]) and has line equation (y=cx). Parametrize this line by ([x:y:z]=[1:c:t]).

The first double-plane K3 cover restricts to the curve
[
E_c:quad kappa^2=(1+c^2)(1-t^2)(c^2-t^2).
]
For every rational (cin(0,1)), the four branch points (t=pm1,pm c) are distinct, so the normalization of this curve has genus one.

On this curve,
[
m=ct,qquad S=1+c^2-t^2,qquad
Q=(1+c^2)t^2-c^2,
]
and the identity
[
m^2-kappa^2=SQ
]
holds.

## Exact odd-place count for the second cover

Restrict (f=mS/(m-kappa)) to (E_c). Its divisor has exactly eight odd places over the algebraic closure:

1. **Two points over (t=0).** Here (kappa
e0), (S=1+c^2
e0), and (m=ct) has a simple zero. Thus (f) has a simple zero at each of the two points.

2. **One point over each root of (S=0).** The roots are (t=pmsqrt{1+c^2}). At each, (kappa=pm m). The point with (kappa=-m) is a simple zero of (f). At the point with (kappa=m), the zero of (S) cancels the zero of (m-kappa), because
   [
   (m-kappa)(m+kappa)=SQ
   ]
   and (m+kappa) and (Q) are nonzero there. Thus there is exactly one odd place above each of the two roots of (S).

3. **One point over each root of (Q=0).** The roots are (t=pm c/sqrt{1+c^2}). Here (S
e0), and (kappa=pm m). At the point with (kappa=m), (m-kappa) has a simple zero and (f) has a simple pole. The other point is regular. Thus there is exactly one odd place above each root of (Q).

4. **Two points over (t=infty).** With (u=1/t), write (kappa=lambda/u^2), where
   [
   lambda^2=(1+c^2)(u^2-1)(c^2u^2-1).
   ]
   At (u=0), (lambda=pmsqrt{1+c^2}), giving two distinct points. Direct substitution gives
   [
   f=rac{c((1+c^2)u^2-1)}{u(cu-lambda)},
   ]
   which has a simple pole at each point.

All eight places are distinct for (0<c<1). At the four branch points (t=pm1,pm c), (mS
e0) and (m-kappa=m
e0), so there are no further odd places. The listed zeros and poles exhaust the divisor.

Therefore
[
oxed{b(E_c)=8.}
]
The second double cover of the normalization of (E_c) is connected and has genus
[
g=2(1)-1+rac82=5.
]

## Consequence and limitation

Every hypothetical cuboid point lies on one of these rational-slope fibers, and for each fixed rational (cin(0,1)) its lift lies on a genus-five curve. Faltings therefore gives finitely many rational points on each *fixed* fiber.

This is not a global finiteness proof: the slope (c=y/x) varies over infinitely many rational values. A countable union of finite sets need not be finite. Nor does this classify horizontal rational or elliptic curves in the Vojta exceptional set. The result does show that the natural pencil through (P_z) contributes no low-genus lifted fibers for cuboid slopes; its generic rational-slope fibers lift to genus five.

The exact symbolic identities and noncollision conditions are checked by `verify_rational_line_pencil_branch_count.py`. This is a reproducible algebraic audit, not formal proof-assistant verification.
