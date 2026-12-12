# The B-star genus-five family induces a four-star equivariant local system for the cuboid-surface automorphism group

**Date:** 2026-12-11  
**Status:** explicit relative genus-five family on the cuboid surface, exact stabilizer equivariance, and induced four-family construction. The full automorphism extension acts on the family; its quotient $S_4$ acts on the four family labels. This is not an $S_4$-action on one fixed genus-five fiber, nor yet a correspondence of cycles between the surface and a single curve.

## 1. The construction question

M-84 identifies the six physical atom labels with the six edges of the tetrahedron on the four square-coordinate labels. M-89/M-93 identify the six genus-five half-function characters with another six-edge $S_4$-module. The earlier S4 crosswalk proves the two abstract six-edge permutation modules are isomorphic, but the full $S_4$ does not preserve the three branch-inertia labels of one fixed genus-five cover.

The useful replacement is to let the chosen star center vary. The cuboid surface has four vertices, hence four three-edge stars. The B-star family is already explicit in M-26/M-27/M-88/M-168. Its stabilizer preserves that family, so it can be transported to the other three stars by the full automorphism group.

## 2. The B-star family over the cuboid surface

Use Stoll–Testa coordinates identified with the repository's physical notation by
$$
B=a_1,\quad A=a_2,\quad C=a_3,\quad D=c,\quad
F=b_1,\quad G=b_2,\quad E=b_3.
$$
On the cuboid surface the B-star equations are
$$
E^2=B^2+A^2,\qquad
G^2=B^2+C^2,\qquad
D^2=B^2+F^2.
$$
Let $S^\circ$ be the intersection of the 24 translates of the open set on which $A,C,F$ are nonzero and their squares are pairwise distinct. Thus $S^\circ$ is stable under the full automorphism group and every conjugate star family is smooth there. Define the relative curve by the smooth projective completion of
$$
\boxed{
\mathcal C_B:\quad
Y_A^2=t^2+A^2,\quad
Y_C^2=t^2+C^2,\quad
Y_F^2=t^2+F^2
}
$$
over $S^\circ$. Its fiber over a surface point is a degree-eight $(\mathbb Z/2)^3$-cover of the $t$-line branched at
$$
\pm iA,\quad\pm iC,\quad\pm iF.
$$
The Riemann–Hurwitz calculation gives genus five: degree eight, six branch values, and four simple ramification points over each branch value yield
$$
2g-2=8(-2)+6\cdot4=8.
$$
Because the cuboid surface is projective, the letters $A,C,F,B,E,G,D$ are homogeneous coordinate sections, not globally defined scalar functions. The construction is made global by taking $\mathcal L=\mathcal O_S(1)$: the variables $t,Y_A,Y_C,Y_F$ are fiber coordinates in $\mathcal L$, and the equations are homogeneous identities in $\mathcal L^{\otimes2}$. Equivalently, the projective completion is formed in the associated projective bundle over $S^\circ$. On a trivializing chart this is exactly the displayed affine model. Thus the family is independent of a choice of projective scaling.

The cuboid coordinates give a section
$$
t=B,\qquad (Y_A,Y_C,Y_F)=(E,G,D).
$$
Thus this is a family over the surface, not merely a curve attached after choosing one rational cuboid.

For a master-tuple specialization, put $k=U_1/g$. The standard coordinates in M-26/M-27 satisfy
$$
(A,C,F)=k(U,V,W),\qquad
(B,E,G,D)=k(\tau,y_U,y_V,y_W).
$$
Consequently $\mathcal C_B$ is exactly the Cipollini genus-five master-fiber curve after common scaling by $k$. The relative construction is therefore the same B-star curve already in the repository, now kept over the cuboid surface instead of over a fixed master parameter triple.

## 3. The B-vertex stabilizer really preserves the family

Stoll–Testa's geometric automorphism group $\widetilde G=\operatorname{Aut}(S)$ has an exact sequence
$$
1\longrightarrow K\cong(\mathbb Z/2)^6
\longrightarrow\widetilde G
\longrightarrow S_4\longrightarrow1.
$$
Let $\widetilde H_B$ be the preimage of the stabilizer of the B-vertex. Its image in $S_4$ is $S_3$.

The ordinary permutation $A\leftrightarrow C$, $E\leftrightarrow G$, fixing $B,F,D$, visibly preserves the family by swapping $(A,Y_A)$ and $(C,Y_C)$.

