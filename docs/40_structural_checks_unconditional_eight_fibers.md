# Follow-up audit: structural checks on the unconditional eight-fiber route

Date: 2026-12-08

## What has now been checked from the supplied proof summary

These are algebraic consistency checks of the displayed formulas, not a
certificate-level verification of the claimed closures.

### 1. Genus and rational boundary

For the degree-eight multiquadratic cover of the t-line, the six geometric
branch values are t = plus/minus iU, plus/minus iV, plus/minus iW. At each
branch value, four points have ramification index two, so the contribution is
four. The total is 24. Riemann-Hurwitz gives

  2g(C)-2 = 8(-2) + 24 = 8,

hence g(C)=5. Since each d is nonzero, t^2=-d^2 has no rational solution.
At t=0, all three square roots are independently plus/minus d, giving eight
rational points. At infinity, the eight independent signs of y_d/t give
eight rational points. This agrees with the stated boundary count.

### 2. Forward master-tuple map

The map
  t = U V1/U1,
  y_U = U W1/U1,
  y_V = sqrt(M)/U1,
  y_W = sqrt(F)/U1
is consistent with the three curve equations. For example,

  t^2 + V^2 = ((U V1)^2 + (U1 V)^2)/U1^2 = M/U1^2,

and
  t^2 + W^2 = ((U W1)^2 + (U1 V)^2)/U1^2 = F/U1^2,

using W^2=U^2+V^2 and W1^2=U1^2+V1^2. Also
  t^2+U^2 = U^2 W1^2/U1^2.
Thus the forward implication is algebraically sound, assuming the stipulated
positive integers and square conditions. No inverse-map claim is needed for
the exclusion direction.

### 3. Quotient maps and half-point Kummer coordinates

For E_ij, the map P_ij=(t^2,t y_i y_j) satisfies the split cubic equation.
For the displayed half-point Q_ij, set a_i=t+y_i and b_ij=y_i+y_j. Then

  X(Q_ij)=a_i a_j,
  X(Q_ij)+d_i^2=a_i b_ij,
  X(Q_ij)+d_j^2=a_j b_ij.

These identities give the stated Kummer squareclasses
  (a_i a_j, a_i b_ij, a_j b_ij).

For E_A, with X(Q_A)=t^2+y_U y_V+y_U y_W+y_V y_W, direct regrouping gives

  X(Q_A)+U^2=b_UV b_UW,
  X(Q_A)+V^2=b_UV b_VW,
  X(Q_A)+W^2=b_UW b_VW.

This gives the stated E_A Kummer coordinates. These checks verify the
coordinate algebra; the duplication identities and rational-function-field
script still need their source and output audited.

### 4. Odd-index implication

If the listed subgroup H has finite odd index in E(Q), then for every finite
2-group quotient A of E(Q), the image of H in A is all of A: the cokernel is
a quotient of E(Q)/H and has both odd order and 2-power order, hence is zero.
This validates the stated reason that odd-prime saturation is unnecessary for
the selected finite 2-primary images. It does not independently establish
that H has odd index; that requires the exact rank, torsion, and Kummer parity
certificates.

## Main unresolved mathematical bottleneck

The claimed all-order estimate

  v_p([u^N] rho) >= -4 - 2 floor(log_p(N+1))

does not follow from finite agreement of truncated series. The all-order
differential identity must be converted into a uniform coefficient induction
or majorant, with explicit control of:
- the formal initial values and nonzero center;
- denominators introduced by each integration;
- substitutions between t, branch, and infinity parameters;
- the alpha scalars for the actual chosen generators;
- origin and two-torsion sigma expansions;
- finite-precision initialization and its weighted propagation.

The existing literature on local p-adic height coefficient bounds is relevant
background, but it cannot replace this chart-specific constant and
normalization check.

## Archive availability check

The public repository mrricky22/968-fibers still has a one-entry recursive
tree: only 968_fiber_package.zip (90,276,716 bytes), at commit
f476f5c2073371117711917644cd913d926d8de7. Searches for the named certificate
index, half-identity script, and uniform-height proof did not locate separately
indexed files. The new proof summary therefore does not yet expose the
underlying artifacts to independent inspection.

## Audit decision

The displayed geometry, forward map, Kummer-coordinate algebra, and odd-index
group-theory implication are internally consistent. The eight CLOSED_UNCONDITIONAL
labels remain unverified pending the actual certificate index, all-order proof,
and machine-readable terminal certificates. Next work should begin from those
artifacts, not by recomputing already-certified finite calculations.
