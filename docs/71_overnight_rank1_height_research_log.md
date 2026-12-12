# 71. Overnight research log: rank-one height-tail work (2026-12-12)

This log records the durable results from the 2026-12-12 run and, importantly, the correction to one invalid inference. It is a mathematical working note, not a reassessment of the 968-fiber result.

## Established results

### A. Finite-disk sigma/division-polynomial quotient

For good reduction at p and a residue disk whose reduced elliptic point has order m prime to p, the m-torsion group scheme is finite étale. Multiplication by m has unit tangent map. The sigma numerator and the normalized division polynomial therefore have simple zeros with unit linear coefficients at the unique torsion lift. For the standard primitive division-polynomial normalization, their quotient after cancellation is an integral analytic unit.

Pullback through the integral maps
\[
P_{ij}=(T^2,T y_i y_j),\qquad P_A=(T^2,y_Uy_Vy_W)
\]
preserves units, including at ramification points. The general prime-to-p form is recorded in [doc 67](67_integral_sigma_unit_and_scalar_invariance.md).

Bianchi's residue-disk identity is for the full local-height splitting
\[
2D_2(Q)+\gamma\operatorname{Log}(Q)^2
=-\frac{2}{m^2}\log_p\left(\frac{\sigma_p^{(\gamma)}(mQ)}{f_m(Q)}\right),
\]
not for \(D_2\) alone. This is the local-height term used in the height equation.

### B. Exact arithmetic checks across the eight rank-one rows

