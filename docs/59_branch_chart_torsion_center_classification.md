# 59. Branch-chart geometry: quotient centers split into torsion and non-torsion cases

Date: 2026-12-08

## Novelty gate

- **Prior art:** the genus-five curve and quotient maps recorded in the user's proof summary; docs/53–56 chart-coverage audit.
- **Delta:** Compute the exact image of a branch-chart center under each elliptic quotient map, and identify when the local problem is centered at rational 2-torsion.
- **Value:** Replaces one vague “branch chart” category with two mathematically different cases. The torsion-centered case may admit a formal-group reduction after translation by torsion.
- **Prune condition:** If the companion proof already treats all quotient centers uniformly with a direct all-order bound, this classification is a structural cross-check only. Do not expand every fiber unless a specific quotient-pair list is recovered.
- **Classification:** independently derived structural observation from the stated curve and quotient maps; not a proof of the tail estimate.

## Exact branch parameterization

Write \(d_U=U,d_V=V,d_W=W\), and
\[
C:\quad y_i^2=t^2+d_i^2\quad(i=U,V,W).
\]
At a branch point for index \(i\), take \(u=y_i\). Then the identity is exact:
\[
t^2=u^2-d_i^2.
\]
For \(j\ne i\),
\[
y_j^2=u^2+(d_j^2-d_i^2).
\]
If the branch points remain distinct modulo the chosen good prime, \(d_j^2-d_i^2\) is a unit at that prime. Thus the other square roots are locally analytic after choosing a branch over the relevant unramified residue extension. This algebraic observation alone does not bound the coefficients of the elliptic height functions.

## Images under the elliptic quotient maps

For a pair quotient
\[
E_{ab}:Y^2=X(X+d_a^2)(X+d_b^2),\qquad
P_{ab}=(t^2,t\,y_a y_b),
\]
and the three-factor quotient
\[
E_A:Y^2=(X+d_U^2)(X+d_V^2)(X+d_W^2),\qquad
P_A=(t^2,y_Uy_Vy_W),
\]
consider the branch center \(u=y_i=0\).

### Quotients containing the branched index

If \(i\in\{a,b\}\), then
\[
P_{ab}(0)=(-d_i^2,0).
\]
This is a rational 2-torsion point on \(E_{ab}\), since \(-d_i^2\) is one of the displayed rational roots.

Likewise,
\[
P_A(0)=(-d_i^2,0),
\]
which is rational 2-torsion on \(E_A\).

Moreover, for \(i\in\{a,b\}\), the image's \(Y\)-coordinate is
\[
Y=t\,u\,y_j,
\]
where \(j\) is the other index. If the other square root and \(t\) are units at the branch center, this is a local parameter of order one in \(u\). Since the elliptic curve is smooth at the 2-torsion point, translation by that torsion point moves the image into the formal neighborhood of the identity. This is a concrete route to a formal-group expansion.

### Quotient omitting the branched index

If \(\{a,b\}=\{j,k\}\) with \(i\notin\{j,k\}\), then
\[
P_{jk}(0)=
\left(-d_i^2,\ t_0\,y_{j,0}y_{k,0}\right),
\]
where \(t_0^2=-d_i^2\) and \(y_{j,0}^2=d_j^2-d_i^2\), \(y_{k,0}^2=d_k^2-d_i^2\). The \(Y\)-coordinate is generally nonzero. This center is not automatically torsion; it is generally a point over a local residue extension. Its local elliptic logarithm/height expansion must be handled as a non-torsion-centered analytic chart unless a separate torsion relation is proved.

## Instantiation for the eight supplied rank-one quotient pairs

The quotient pairs below are taken from the user's supplied proof summary, not independently extracted from the companion package. Applying the preceding exact criterion gives:

| Fiber | Quotient pair | Branch \(U\) | Branch \(V\) | Branch \(W\) |
|---|---|---|---|---|
| (38,29) | \(E_{UV},E_{UW}\) | T/T | T/N | N/T |
| (41,18) | \(E_{UW},E_{VW}\) | T/N | N/T | T/T |
| (64,49) | \(E_{UV},E_{VW}\) | T/N | T/T | N/T |
| (64,55) | \(E_{UV},E_A\) | T/T | T/T | T/T |
| (73,64) | \(E_{UV},E_A\) | T/T | T/T | T/T |
| (74,3) | \(E_{UV},E_{VW}\) | T/N | T/T | N/T |
| (92,13) | \(E_{UW},E_{VW}\) | T/N | N/T | T/T |
| (100,59) | \(E_{UW},E_{VW}\) | T/N | N/T | T/T |

Here T means the quotient image is centered at rational 2-torsion; N means the image is generally non-torsion-centered and no torsion claim follows from the map alone. Each of these quotient pairs shares at least one index, so each fiber has one branch family where both quotient centers are 2-torsion and two mixed torsion/non-torsion branch families. None of these eight pairs produces a non-torsion/non-torsion branch family.

This table is a derived structural classification conditional on the quotient-pair data in the supplied summary. It does not say which branch residue disks are actually accepted at a particular prime, nor does it prove that the local height series has the required coefficient bound on any of them.

## Why this matters for the all-order estimate

The branch chart is not one uniform formal situation:

1. **Torsion-centered quotient:** translate the elliptic point by the known rational 2-torsion point and use the formal group at the identity. One must still control the local-height/sigma normalization and any scalar factors in \(\rho\); the group logarithm alone is not the local height.
2. **Non-torsion-centered quotient:** establish the analytic expansion directly at the non-torsion point, including the chosen residue extension, denominators, and coefficient valuations.
3. **Mixed pair:** if one quotient in \(\rho\) contains \(i\) and the other omits \(i\), the difference combines two different local expansion regimes. A proof that only treats the torsion-centered regime is insufficient for that chart.
4. **Infinity:** unaffected by this branch calculation and still requires a separate Laurent-chart argument.

This classification is potentially useful because the pair quotients \(E_{UV},E_{UW},E_{VW}\) each omit one of the three indices, while \(E_A\) contains all three. The exact pair of quotients selected in a fiber therefore determines whether a given branch chart is torsion/torsion, torsion/non-torsion, or non-torsion/non-torsion.

## Epistemic status

- **Independently derived:** exact branch-center images under the displayed quotient maps.
- **Structural inference:** quotient centers involving the branched index are rational 2-torsion; quotient centers omitting it are not automatically torsion.
- **Unresolved:** whether the companion proof exploits this distinction, and whether its all-order coefficient estimates cover the mixed/non-torsion branch cases with the stated constant.
- **Not claimed:** any counterexample, missing case in the actual package, or proof invalidity.
