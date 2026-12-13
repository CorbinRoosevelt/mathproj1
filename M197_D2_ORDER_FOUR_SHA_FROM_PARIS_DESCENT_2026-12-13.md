# M-197 — an order-four Sha class above the M-196 torsor

**Date:** 2026-12-13

## Theorem (using the exact PARI descent output recorded below)

Let J be the Jacobian from M-196,

\[
J:\quad Y^2=X^3+3448X^2+4477456X.
\]

Then \(\Sha(J/\mathbb Q)\) contains an element of order 4.

## Proof

M-196 constructs a genus-one torsor C under J which is everywhere
locally soluble and has no rational point. Its rational divisor of
degree 2 at infinity shows that its class

\[
0\ne\alpha=[C]\in\Sha(J/\mathbb Q)[2]
\]

has exact order 2.

The committed PARI/GP audit evaluates

`ellrank(J)` and `ellrank(J,10)`

and both return

`[0, 2, 0, []]`.

The first two entries are rank bounds and are not used here. The third
entry s is the exact 2-descent/Cassels-pairing invariant described in
the PARI/GP manual: it is the F_2-rank of

\[
G[2]/2G[4],\qquad G=\Sha(J/\mathbb Q).
\]

Thus s=0 implies \(G[2]=2G[4]\). In particular the nonzero class
alpha lies in 2G[4], so there is beta in G[4] with

\[
2\beta=\alpha\ne0.
\]

Therefore beta is not killed by 2, but is killed by 4; it has exact
order 4. This proves the assertion.

## Reproducibility and scope

- The PARI output is reproduced by
  `scripts/peschmann_s4_eadoubleprime_pari.gp`.
- Successful run:
  [49162692995](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49162692995).
- The official PARI/GP documentation describes the third output component
  of `ellrank` as the rank of G[2]/2G[4]:
  https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank (current online catalogue); see also the 2.17.1 manual, p. 561.
- The rank of J is independently 0 because it is 2-isogenous to the
  rank-zero curve E_A'' classified in M-191. The `[0,2,0,[]]` output
  itself does not prove that rank.

This establishes existence of an order-four Sha element, not the full
structure or order of Sha(J). The preimage beta is proved to exist by
the exact descent invariant but is not explicitly represented by a
quartic or 4-covering in this note.
## Attempt to identify the M-196 class in the 2-Selmer basis

The same PARI run computes `ell2cover(J)`, which returns a basis of
the everywhere locally soluble 2-covers of J. The basis has three
quartic representatives:

\[
y^2=-120x^4-431x^2+196,
\]
\[
y^2=-8x^4-431x^2+2940,
\]
\[
y^2=-12x^4-431x^2+1960.
\]

The M-196 curve in the affine chart V=1 is

\[
y^2=2x^4-1724x^2-188160.
\]

It is not coefficient-identical to any of the three displayed basis
models. This does **not** mean its class is outside the basis: the basis
spans the Selmer group, and a different class can be a sum of basis
classes or have a different quartic representative. The coordinate
vector of the M-196 class has not yet been computed. In particular,
this computation does not construct the order-four preimage beta.

The updated PARI run
[49164212760](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49164212760)
successfully prints the basis and verifies its size is three. The
workflow now explicitly fails if PARI emits an interpreter diagnostic;
this guards against GP syntax errors being silently treated as success.
After the rational change x=2t, y=4w, the M-196 quartic becomes

\[
w^2=2t^4-431t^2-11760.
\]

Each of the three PARI basis quartics has the same middle coefficient
-431 and the same product of leading and constant coefficients:

\[
(-120)(196)=(-8)(2940)=(-12)(1960)=2(-11760)=-23520.
\]

This puts the four models in a directly comparable even-quartic normal
form and confirms their common Jacobian invariants. It still does not
determine the Selmer-coordinate vector: equality of these two coarse
coefficient invariants is not equivalence of genus-one torsors.

## Stronger consequence: two independent order-four classes

The same computation shows `#ell2cover(J)=3`. PARI documents `ell2cover` as returning a **basis** of the everywhere locally soluble 2-covers, hence the 2-Selmer group has F2-dimension 3. The rational 2-torsion of J has dimension 1 because its cubic is X(X^2+3448X+4477456), whose quadratic factor has discriminant -6021120. M-191 independently proves rank J(Q)=0. The 2-Selmer exact sequence therefore gives dim_F2 Sha(J/Q)[2]=3-1=2. Since the third `ellrank` entry is zero, Sha[2]=2Sha[4]. Lifting a basis of Sha[2] gives a subgroup (Z/4Z)^2. Full proof: [M-198](M198_D2_SHA_TWO_INDEPENDENT_ORDER_FOUR_CLASSES_2026-12-13.md).
