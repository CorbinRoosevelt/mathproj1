# The modular \(X(8)\) product is the canonical fixed-curve bridge; the B-star family is a different cover

**Date:** 2026-12-11  
**Status:** literature crosswalk and exact branch-inertia comparison. This refines the four-star construction and redirects the Picard/Jacobian test. No E1 obstruction is proved.

## 1. A stronger fixed-curve connection already exists in the literature

Horie–Yamauchi, *The \(L\)-function of the surface parametrizing cuboids*, state that over \(K=\mathbb Q(i)\) the singular cuboid surface is a quotient
\[
\bar S_K \simeq (X(8)_K\times X(8)_K)/\Delta G,
\]
where \(G=\ker(\mathrm{PSL}_2(\mathbb Z/8)\to\mathrm{PSL}_2(\mathbb Z/4))\). They give a genus-five model
\[
X(8):\quad u^2=2xy,\qquad v^2=x^2-y^2,\qquad w^2=x^2+y^2
\]
in \(\mathbb P^4\). Thus the cuboid surface already has a fixed genus-five modular curve as a factor in a product-quotient construction. This is more direct than trying to turn the variable master-fiber curve into a fixed curve.

Their cohomological calculation gives \(\operatorname{rank}H^2(\bar S)=30\), and for the minimal resolution \(S\), \(\operatorname{rank}\operatorname{Pic}(S_{\overline{\mathbb Q}})=64\). The 48 exceptional curves account for the resolution contribution; the remaining surface cohomology is controlled by the quotient of \(X(8)\times X(8)\). Their theorem also describes the Galois module of the Picard group by fields of definition (34 divisors over \(\mathbb Q\), 26 over \(\mathbb Q(i)\), one over \(\mathbb Q(\sqrt{-2})\), and three over \(\mathbb Q(\sqrt2)\)). This is an arithmetic Galois-module description, not yet the geometric \(\operatorname{Aut}(S)\)-character table needed for the B-stabilizer comparison.

Sources:
- Horie–Yamauchi, arXiv:2512.22520, especially §3 and §4: https://arxiv.org/abs/2512.22520.
- Stoll–Testa, *The surface parametrizing cuboids*, §4 and Picard-group sections: https://mathe2.uni-bayreuth.de/stoll/papers/Cuboidi.pdf.

## 2. The B-star master curve and \(X(8)\) have the same abstract branch-label pattern, but not the same displayed G-cover

The master-fiber curve is
\[
C_{U,V,W}:\quad
y_U^2=\tau^2+U^2,\quad
y_V^2=\tau^2+V^2,\quad
y_W^2=\tau^2+W^2.
\]
Its deck group \(G_0=(\mathbb Z/2)^3\) changes the three square-root signs. The six branch values are
\[
\{\pm iU,\pm iV,\pm iW\};
\]
the three inertia labels each occur on one opposite pair. The base involution
\[
\iota(\tau)=-\tau
\]
swaps the two branch points in each of these three inertia pairs and commutes with the deck group.

For the displayed sign-cover model of \(X(8)\), use \(t=y/x\). Its equations become
\[
u^2=2t,\qquad v^2=1-t^2,\qquad w^2=1+t^2.
\]
The branch pairs and inertia labels are
\[
\{0,\infty\}\ (e_u),\qquad
\{1,-1\}\ (e_v),\qquad
\{i,-i\}\ (e_w).
\]
There is **no** Möbius involution of the \(t\)-line that swaps the two points in all three of these inertia pairs. Indeed, any Möbius map swapping \(0\) and \(\infty\) has the form \(t\mapsto k/t\). Swapping \(1\) and \(-1\) forces \(k=-1\), but then \(i\mapsto i\), not \(-i\).

Consequently the two displayed \((\mathbb Z/2)^3\)-covers are not isomorphic as Galois covers, even allowing an automorphism of the deck group: an equivariant isomorphism would transport the commuting base involution of the master curve to an involution swapping the two points in each inertia pair of the \(X(8)\) cover, which the calculation rules out. This does **not** rule out an isomorphism of the underlying abstract genus-five curves, or an isomorphism using a different \((\mathbb Z/2)^3\)-subgroup of \(\operatorname{Aut}(X(8))\).

Thus the four-star relative family remains a distinct family-level construction; it should not be identified with the fixed modular \(X(8)\) factor.