The new checker [scripts/check_rank1_height_scalar_integrality.py](../scripts/check_rank1_height_scalar_integrality.py) encodes all eight Table (14) fibers and all their sieve primes. Independent integer arithmetic in this run verified all 38 quotient-curve/prime rows:
- good ordinary reduction;
- \(p\nmid\#E(\mathbb F_p)\);
- odd-prime multiplicative component indices only in \(\{2,4,8\}\);
- at 2, \(v_2(c_4)=4\), with \(v_2(\Delta)\in\{12,16,32\}\), and no possible component correction denominator divisible by a sieve prime.

All 19 genus-five fiber/prime pairs also have good reduction: \(p\nmid UVW\) and \(U^2,V^2,W^2\) are pairwise distinct modulo p.

These checks establish the hypotheses for prime-to-p residue-disk multiplication and p-integral local-height component corrections. They are not p-adic height or logarithm evaluations.

### C. Infinity charts

For all eight sign triples at infinity, write
\[
s_i(z)=\epsilon_i\sqrt{1+d_i^2z^2}
\in\epsilon_i(1+z^2\mathbb Z_p[[z^2]]).
\]
The formal parameters on every pairwise quotient and on \(E_A\) are \(z\) times even units. For any quotient pair used in Table (14), the ratio of formal parameters is a sign times an even unit. Since normalized sigma functions are odd and \(\log_p(\pm1)=0\), the local-height difference is even and starts in degree two. The elliptic logarithms are odd, so their squares also start in degree two.

Thus, under the displayed invariant-differential normalization, the full \(\rho\) has zero constant and linear terms at infinity. No separate sign-by-sign series expansion is needed. See [doc 70](70_infinity_chart_and_improved_rank1_tail.md).

### D. Scalar point-independence

On a rank-one elliptic curve, \(h_p(P)/\log_p(P)^2\) is the same for every non-torsion rational point: if \(P=nG+T\) with T torsion, height scales by \(n^2\), logarithm by n, and both kill torsion. This means a convenient rational non-torsion point may replace a named generator, but it does not remove the need to evaluate its logarithm.

## Critical correction: p-integrality does not bound the scalar

The valid local/global inclusions under the standard normalization are
\[
h_p(P)\in p\mathbb Z_p,\qquad \log_p(P)\in p\mathbb Z_p.
\]
It is **invalid** to infer from these that
\[
v_p\left(h_p(P)/\log_p(P)^2\right)\ge-1.
\]
The valuation of the logarithm may be greater than 1, and no upper bound for it has been proved. Therefore the scalar budget \(c\) is not automatic. The earlier proposed \(c=1\) and degree-19 retention conclusions have been withdrawn in docs 34, 35, 66, 68, 69, and 70.

The correct all-order statement remains conditional:
\[
v_p([s^N]\rho)\ge
-c-2\lfloor\log_p(N+1)\rfloor,
\qquad
c=\max\{0,-v_p(\alpha_B),-v_p(\alpha_C)\},
\]
with the adaptive cutoff test in [doc 66](66_scalar_valuation_adaptive_tail_cutoff.md). The published sufficient choice \(c=4\), first omitted degree 23, remains the supported cutoff unless a sharper scalar valuation is certified.

## Current exact bottlenecks

1. Determine or rigorously bound \(v_p(\log_p(G))\) for a rational non-torsion point on each rank-one quotient, together with the corresponding height valuation and exact normalization. The p-integrality statements alone do not do this.
2. Match the companion's exact invariant differential and height normalization to the displayed models; at infinity, transport any constant unit explicitly.
3. Keep finite retained-coefficient precision separate from the all-order tail estimate.

No scalar value, improved scalar budget, or improved truncation cutoff is claimed by this log.


## E. New exact reduction: the logarithm valuation is rational-coordinate data

[Doc 72](72_exact_elliptic_log_valuation_from_rational_points.md) proves the following useful strengthening. For p>=5 and a good integral Weierstrass model, if t is the formal parameter of a point in the formal group, then
[
log_p(P)=t+sum_{nge2}c_nt^n/n,qquad c_ninmathbb Z_p,
]
and for v_p(t)>=1 every nonlinear term has strictly greater valuation than t. Hence
[
v_p(log_p(P))=v_p(t(P)).
]
For an arbitrary rational point, multiply by its reduction order m (a p-adic unit) to enter the formal group. Additivity then gives
[
v_p(log_p(P))=v_p(t([m]P)).
]
The right side is computed exactly from rational coordinates and the rational group law. Thus no high-precision p-adic logarithm calculation is needed to determine its valuation once an explicit non-torsion rational point is known.

This does **not** solve the scalar: the p-adic height numerator still needs a normalization-certified computation, and an explicit rational non-torsion point in the exact quotient model has not yet been located. A bounded search over small integral x-coordinates is not exhaustive and is not evidence of rank zero.

The checker script's stale docstring claiming an automatic scalar lower bound was also corrected; the script is explicitly documented as not evaluating heights or logarithms.


A small exact integral-point search on the (38,29) pair found one integral point on each displayed curve in the negative-x interval, but both are order-four torsion:
[
(-1329012,2127748212)in E_{UV}(mathbb Q),quad
(-1377855,2317552110)in E_{UW}(mathbb Q),
]
with [2]P=(0,0). They are recorded in doc 72 only to prevent their accidental reuse as generators. This bounded integral search found no usable non-torsion point; it is not a search over all rational points.


## Follow-up: certified points recovered and logarithm denominator closed

On 2026-12-12, the exact rank-one basis records were retrieved from
`14_RANK_ONE_HEIGHT_KUMMER/PROOF.txt` on branch
`968-fibers-(Cipollini)`. The (38,29) raw-model points are
[
G_{UV}=(-13257884895009732/6990464881,,
1714869611348469636555612/584465778235529),
]
[
G_{UW}=(431726287195461825/118897216,,
283887650026225262679292575/1296455243264).
]
Both satisfy the raw curve equations exactly. Their reductions have orders
4,2 on (E_{UV}) at 11,13 and 8,4 on (E_{UW}) at 11,13. Exact rational
multiplication by those orders gives formal parameters of valuation exactly
one in all four cases. Hence all four normalized logarithms have valuation
exactly one.

The scalar audit therefore simplifies to
[
v_p(\alpha_{E,p})=v_p(h_p(G_E))-2.
]
The proof note's stated sufficient bound (v_p(\alpha_{E,p})\ge-3)
would amount to (v_p(h_p(G_E))\ge-1) for these points. The exact
logarithm calculation is independently reproduced in docs/72. The height
numerator and its normalization are still not independently evaluated here;
no scalar valuation is claimed.
