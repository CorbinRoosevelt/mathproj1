# The X(8) diagonal-quotient cohomology splits as 28 + 2, and the B-star curve is among the known cuboid fibrations

**Date:** 2026-12-11  
**Status:** exact character/Künneth and Hodge-number synthesis, plus a novelty correction for the four-star construction. No E1 obstruction is obtained.

## 1. Character decomposition of the genus-five modular curve

Let
\[
X=X(8):\quad u^2=2xy,\quad v^2=x^2-y^2,\quad w^2=x^2+y^2
\]
and let \(G_0\simeq(\mathbb Z/2)^3\) be its sign-change deck group over \(X(4)\simeq\mathbb P^1\). The quotient cover has six branch points, with three nonzero inertia labels each occurring twice. For a character \(\chi\in\widehat G_0\), the quotient curve \(X/\ker\chi\) has genus:
- zero for the three weight-one characters;
- one for the three weight-two characters;
- two for the triple character.

Thus the first cohomology has four nonzero character eigenspaces
\[
H^1(X)=V_{12}\oplus V_{13}\oplus V_{23}\oplus V_{123},
\qquad
\dim(V_{12},V_{13},V_{23},V_{123})=(2,2,2,4).
\]
This is the \(2+2+2+4=10=2g(X)\) decomposition. The three elliptic pieces and the genus-two piece are the same character-quotient pattern appearing in the master-fiber construction.

## 2. Diagonal invariants give the singular cuboid surface cohomology

Stoll–Testa identify the singular cuboid surface over \(\mathbb Q(i)\) with
\[
\bar S_{\mathbb Q(i)}\simeq (X\times X)/\Delta G_0.
\]
For a finite quotient, rational cohomology of the quotient is the invariant cohomology. Künneth gives
\[
H^2(X\times X)
\simeq H^2(X)\otimes H^0(X)
\oplus H^1(X)\otimes H^1(X)
\oplus H^0(X)\otimes H^2(X).
\]
The two outer summands are one-dimensional and invariant. In the middle summand, diagonal \(G_0\)-invariants pair equal characters:
\[
(V_\chi\otimes V_\psi)^{G_0}=0\quad(\chi\ne\psi),
\qquad
(V_\chi\otimes V_\chi)^{G_0}=V_\chi\otimes V_\chi.
\]
Consequently
\[
\boxed{
H^2(\bar S)\simeq
\mathbb Q_\ell(-1)^{\oplus2}
\oplus V_{12}^{\otimes2}
\oplus V_{13}^{\otimes2}
\oplus V_{23}^{\otimes2}
\oplus V_{123}^{\otimes2}
}
\]
as a \(G_0\)-invariant Künneth object (over a field where the quotient presentation is defined). Its dimension is
\[
2+3(2^2)+4^2=2+12+16=30,
\]
exactly Horie–Yamauchi's \(b_2(\bar S)=30\).

The Hodge numbers of the tensor part are
\[
h^{2,0}=7,\quad h^{1,1}=14,\quad h^{0,2}=7:
\]
each elliptic square contributes \((1,2,1)\), and the genus-two square contributes \((4,8,4)\). The two outer Künneth classes add two \((1,1)\) classes. Hence
\[
h^{2,0}(\bar S)=7,\quad h^{1,1}(\bar S)=16,\quad h^{0,2}(\bar S)=7.
\]

The minimal resolution adds the 48 exceptional divisor classes, all of type \((1,1)\). Thus
\[
b_2(S)=30+48=78,\qquad h^{1,1}(S)=16+48=64.
\]
Stoll–Testa prove \(\operatorname{rank}\operatorname{Pic}(S)=64\), and Horie–Yamauchi independently determine its Galois module. Therefore all 64 \((1,1)\)-classes are algebraic, and the 14 \((1,1)\)-classes inside the tensor-invariant part are algebraic as well. This is a useful exact ledger:
- 2 outer Künneth/Tate classes;
- 14 algebraic classes inside \((H^1(X)\otimes H^1(X))^{G_0}\);
- 48 exceptional classes;
- 14-dimensional transcendental complement, with Hodge numbers \((7,0,7)\).

Horie–Yamauchi's weight-three modular-form expression for the transcendental part has seven two-dimensional constituents (multiplicities \(3+1+3\)), again giving dimension 14. This agrees with the Hodge calculation.

## 3. Relation to the four-star rank-40 local system