The less obvious Stoll–Testa generator
$$
A\mapsto A,\quad B\mapsto B,\quad C\mapsto-iD,\quad
D\mapsto iC,\quad E\mapsto E,\quad
F\mapsto-iG,\quad G\mapsto iF
$$
also preserves its form. It sends the parameter triple
$$
(A,C,F)\longmapsto(A,-iD,-iG)
$$
and the root triple
$$
(Y_A,Y_C,Y_F)\longmapsto(Y_A,iF,iC).
$$
The two transformed equations are exactly
$$
(iF)^2=B^2+(-iD)^2,\qquad
(iC)^2=B^2+(-iG)^2,
$$
which follow from $D^2=B^2+F^2$ and $G^2=B^2+C^2$. The first equation $E^2=B^2+A^2$ is fixed. These transformations generate the required $S_3$ action on the three incident Pythagorean relations, up to the sign kernel $K$. Every element of $K$ changes ambient coordinate signs only; because the family equations use squares, it preserves the relative family. On a fiber these lifts act by sign automorphisms of the cover (root sign changes and, where applicable, the base involution $t\mapsto-t$); they need not act trivially on cohomology.

This is the crucial check: the B-star family is stable under the full preimage $\widetilde H_B$, not just under the obvious permutation of $(U,V,W)$.

## 4. Induce the family from one star to all four stars

The coset set
$$
\widetilde G/\widetilde H_B
$$
has four elements, identified with the four square-coordinate vertices. Since $\widetilde H_B$ preserves $\mathcal C_B$, its conjugates define a well-defined four-member family
$$
\mathcal C^{(4)}
=\coprod_{g\widetilde H_B\in\widetilde G/\widetilde H_B}
g\mathcal C_B.
$$
The full group $\widetilde G$ acts on this disjoint union and on its projection to the cuboid surface. On the four summand labels this action factors through
$$
\widetilde G/K\cong S_4,
$$
and is the natural permutation action on the four vertices. The action on the fibers retains the sign-kernel sign automorphisms; these can include root sign changes and the base involution, so they need not be trivial on cohomology.

On the smooth locus, each fiber has genus five, so the direct sum of first cohomology local systems
$$
\boxed{
\mathscr H
=\bigoplus_{v\in\{A,B,C,D\}}R^1\pi_{v*}\mathbb Q_\ell
}
$$
has rank $4\cdot 2\cdot5=40$ and is $\widetilde G$-equivariant. Its four summand labels carry the full $S_4$ permutation representation. The six half-function character labels in each summand are transported by the same action; the omitted triple character remains the distinguished invariant character in the $S_4$ edge-module description.

**Important precision:** Stoll–Testa give an extension $\widetilde G\to S_4$, not a stated splitting. Therefore what is proved is an action of $\widetilde G$ on the total local system whose permutation on the four summands factors through $S_4$. I do not claim a standalone $S_4$ action on the total cohomology local system unless the extension is shown to split or the kernel action is quotiented out. This is the correct resolution of the earlier single-fiber branch-inertia obstruction.

### Deck-character decomposition of each rank-ten summand

For a fiber with parameters $(A,C,F)$, the nontrivial deck characters split the first cohomology as
$
H^1(C_B,\mathbb Q_\ell)
=
H^1(E_{AC})\oplus H^1(E_{AF})\oplus H^1(E_{CF})
\oplus H^1(C_{ACF}),
$
with dimensions $2+2+2+4=10$. The three weight-one characters have rational quotient genus zero and contribute no $H^1$; the three weight-two characters give the pairwise elliptic quotients; the triple character gives the genus-two quotient. This is the character decomposition already underlying M-89/M-90, now interpreted fiberwise in the relative family. The three elliptic summands are permuted when the star's three incident triangles are permuted; the genus-two summand is the distinguished triple-character part. This describes the deck decomposition, not a representation of the full stabilizer on one generic fiber (the stabilizer moves the base point).

## 5. What this gives, and what it does not

**Established construction**
- The B-star genus-five curve is a relative family over an open subset of the cuboid surface.
- Its B-vertex stabilizer preserves the family, including the nontrivial generator involving $i$.
- Induction over the four vertices gives a $\widetilde G$-equivariant four-family; the quotient $S_4$ permutes its four labels.
- The resulting rank-40 cohomology local system is a natural object carrying the full tetrahedral symmetry without forcing that symmetry to preserve one chosen genus-five fiber.

