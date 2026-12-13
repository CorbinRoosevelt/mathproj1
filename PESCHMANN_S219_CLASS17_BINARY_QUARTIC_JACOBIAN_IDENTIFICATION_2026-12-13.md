# The class-17 quartic for (2,19) is a 2-covering of E'

Date: 2026-12-13

## Binary quartic and invariants

The everywhere-locally-soluble covering found above is
\[
C_{17}:N^2=g(U,V)
=17U^4-260674U^2V^2+998787825V^4.
\]
For a binary quartic \(aU^4+cU^2V^2+eV^4\), the classical invariants are
\[
I=12ae+c^2,\qquad J=72ace-2c^3.
\]
Here they are
\[
I=271703650576,
\qquad
J=-283252129729793152.
\]
The Jacobian of the genus-one curve \(N^2=g(U,1)\) has short Weierstrass model
\[
J_g:y^2=x^3-27Ix-27J.
\]

## Exact identification with E'

For (a,b)=(2,19), the isogenous curve is
\[
E':Y^2=X(X+64)(X+521284)
=X^3+521348X^2+33362176X.
\]
After the translation \(x=X+521348/3\), its short model is
\[
y^2=x^3-\frac I3x-\frac J{27}.
\]
The change of variables
\[
x_{J_g}=9x,\qquad y_{J_g}=27y
\]
takes this short model to
\[
y_{J_g}^2=x_{J_g}^3-27Ix_{J_g}-27J.
\]
Thus the Jacobian of C_17 is Q-isomorphic to E'. In original E' coordinates, the isomorphism to the displayed Jacobian model is
\[
x_{J_g}=9X+3\cdot521348,
\qquad y_{J_g}=27Y.
\]

Consequently C_17 is an everywhere-locally-soluble 2-covering of E', hence represents an element of \(\operatorname{Sel}^{(2)}(E'/\mathbb Q)\).

## Why this matters

The remaining question for the (2,19) example is whether this 2-covering has a rational point. Equivalently, whether its class is trivial in \(H^1(\mathbb Q,E')\), rather than merely locally trivial.

Tom Fisher's paper *On binary quartics and the Cassels–Tate pairing* gives an explicit formula for the Cassels–Tate pairing on the 2-Selmer group using binary quartics, without requiring the solution of conics. Its Theorem 3.1 expresses the pairing as a finite product of local Hilbert symbols. This is directly relevant to C_17, but applying it requires a suitable second locally soluble binary quartic representing another class in the 2-Selmer group of E', together with the associated invariant-theoretic data.

Reference:
Tom Fisher, *On binary quartics and the Cassels–Tate pairing*, Research in Number Theory 8 (2022), article 74, especially §§2–3.