Each genus-five fiber in the B-star construction has the same abstract deck-character dimensions \(2+2+2+4\). This makes it tempting to identify its rank-ten \(H^1\) with \(H^1(X(8))\). That identification is false in general: the displayed covers have different branch-involution behavior, and for the (3,4,5) master fiber an elliptic quotient has non-CM \(j=13027640977/21609\), whereas the simple isogeny factors of \(J(X(8))\) are CM.

The valid comparison is at the level of character dimensions and tensor architecture, not fiberwise Jacobian isogeny. The product quotient uses
\[
\bigoplus_\chi V_\chi\otimes V_\chi,
\]
whereas the four-star local system is a direct sum of moving \(H^1\)'s over the cuboid surface. A correspondence between these objects would require an actual algebraic cycle or a morphism of motives; matching dimensions and labels does not provide one.

## 4. Novelty correction: the B-star curve is already a known genus-five fibration fiber

Use the coordinate dictionary
\[
B=a_1,\quad A=a_2,\quad C=a_3,\quad
F=b_1,\quad E=b_3,\quad G=b_2,\quad D=c.
\]
The B-star fiber equations are
\[
E^2=B^2+A^2,\qquad
G^2=B^2+C^2,\qquad
D^2=B^2+F^2,
\]
while the base relation is
\[
F^2=A^2+C^2.
\]
Fixing \([A:C:F]\) on the conic \(F^2=A^2+C^2\), the remaining coordinates \([B:E:G:D]\) satisfy three diagonal quadrics in \(\mathbb P^4\), giving a canonical genus-five curve. This is exactly the kind of genus-five fiber obtained from a rank-three quadric fibration.

Stoll–Testa, §5, explicitly construct six genus-five fibrations from the six rank-three quadrics, and 22 further genus-five fibrations from rank-four quadrics (28 total). Their generic fibers are smooth canonical curves of genus five. Thus the B-star genus-five curve is not a newly discovered genus-five fibration: it is a coordinate/Kummer presentation of a known rank-three-quadric fiber family.

The four-star package can still be a useful equivariant organization of pullbacks and conjugates, and the explicit \(i\)-twisted stabilizer calculation remains meaningful. But the novelty claim must be narrowed:
- **Known:** genus-five fibrations on the cuboid surface, including the rank-three-quadric families (Stoll–Testa, §5).
- **Derived here:** the explicit B-star root-coordinate presentation and the checked stabilizer transport, assembled into the four-label equivariant local-system construction.
- **Not established as new:** a new genus-five fibration or a new intrinsic genus-five curve family on the cuboid surface.
- **Still open:** whether the four-star local system yields an algebraic correspondence with the rank-64 Picard lattice or any arithmetic obstruction.

## 5. References

- Stoll–Testa, *The surface parametrizing cuboids*, especially §§4–5: https://mathe2.uni-bayreuth.de/stoll/papers/Cuboidi.pdf.
- Horie–Yamauchi, *The L-function of the surface parametrizing cuboids*, arXiv:2512.22520: https://arxiv.org/abs/2512.22520.
- Repository notes on the four-star family and the X(8) product quotient.

No E1 conclusion follows from these geometric/cohomological identities.


## 6. Residual sign-group eigenspaces on the 14 algebraic tensor classes

There is also a useful second \(G_0\)-action. After quotienting \(X\times X\) by the diagonal copy of \(G_0\), the residual group
\[
(G_0\times G_0)/\Delta G_0\simeq G_0
\]
acts on \(\bar S\); Stoll–Testa identify it in cuboid coordinates with the independent sign changes of \(b_1,b_2,b_3\). Choose the residual action on the first factor. Then it acts on \(V_\chi\otimes V_\chi\) by the character \(\chi\). Consequently the middle Künneth invariant part decomposes into residual eigenspaces of dimensions
\[
4,\ 4,\ 4,\ 16
\]
for the three pairwise characters and the triple character. Its algebraic \((1,1)\)-part decomposes correspondingly as
\[
\boxed{2,\ 2,\ 2,\ 8}
\]
and its transcendental \((2,0)+(0,2)\)-part has the same dimensions \(2,2,2,8\). The two outer Künneth/Tate classes are residual-trivial.

This gives a more refined arithmetic-geometric target than the bare rank 14: compare the residual \((\mathbb Z/2)^3\)-character multiplicities \(2+2+2+8\) with the signed divisor/atom channels in the E1 and M-117/M-118 structures. It is only a representation ledger at present. No theorem identifies these four cohomological eigenspaces with the E1 signed Gaussian channels, and no valuation parity follows from the dimension match.