**Not established**
- A morphism from the cuboid surface to one fixed genus-five curve.
- An algebraic cycle in $S\times C$ inducing a correspondence between $\operatorname{Pic}(S)$ and $J(C)$.
- A decomposition of $\operatorname{Pic}(S)$ or its rank-64 lattice from this rank-40 local system.
- A new Selmer condition, valuation restriction, E1 consequence, or perfect-cuboid nonexistence result.
- A splitting of the Stoll–Testa automorphism extension.

The family is a genuine geometric bridge and a candidate source of Picard/Kummer compatibility conditions, but the arithmetic map from the surface Picard lattice to the relative Jacobian remains to be constructed.

## 6. Literature and novelty boundary

- Stoll–Testa, *The surface parametrizing cuboids*, prove the full geometric automorphism group, its exact sequence with $S_4$ quotient, and the six tetrahedral Pythagorean quadrics. Their explicit generator is the source of the $i$-twisted stabilizer calculation above: https://mathe2.uni-bayreuth.de/stoll/papers/Cuboidi.pdf.
- Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers*, supplies the genus-five master-fiber curve and its correlated elliptic quotients: https://arxiv.org/abs/2609.14526.
- Generalized-Fermat/abelian-cover automorphism theory emphasizes that a normalizer of a deck group must respect the branch data. The present cover has six branch values with repeated inertia labels, so it should not be silently identified with the standard generalized-Fermat type-(2,3) model. See https://doi.org/10.1016/j.jpaa.2016.12.011.

I did not find a published source constructing this relative B-star family over the cuboid surface or inducing its four-star local system. The construction above is derived from the explicit Stoll–Testa generator and the M-26/M-27 coordinate identities. This is candidate-new synthesis relative to the inspected literature, not an absolute priority claim.

## 7. The next arithmetic-geometric test

Compute the $\widetilde G$-representation on the rank-64 Picard lattice from Stoll–Testa and compare it with the monodromy/deck representation on the rank-40 local system $\mathscr H$. The first concrete target is the B-stabilizer restriction:
- decompose $H^1(C_B)$ under the deck group $(\mathbb Z/2)^3$;
- compute the action of the two explicit B-stabilizer generators on the five elliptic/genus-two character pieces;
- compare these characters with the restriction of $\operatorname{Pic}(S)\otimes\mathbb Q$ to the same stabilizer.

A matching constituent would identify a plausible correspondence channel. A mismatch would be a rigorous representation-theoretic obstruction to the proposed Picard/Jacobian bridge. Either outcome is useful; neither should be mistaken for a cuboid obstruction.

## 8. Dependencies

- M-26/M-27: master-fiber curve and physical-coordinate scaling.
- M-84: physical K4 and S4 edge representation.
- M-88/M-89/M-93: B-star sum K4 and six character labels.
- M-168: B-star S3 as the point stabilizer in the surface S4 quotient.
- Stoll–Testa, *The surface parametrizing cuboids*.
- Cipollini, arXiv:2609.14526.


## 9. Literature audit correction: this is a known genus-five fibration in new coordinates

Stoll–Testa §5 already construct six genus-five fibrations from the six rank-three quadrics, plus 22 further genus-five fibrations from rank-four quadrics. Under the coordinate dictionary in §2, the B-star base relation is
\[
F^2=A^2+C^2,
\]
and fixing \([A:C:F]\) leaves the three quadrics
\[
E^2=B^2+A^2,\quad G^2=B^2+C^2,\quad D^2=B^2+F^2
\]
in \([B:E:G:D]\). This is a genus-five fiber of the rank-three-quadric fibration associated with \(F^2=A^2+C^2\). Thus the genus-five fiber family itself is not new; the construction is a root-coordinate presentation and an equivariant pullback/package of a known fibration.

The potentially new part is narrower: the explicit \(i\)-twisted stabilizer transport and the four-label \(\widetilde G\)-equivariant organization of the pulled-back relative cohomology system. I have not found this exact package in the inspected literature, but it is candidate-new synthesis only. The previous wording in §6 should be read with this qualification: no claim of a new intrinsic genus-five fibration is made.
