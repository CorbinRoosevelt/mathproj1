# Six split-line curves on the K3 base: exact low-genus audit

Date: 2026-12-09  
Branch: `research/internet-update-2026-12-09`

## Scope

Let
[
R=(x^2+y^2)(x^2-z^2)(y^2-z^2),quad
m=xyz,quad S=x^2+y^2-z^2,
]
and let (Y) be the double plane (kappa^2=R). Its branch arrangement over (overline{mathbb Q}) consists of
[
L_1:x+iy=0, L_2:x-iy=0, L_3:x-z=0, L_4:x+z=0, L_5:y-z=0, L_6:y+z=0.
]
The 15 pairwise intersections are ordinary nodes, with no triple point.

The second cover used in the Vojta reduction has function
[
f=rac{mS}{m-kappa}.
]
For a curve (Dsubset Y) not contained in its branch divisor, (b(D)) denotes the number of points on the normalization of (D) at which the divisor of (f|_D) has odd order. This is the branch count for the second double cover; it is not the total intersection number with a chosen divisor representative.

This note classifies the *geometrically split plane lines* for the first double-plane cover and computes their (b(D)). It is a restricted calculation, not a classification of all rational or elliptic curves on (Y).

## 1. Exactly six plane lines split completely

Take a line (ellsubsetmathbb P^2) not equal to one of the six (L_i). The restriction (R|_ell) is a binary sextic. The inverse image of (ell) splits over (overline{mathbb Q}) precisely when its divisor of zeros is even, equivalently when the six intersections with the branch lines pair up at three nodes of the arrangement.

There are 15 perfect matchings of the six labels (1,ldots,6). Exact determinant testing of the three corresponding node coordinates shows that precisely six matchings give collinear triples. The resulting six lines are
[
x-y=0,quad x+y=0,quad y-iz=0,quad y+iz=0,quad x-iz=0,quad x+iz=0.
]
For each such line, the restriction of (R) is a nonzero constant times the square of a quadratic. Hence its inverse image in (Y_{overline{mathbb Q}}) is the union of two rational curves. The companion script verifies the 15-matchings enumeration and all six square restrictions exactly.

## 2. The second-cover branch count is four on each component

The calculation is symmetric. The following representatives give all six cases up to sign changes and interchange of (x,y). On each line choose the displayed square root (kappa); the other component is obtained by changing its sign.

| Line | Parametrization | Chosen (kappa) | (f|_D) before cancellation |
|---|---|---|---|
| (x=y) | ([x:y:z]=[1:1:t]) | (sqrt2(1-t^2)) | (-t(t^2-2)/(sqrt2t^2+t-sqrt2)) |
| (x=-y) | ([1:-1:t]) | (sqrt2(1-t^2)) | (t(t^2-2)/(sqrt2t^2-t-sqrt2)) |
| (y=iz) | ([t:i:1]) | (isqrt2(t^2-1)) | (-t(t^2-2)/(sqrt2t^2-t-sqrt2)) |
| (y=-iz) | ([t:-i:1]) | (isqrt2(t^2-1)) | (t(t^2-2)/(sqrt2t^2+t-sqrt2)) |
| (x=iz) | ([i:t:1]) | (isqrt2(t^2-1)) | (-t(t^2-2)/(sqrt2t^2-t-sqrt2)) |
| (x=-iz) | ([-i:t:1]) | (isqrt2(t^2-1)) | (t(t^2-2)/(sqrt2t^2+t-sqrt2)) |

For example, on (x=y),
[
sqrt2t^2+t-sqrt2
=sqrt2(t+sqrt2)(t-1/sqrt2),
]
so the common factor (t+sqrt2) cancels against (t(t-sqrt2)(t+sqrt2)). The reduced function is
[
f|_D=-rac{t(t-sqrt2)}{sqrt2(t-1/sqrt2)}.
]
Its divisor on (mathbb P^1_{overline{mathbb Q}}) has simple zeros at (0,sqrt2), simple poles at (1/sqrt2,infty), and no other support. Thus (b(D)=4). The same factorization, with the signs changed as in the table, proves
[
oxed{b(D)=4quad	ext{for each of the twelve rational components above the six lines.}}
]

Consequently, the induced double cover of each such (Dsimeqmathbb P^1) has genus
[
g=2(0)-1+rac42=1.
]
These are explicit genus-one curves on the second-cover surface, not genus-two curves.

## 3. None of these six line families meets the cuboid open set

A product-only cuboid has rational coordinates with (x>y>z>0).

- The lines (x-y=0) and (x+y=0) cannot contain such a point, by strict positivity and (x>y).
- The other four lines are not defined over (mathbb Q). A rational projective point on (y=pm iz) or (x=pm iz) with (z
e0) would force a nonzero rational number to equal a nonzero purely imaginary number. This is impossible.

Thus these six split-line configurations, despite producing genus-one lifts, contribute no cuboid points.

## 4. What this does not prove

This computation does **not** classify:
- nonsplit plane lines whose inverse image in (Y) has genus one (for example, lines meeting the six branch lines with four odd points);
- rational curves on (Y) of degree at least two;
- elliptic curves on (Y);
- curves (D) with (b(D)=0,2) or (b(D)=4) beyond the six split-line components just treated.

In particular, the Vojta exceptional-curve bottleneck remains open. The useful advance is narrower: the complete list of plane lines whose first double cover splits has been found, their residual branch count has been computed exactly, and all of them are excluded from the rational cuboid locus.

## Reproducibility

Run:
```bash
python3 verify_split_line_curves.py
```
The script uses exact SymPy algebra. It checks the 15 perfect matchings, the six collinear triples, the six line equations, the square restrictions, and the four odd points in the reduced divisor for each representative sign class. This is a symbolic regression check, not a formal proof assistant verification.