## 3. What the Picard/Jacobian comparison should actually target

For either displayed cover, the deck-character decomposition has the same dimensions:
\[
H^1(C)\;=\;
H^1(E_{UV})\oplus H^1(E_{UW})\oplus H^1(E_{VW})
\oplus H^1(C_{UVW}),
\]
of dimensions \(2+2+2+4=10\). The first three factors are elliptic quotients; the triple-character quotient is genus two. In the master-fiber setting its genus-two Jacobian further splits into two elliptic factors in the five-factor isogeny decomposition.

The product-quotient description of \(\bar S\) therefore points to the natural fixed-curve cohomology object
\[
H^1(X(8))\otimes H^1(X(8)),
\]
of dimension \(100\), with the diagonal finite-group invariants and quotient/resolution contributions producing the surface \(H^2\) and its algebraic part. This is the correct place to look for a Picard/Jacobian correspondence—not to force the rank-40 direct sum of four moving master-fiber local systems to equal the rank-64 Picard representation.

A useful dimension ledger is:
- \(\dim H^1(X(8))=10\);
- \(\dim(H^1(X(8))\otimes H^1(X(8)))=100\);
- \(\dim H^2(\bar S)=30\);
- \(\operatorname{rank}\operatorname{Pic}(S)=64\), including the 48 exceptional classes.

These dimensions are not themselves a decomposition: the quotient invariants, Tate summands, exceptional classes, and transcendental complement must be separated before comparing representations.

## 4. Representation-theoretic conclusion and revised next test

The six weight-one/weight-two characters of the sign-cover deck group form the abstract six-edge \(S_4\)-module after fixing the omitted triple character. This remains a valid finite-group identification. It is not an action of that full \(S_4\) on one displayed genus-five fiber: the branch inertia set of the fixed cover is only the three basis labels, and its normalizer must preserve that branch data.

The cuboid surface's full geometric automorphism group has
\[
1\to(\mathbb Z/2)^6\to\operatorname{Aut}(S)\to S_4\to1.
\]
The Horie–Yamauchi paper supplies the Galois representation of \(\operatorname{Pic}(S)\), but does not, in the cited theorem, give the geometric \(\operatorname{Aut}(S)\)-character table. Stoll–Testa give 140 explicit curve generators for the Picard lattice and the geometric automorphism group. A concrete next calculation is therefore:
1. use the Stoll–Testa curve generators and their intersection matrix to compute the matrices of the two B-stabilizer generators on \(\operatorname{Pic}(S)\otimes\mathbb Q\);
2. independently compute the B-stabilizer action on the five isogeny factors of \(J(X(8))\) (or on the relevant \(H^1(X(8))\) character pieces);
3. compare irreducible constituents only after accounting for the diagonal quotient subgroup and the 48 exceptional classes.

A match would give a candidate algebraic correspondence channel; a mismatch would rule out that specific channel. Neither result alone gives an E1 or perfect-cuboid obstruction.

## 5. Novelty boundary

- **Known:** the cuboid surface as a quotient of \(X(8)\times X(8)\); the genus-five modular model; the rank-64 Picard group and its Galois-module structure (Horie–Yamauchi; Stoll–Testa).
- **Derived here:** the explicit no-isomorphism test for the two *displayed deck-cover structures* using the base-involution/branch-pair argument.
- **Still candidate-new:** the four-star relative family over the cuboid surface and its induced rank-40 equivariant local system, subject to a broader literature search.
- **Not proved:** an \(\operatorname{Aut}(S)\)-equivariant Picard/Jacobian correspondence, a splitting of the automorphism extension, a new Selmer condition, E1, or perfect-cuboid nonexistence.


## 6. A concrete fiberwise Jacobian-isogeny test also fails

There is a sharper test than comparing the six abstract character labels. For the master Pythagorean triple \((U,V,W)=(3,4,5)\), the pair-character quotient associated with \(U,V\) is
\[
E_{34}:\quad z^2=(\tau^2+9)(\tau^2+16).
\]
Its four branch points are \(\pm3i,\pm4i\), so a Legendre parameter is
\[
\lambda=\left(\frac{4-3}{4+3}\right)^2=\frac1{49}.
\]
Consequently
\[
j(E_{34})
=256\frac{(1-\lambda+\lambda^2)^3}{\lambda^2(1-\lambda)^2}
=\frac{13027640977}{21609}.
\]
This is rational but not an integer, hence is not an algebraic integer. A CM elliptic curve has an algebraic-integer \(j\)-invariant, so \(E_{34}\) is non-CM.

