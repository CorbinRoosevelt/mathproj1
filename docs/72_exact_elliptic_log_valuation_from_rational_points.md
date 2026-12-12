# 72. Exact valuation of a rank-one elliptic logarithm from rational coordinates

Date: 2026-12-12

## Purpose

The scalar bottleneck is
\[
\alpha_p=\frac{h_p(G)}{\log_p(G)^2}.
\]
The denominator has been treated as if its valuation required a long p-adic logarithm computation. For a rational point on a good integral Weierstrass model, that is unnecessary: once the point is moved into the formal group, the valuation of its formal logarithm is exactly the valuation of its formal parameter.

This does **not** compute \(\alpha_p\), because the numerator \(h_p(P)\) remains to be evaluated. It does isolate the denominator valuation as an exact rational-arithmetic problem.

## 1. Formal-log valuation lemma

Let \(p\ge5\), let \(E/\mathbb Q_p\) have good reduction with an integral Weierstrass equation, and let \(t=-x/y\) be its standard parameter at the identity. Normalize the formal logarithm as
\[
\ell(t)=t+\sum_{n\ge2} c_n\frac{t^n}{n},
\qquad c_n\in\mathbb Z_p.
\]
If \(t\in p\mathbb Z_p\) and \(r=v_p(t)\ge1\), then
\[
v_p\left(c_n\frac{t^n}{n}\right)
\ge nr-v_p(n)>r\qquad(n\ge2).
\]
Indeed \((n-1)r>v_p(n)\) for every \(n\ge2\) when \(p\ge5\). Thus the linear term is the unique term of least valuation, and
\[
\boxed{v_p(\ell(t))=v_p(t).}
\]
This is an exact equality, not merely a lower bound. It is unaffected by higher formal-log coefficients.

If a different invariant differential is used, the logarithm is multiplied by its exact scaling factor. The valuation changes by the valuation of that factor; record it rather than silently treating it as a unit.

## 2. Move an arbitrary rational point into the formal group

Let \(P\in E(\mathbb Q)\) be non-torsion.

- If \(P\) reduces to the identity, it is already in the formal group. Take \(m=1\).
- Otherwise let \(m\) be the exact order of its reduction in \(E(\mathbb F_p)\). Then \(p\nmid m\), and \([m]P\) lies in the formal group.

Since the p-adic elliptic logarithm is a group homomorphism,
\[
\log_p([m]P)=m\log_p(P).
\]
As \(m\) is a p-adic unit,
\[
v_p(\log_p(P))
=v_p(\log_p([m]P))
=v_p(t([m]P)).
\tag{1}
\]
The right side is computed exactly from rational coordinates. There is no truncation precision issue and no possibility of cancellation between terms of the formal logarithm.

For a rational point reducing to a finite point, compute \(m\) by exact arithmetic in the finite group and compute \([m]P\) using the rational group law. For a point reducing to the identity, compute \(t(P)=-x(P)/y(P)\) directly. Rational valuations are differences of integer prime valuations.

## 3. Consequence for the scalar audit

On a rank-one curve, the ratio \(h_p(P)/\log_p(P)^2\) is independent of the choice of non-torsion rational point. Therefore any convenient rational non-torsion point can be used:

1. Find one explicit rational non-torsion point \(P\).
2. Determine \(v_p(\log_p(P))\) exactly by (1).
3. Compute \(h_p(P)\) with a normalization-certified p-adic height routine.
4. Determine \(v_p(h_p(P))\) to sufficient precision, with a nonzero leading digit.
5. Subtract twice the exact logarithm valuation.

This turns the scalar valuation into
\[
v_p(\alpha_p)=v_p(h_p(P))-2v_p(t([m]P)),
\]
with only the height numerator still requiring p-adic computation.

An important practical implication: once a rational point is known, increasing the precision of the elliptic-logarithm computation is wasted effort for the purpose of determining its valuation. The valuation is already exact.

## 4. Model and differential caveats

