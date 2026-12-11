# Six split-line curves on the K3 base: exact low-genus audit

Date: 2026-12-09  
Branch: `research/internet-update-2026-12-09`

## Scope

Set

```
R = (x^2+y^2)(x^2-z^2)(y^2-z^2)
m = xyz
S = x^2+y^2-z^2
Y: kappa^2 = R
f = mS/(m-kappa)
```

The six branch lines of the first double plane over the algebraic closure are

```
L1: x+iy=0   L2: x-iy=0
L3: x-z=0    L4: x+z=0
L5: y-z=0    L6: y+z=0.
```

They have 15 pairwise nodes and no triple point.

For an irreducible curve D on Y not contained in the second-cover branch divisor, b(D) is the number of points on the normalization of D where the order of f restricted to D is odd. This is the branch count for the second double cover; it is not the total intersection number with a chosen divisor representative.

This note classifies the *geometrically split plane lines* for the first double-plane cover and computes their b(D). It does not classify all rational or elliptic curves on Y.

## 1. Exactly six plane lines split completely

Take a plane line ell not equal to one of the six branch lines. The restriction R|ell is a binary sextic. The inverse image of ell splits over the algebraic closure precisely when the zero divisor of R|ell is even.

Each branch line meets ell once. Two such intersections coincide exactly when ell passes through the node shared by those two branch lines. Since ell is not itself a branch line, it cannot pass through two distinct nodes on the same branch line. Therefore an even zero divisor is equivalent to a pairing of the six branch-line labels into three node-pairs, with the three corresponding nodes collinear.

There are 15 perfect matchings of six labels. Exact determinant testing shows that precisely six matchings give collinear triples. The six lines are

```
x-y=0,  x+y=0,
y-iz=0, y+iz=0,
x-iz=0, x+iz=0.
```

For each line, R restricts to a nonzero constant times a square of a quadratic. Its inverse image in Y over the algebraic closure is therefore the union of two rational curves. The companion script checks all 15 matchings and the six square restrictions exactly.

## 2. The second-cover branch count is four on each component

The following table gives one component above each of the six lines. The other component is obtained by replacing kappa by -kappa.

| Line | Parametrization | Chosen kappa | f restricted to the component |
|---|---|---|---|
| x=y | [1:1:t] | sqrt(2)(1-t^2) | -t(t^2-2)/(sqrt(2)t^2+t-sqrt(2)) |
| x=-y | [1:-1:t] | sqrt(2)(1-t^2) | t(t^2-2)/(sqrt(2)t^2-t-sqrt(2)) |
| y=iz | [t:i:1] | i sqrt(2)(t^2-1) | -t(t^2-2)/(sqrt(2)t^2-t-sqrt(2)) |
| y=-iz | [t:-i:1] | i sqrt(2)(t^2-1) | t(t^2-2)/(sqrt(2)t^2+t-sqrt(2)) |
| x=iz | [i:t:1] | i sqrt(2)(t^2-1) | -t(t^2-2)/(sqrt(2)t^2-t-sqrt(2)) |
| x=-iz | [-i:t:1] | i sqrt(2)(t^2-1) | t(t^2-2)/(sqrt(2)t^2+t-sqrt(2)) |

For example, on x=y,

```
sqrt(2)t^2+t-sqrt(2)
  = sqrt(2)(t+sqrt(2))(t-1/sqrt(2)).
```

The common factor t+sqrt(2) cancels against t(t-sqrt(2))(t+sqrt(2)). The reduced function is

```
f|D = -t(t-sqrt(2)) / (sqrt(2)(t-1/sqrt(2))).
```

Its divisor on the parameter line P1 has simple zeros at t=0 and t=sqrt(2), and simple poles at t=1/sqrt(2) and t=infinity. There are exactly four odd places, so b(D)=4. The same factorization with signs changed applies to the other components. The companion script checks both denominator-sign cases, hence both components above every line.

The induced second double cover of each rational D is connected and has genus

```
g = 2*0 - 1 + 4/2 = 1.
```

Thus these are explicit genus-one lifts on the second-cover surface, not genus-two lifts.

## 3. None of these six line families meets the cuboid open set

A product-only cuboid has rational coordinates with x>y>z>0.

- The lines x-y=0 and x+y=0 cannot contain such a point.
- The other four lines are not defined over Q. A rational point on y=±iz or x=±iz with z nonzero would force a nonzero rational number to equal a nonzero purely imaginary number.

So none of these six line families meets the rational cuboid open locus.

## 4. What this does not prove

This calculation does not classify:
- nonsplit plane lines whose inverse image in Y has genus one (for example, lines meeting the six branch lines with four odd points);
- rational curves on Y of degree at least two;
- elliptic curves on Y;
- curves D with b(D)=0, 2, or 4 beyond the six split-line components just treated.

The Vojta exceptional-curve bottleneck remains open. The advance is restricted but exact: the complete list of plane lines whose first double cover splits has been found, their residual branch count has been computed, and all are excluded from the rational cuboid locus.

## Reproducibility

Run:

```bash
python3 verify_split_line_curves.py
```

The script uses exact SymPy algebra. It checks the 15 perfect matchings, the six collinear triples, the six line equations, the square restrictions, and the four odd points in the reduced divisor. This is a symbolic regression check, not formal proof-assistant verification or independent expert review.


## Cross-program links (second-generation)

RATIONAL_LINE_PENCIL_BRANCH_COUNT_2026-12-09.md is a separate rational-pencil calculation on the same auxiliary K3 framework; ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md explains why low-genus curves matter to the conditional Vojta route; DEEP_LITERATURE_CONNECTIONS_MODULAR_PICARD_K3_2026-12-09.md provides the distinct full-box K3/Picard comparison. Similar genera do not identify the fibrations.