By contrast, Horie–Yamauchi's explicit decomposition of \(S_2(\Gamma(8))\) (§3) is built from \(f_{32}\), its oldform \(f_{32}(2\tau)\), \(f_{64}\), and the conjugate pair \(g_{64,\pm2i}\). They identify \(f_{32},f_{64}\) as CM by \(\mathbb Q(i)\) and \(g_{64,\pm2i}\) as CM by \(\mathbb Q(\sqrt{-2})\). Thus the simple isogeny factors of \(J(X(8))\) are CM (the \(g\)-pair contributes the corresponding CM abelian-surface piece). In particular \(J(X(8))\) has no non-CM elliptic isogeny factor.

Since \(E_{34}\) is an elliptic quotient of \(C_{3,4,5}\), Poincaré reducibility makes it an elliptic isogeny factor of \(J(C_{3,4,5})\). Therefore
\[
\boxed{J(C_{3,4,5})\not\sim_{\mathbb C}J(X(8)).}
\]
This rules out a naive fiberwise full-Jacobian isogeny between this master fiber and the fixed modular curve. It does not rule out correspondences between selected non-isogenous factors after a base change, a correspondence involving \(X(8)\times X(8)\), or a different special master fiber. The calculation is a concrete negative test, not a statement that no Picard/Jacobian correspondence exists for the surface.


## 7. Uniform non-CM obstruction for every primitive Pythagorean master triple

For any distinct nonzero parameters \(r,s\), the pair-character quotient
\[
E_{r,s}:\quad z^2=(t^2+r^2)(t^2+s^2)
\]
has
\[
j(E_{r,s})=
\frac{16(r^4+14r^2s^2+s^4)^3}
{r^2s^2(r^2-s^2)^4}.
\]
This follows by taking the Legendre parameter \(\lambda=((r-s)/(r+s))^2\) and simplifying the usual \(j\)-formula.

Suppose \(r,s\) are coprime positive integers and an odd prime \(p\) divides \(r\). Then \(p\nmid s\), and
\[
r^4+14r^2s^2+s^4\equiv s^4\not\equiv0\pmod p.
\]
The numerator of \(j\) is therefore a \(p\)-adic unit, while its denominator has \(p\)-adic valuation at least \(2v_p(r)>0\). Thus \(j\notin\mathbb Z\). The same argument applies if \(p\mid s\). Since a rational CM \(j\)-invariant is an algebraic integer, \(E_{r,s}\) is non-CM.

Now let \((U,V,W)\) be a primitive positive Pythagorean triple. For the pairs \((U,W)\) and \((V,W)\), use an odd prime divisor of \(W>1\). For \((U,V)\), use an odd prime divisor of the odd leg, which is greater than one in every nontrivial positive Pythagorean triple. Hence all three elliptic pair-character quotients
\[
E_{U,V},\quad E_{U,W},\quad E_{V,W}
\]
are non-CM.

Each is a quotient of the genus-five sign-cover curve
\[
C_{U,V,W}:\quad y_U^2=t^2+U^2,\quad
y_V^2=t^2+V^2,\quad
y_W^2=t^2+W^2.
\]
By Poincaré reducibility, each quotient elliptic curve occurs as an isogeny factor of \(J(C_{U,V,W})\). Since all simple isogeny factors of \(J(X(8))\) are CM (Horie–Yamauchi §3; equivalently Beauville's \(J(X(8))\sim E_i^3\times E_{\sqrt{-2}}^2\)), it follows that
\[
J(C_{U,V,W})\not\sim_{\mathbb C}J(X(8))
\]
for every primitive positive Pythagorean triple \((U,V,W)\).

**Scope condition:** this uniform statement applies when the three parameters of the master curve are exactly a primitive Pythagorean triple (or a common nonzero rational scaling thereof). It does not automatically apply to a different master-curve normalization whose three parameters are not pairwise coprime Pythagorean data. It rules out full Jacobian isogeny to \(X(8)\), not correspondences involving selected factors or the product \(X(8)\times X(8)\).