The formula above is stated for a good integral Weierstrass model and its standard parameter. If the rational point or curve is transported through
\[
x=u^2x'+r,\qquad y=u^3y'+u^2sx'+t,
\]
then the invariant differential and formal parameter must be transported with the same change of variables. In particular, \(dx/(2y)\) scales by the corresponding unit or nonunit factor dictated by \(u\). The exact valuation of the logarithm in the package's normalization is the valuation from (1) plus the valuation of this differential conversion.

The reduction order \(m\) must be computed on the chosen good model, not inferred from a different equation without transporting the point.

## 5. Immediate application to the (38,29) pair

The two displayed curves are
\[
E_{UV}:y^2=x(x+603^2)(x+2204^2),\qquad
E_{UW}:y^2=x(x+603^2)(x+2285^2).
\]
At \(p=11,13\), the prior exact finite-field checks show \(p\nmid\#E(\mathbb F_p)\). Thus every finite reduction order is a p-adic unit, and any rational point can be moved into the formal group by an integer prime to p.

The missing input is now very specific: an explicit rational non-torsion point on each quotient curve, in the exact model used for the height. The scalar-invariance result means it need not be a saturated generator. Once such a point is supplied, the logarithm valuation is an exact rational computation; only the height valuation needs a p-adic routine.

No such rational point or scalar valuation is asserted in this note. The note does not claim the \(-4\) budget.

## 6. A warning about the search for points

A bounded search over small integral x-coordinates is not a search over all rational points. Failure to find a small point is not evidence that the rank-one curve has no usable rational point. Search strategies should include denominators and group combinations, and any point found must be checked to be non-torsion. The rank-one hypothesis plus a single certified non-torsion point is enough for the scalar-invariance reduction.

## Status

**Proved:** for \(p\ge5\), the valuation of the normalized formal logarithm of a point in the formal group equals the valuation of its formal parameter.

**Reduced to exact rational arithmetic:** determining \(v_p(\log_p(P))\) for any explicit rational point.

**Still unresolved:** finding explicit rational points in the precise quotient models and computing the normalization-certified p-adic height numerator. No scalar bound or cuboid conclusion follows yet.


## 7. Concrete point-search result (not a scalar computation)

An exact search through integral x-coordinates on the two displayed (38,29) curves found the following integral points in the interval where the cubic is nonnegative:
[
E_{UV}:quad (x,y)=(-1329012,;2127748212),
]
[
E_{UW}:quad (x,y)=(-1377855,;2317552110).
]
Both satisfy the curve equations exactly, but both are order-four torsion points: exact rational group-law arithmetic gives
[
[2]P=(0,0),qquad [4]P=O.
]
They therefore cannot be used in the rank-one scalar ratio. This is a useful negative result about the naive integral-point search, not evidence against the rank-one assertion and not an exhaustive search for rational points. The search must move to rational points with nontrivial denominators or recover the supplied rank-one point data.

No logarithm valuation or height value is computed from these torsion points.


## 8. A tempting point source is circular for the fiber-elimination task

The route map notes that a nondegenerate rational point on the master genus-five curve induces a non-torsion point on (2E_{UV}(mathbb Q)). This implication is correct as a point-construction statement, but it is not a usable way to obtain the point needed for the scalar audit in the present application: the p-adic height argument is being used to prove that the master curve has no such nondegenerate rational point. Assuming one exists in order to compute the scalar would reverse the intended logic and be circular.

The scalar audit needs a rational non-torsion point on the *elliptic quotient itself*, obtained independently of a master-curve point. Suitable sources are:
- the exact Mordell--Weil generator already used in the rank-one certificate;
- a point reconstructed from the companion's rank computation or descent;
- an independently certified rational point found by a rational-coordinate search.

The rank-one hypothesis then makes the scalar independent of which such point is chosen. The trivial master-curve point at (T=0) maps to 2-torsion and is not enough.

This is a substantive constraint on the search strategy: do not use the target curve's conjecturally empty rational locus to manufacture the auxiliary elliptic point needed to prove that emptiness.


## 9. Explicit section on the untwisted quotient does not solve the twisted-point problem

For the (38,29) Pythagorean triple, (m=38,n=29), so
[
U=m^2-n^2=603,quad V=2mn=2204,quad W=m^2+n^2=2285.
]
The explicit Naskrecki section (P_2) on the untwisted quotient
[
E_A: y^2=x(x-U^2)(x-V^2)
]
specializes, after the scaling (xmapsto n^4x), (ymapsto n^6y), to
[
oxed{Q_A=(136242, 382431294).}
]
Direct integer arithmetic verifies
[
382431294^2
=136242(136242-603^2)(136242-2204^2).
]
This is useful exact point data on (E_A), but it does not furnish the missing rational point on (E_{UV}).

Indeed (E_{UV}:y^2=x(x+U^2)(x+V^2)) is the ((-1))-quadratic twist of (E_A). The twist isomorphism over (mathbb Q(i)) sends
[
(x,y)longmapsto(-x,iy).
]
Thus (Q_A) maps to
[
(-136242, 382431294,i),
]
which is not rational. More generally, this rational section of (E_A) only supplies a rational point on the twist if its y-coordinate is zero, i.e. a 2-torsion point. It cannot be used as the independent non-torsion point required for the (E_{UV}) scalar.

This closes one tempting shortcut exactly, while leaving the original point-data bottleneck unchanged. No point on (E_{UV}) or (E_{UW}), and no height scalar, is claimed here.


## 10. Exact generators recovered; all four logarithm valuations computed

The certificate index on branch `968-fibers-(Cipollini)`, file
`14_RANK_ONE_HEIGHT_KUMMER/PROOF.txt`, supplies certified rank-one points
in the raw models. For the (38,29) fiber these raw models are exactly
`[0,5221225,0,1766272896144,0]` for (E_{UV}) and
`[0,5584834,0,1898484401025,0]` for (E_{UW}), i.e. the displayed
(y^2=x(x+U^2)(x+V^2)) and (y^2=x(x+U^2)(x+W^2)) models.

The certified points are
[
G_{UV}=left(-rac{13257884895009732}{6990464881},
rac{1714869611348469636555612}{584465778235529}ight),
]
[
G_{UW}=left(rac{431726287195461825}{118897216},
rac{283887650026225262679292575}{1296455243264}ight).
]
Exact substitution into the raw equations gives equality in both cases.

The reductions and exact orders are:

| Curve | (p) | (#E(\mathbb F_p)) | (widetilde G) | order (m) |
|---|---:|---:|---|---:|
| (E_{UV}) | 11 | 8 | ((3,6)) | 4 |
| (E_{UV}) | 13 | 16 | ((1,0)) | 2 |
| (E_{UW}) | 11 | 16 | ((8,2)) | 8 |
| (E_{UW}) | 13 | 16 | ((11,4)) | 4 |

The point coordinates are p-integral in these four cases. Exact rational
group-law multiplication by the indicated (m) puts (G) in the formal
group. Computing (t([m]G)=-x([m]G)/y([m]G)) as a reduced rational number
gives
[
egin{array}{c|cc}
 &p=11&p=13\hline
E_{UV}&1&1\
E_{UW}&1&1
end{array}
]
for its p-adic valuation. These are exact integer-factorization statements:
in each case the numerator of (t([m]G)) is divisible by (p), and its
denominator is not. By the formal-log valuation lemma and (p\nmid m),
[
oxed{
v_{11}(\log_{11}G_{UV})=
v_{13}(\log_{13}G_{UV})=
v_{11}(\log_{11}G_{UW})=
v_{13}(\log_{13}G_{UW})=1.}
]

Consequently the four scalar valuations reduce to the four height valuations:
[
v_p(\alpha_{E,p})=v_p(h_p(G_E))-2,
qquad E\in\{E_{UV},E_{UW}\},\quad p\in\{11,13\}.
]
In particular, the required threshold (v_p(\alpha_{E,p})\ge-4)
is equivalent, for these exact points and this differential normalization,
to
[
v_p(h_p(G_E))\ge-2.
]

**Scope.** The point coordinates, curve membership, finite reductions, reduction
orders, and formal-parameter valuations above were computed by exact rational
and finite-field arithmetic. This does not compute the p-adic height
numerators, reconcile a different package differential normalization, or
establish the four scalar bounds. The scalar bottleneck is now solely the
height numerator plus its normalization.
