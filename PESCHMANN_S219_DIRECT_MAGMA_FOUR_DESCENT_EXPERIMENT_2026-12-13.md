# Direct Magma experiment for the (2,19) class-17 covering

Date: 2026-12-13

## Why this is the next computation

The remaining question is whether the everywhere-locally-soluble 2-covering
\[
C_{17}: y^2=17x^4-260674x^2+998787825
\]
lifts to a locally soluble 4-covering of its Jacobian. Magma implements this exact operation as \`FourDescent(C)\` for a genus-one quartic \`C\`. Its documentation states that an empty result means the class has no locally soluble 4-covering above it; a nonempty result supplies the 4-coverings to investigate.

This is more direct than first enumerating the entire 2-Selmer group and constructing a Cassels–Tate matrix.

## Reproducible Magma input

Paste the following into the Magma calculator or a local Magma session:

\`\`\`magma
Q := Rationals();
P<x> := PolynomialRing(Q);

Eprime := EllipticCurve([ Q!0, Q!521348, Q!0, Q!33362176, Q!0 ]);
f := 17*x^4 - 260674*x^2 + 998787825;
C := HyperellipticCurve(f);

"Input quartic:";
C;

"Jacobian of input quartic:";
J, jacmap := AssociatedEllipticCurve(C);
J;

"Target dual curve:";
Eprime;

"Are the Jacobians Q-isomorphic?";
IsIsomorphic(J, Eprime);

"Four-descent above the class-17 covering:";
F := FourDescent(C);
"Number of locally soluble 4-coverings:";
#F;

"Point searches on the resulting 4-coverings (height bound 100):";
[ PointsQI(F[i], 100) : i in [1..#F] ];
\`\`\`

The elliptic curve coefficient list is the long Weierstrass model
\[
[0,521348,0,33362176,0],
\]
i.e. \(Y^2=X^3+521348X^2+33362176X\).

## Interpretation

- If \`#F eq 0\`, the class-17 element is not in the image of Sel4. It therefore gives a nonzero element of
  \[
  \Sha(E'/\mathbb Q)[2]/2\Sha(E'/\mathbb Q)[4].
  \]
  In particular it is not a rational Kummer class, and the original minus-factor curve has rank 1.
- If \`#F gt 0\`, the class lifts to Sel4. This alone does **not** prove that the quartic has a rational point: a lift may itself represent a nontrivial 4-primary Sha class. The point searches are the next step. A rational point on one of these 4-coverings maps to a rational point on E' and settles the class as a Mordell–Weil class.
- If no point is found at height 100, that is only a search failure, not evidence of insolubility. One can increase the bound or continue with an 8-descent / Cassels–Tate computation on the 4-coverings.

The \`FourDescent\` and \`PointsQI\` signatures and their intended interpretation are documented in the Magma Handbook, *Mordell–Weil Groups and Descent Methods*, sections “Four-Descent” and “Quadric Intersections”. The handbook also confirms that \`TwoDescent(E)\` returns the locally soluble quartics representing the full 2-Selmer group, should we need the complementary full-Selmer computation.

## Important distinction

This experiment decides the first lift obstruction, not automatically the rational solubility of C17. The empty/nonempty distinction is mathematically meaningful; finite-height point searches remain heuristic unless an actual point is found or a separate theorem proves nonexistence.
