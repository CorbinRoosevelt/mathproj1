# Rational pencil through the coordinate node: exact branch count

Date: 2026-12-09  
Branch: `research/internet-update-2026-12-09`

## Statement

A hypothetical product-only cuboid has rational coordinates `x>y>z>0`. Put

```
c = y/x in Q, 0<c<1, and t = z/x.
```

The projective point `[x:y:z]` lies on the line through the rational branch node `P_z=[0:0:1]), with equation `y=cx). Parametrize it by `[x:y:z]=[1:c:t]).

The first double-plane K3 cover restricts to

```
E_c: kappa^2 = (1+c^2)(1-t^2)(c^2-t^2).
```

For every `0<c<1), the four branch points `t=±1, ±c` are distinct, so the normalization of `E_c` has genus one.

On this curve,

```
m = ct
S = 1+c^2-t^2
Q = (1+c^2)t^2-c^2
m^2-kappa^2 = S Q.
```

## Exact odd-place count for the second cover

Restrict `f=mS/(m-kappa)` to `E_c). Its divisor has exactly eight odd places over the algebraic closure.

1. **Two points over t=0.** Here `kappa` is nonzero, `S=1+c^2` is nonzero, and `m=ct` has a simple zero. Thus f has a simple zero at each of the two points.

2. **One point over each root of S=0.** The roots are `t=±sqrt(1+c^2)`. At each, `kappa=±m`. The point with `kappa=-m` is a simple zero of f. At the point with `kappa=m`, the zero of S cancels the zero of `m-kappa), because `(m-kappa)(m+kappa)=SQ` and both `m+kappa` and Q are nonzero there. Thus there is exactly one odd place above each of the two roots of S.

3. **One point over each root of Q=0.** The roots are `t=±c/sqrt(1+c^2)`. Here S is nonzero and `kappa=±m`. At the point with `kappa=m`, `m-kappa` has a simple zero and f has a simple pole. The other point is regular. Thus there is exactly one odd place above each root of Q.

4. **Two points over t=infinity.** With `u=1/t), write `kappa=lambda/u^2), where

```
lambda^2 = (1+c^2)(u^2-1)(c^2*u^2-1).
```

At u=0, `lambda=±sqrt(1+c^2)), giving two distinct points. Direct substitution gives

```
f = c((1+c^2)u^2-1) / (u(cu-lambda)),
```

which has a simple pole at each point.

All eight places are distinct for `0<c<1`. At the four first-cover branch points `t=±1, ±c), both mS and m-kappa are nonzero, so there are no further odd places. The listed zeros and poles exhaust the divisor.

Therefore

```
b(E_c)=8.
```

The second double cover of the normalization of E_c is connected and has genus

```
g = 2*1 - 1 + 8/2 = 5.
```

## Consequence and limitation

Every hypothetical cuboid point lies on one of these rational-slope fibers, and for each fixed rational `c in (0,1)` its lift lies on a genus-five curve. Faltings therefore gives finitely many rational points on each *fixed* fiber.

This is not a global finiteness proof: the slope `c=y/x` varies over infinitely many rational values. A countable union of finite sets need not be finite. Nor does this classify horizontal rational or elliptic curves in the Vojta exceptional set. The result does show that the natural pencil through P_z contributes no low-genus lifted fibers for cuboid slopes; its rational-slope fibers lift to genus five.

The exact symbolic identities and noncollision conditions are checked by `verify_rational_line_pencil_branch_count.py`. This is a reproducible algebraic audit, not formal proof-assistant verification.


## Cross-program links (second-generation)

SIX_SPLIT_LINE_CURVES_K3_AUDIT_2026-12-09.md concerns a different family of split-line curves; ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md uses the genus-5 lift in the Vojta exceptional-curve reduction. Both belong to the auxiliary product-only K3/double-cover setting and must not be identified with Stoll-Testa fibrations without an explicit birational map and branch-divisor comparison.
