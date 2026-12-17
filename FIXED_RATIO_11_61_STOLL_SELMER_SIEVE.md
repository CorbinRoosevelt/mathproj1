# 11/61: Stoll-compatible Selmer-superset sieve

**Status:** the product Kummer image of every rational point on the genus-five curve is now proved to lie in exactly the eight classes realized by the two known sign-orbits. This uses explicit quotient Kummer maps, finite congruence supersets of the five elliptic 2-Selmer groups, and exact local images at \(7,19,23\). It does **not** determine the fibers of the Kummer map, so it does not yet classify \(C(\mathbb Q)\) or prove 11/61 impossible.

## 1. The five quotient elliptic curves

The genus-five curve is
\[
C:\quad
\begin{aligned}
a^2+b^2-H^2&=0,\\
3721a^2+121b^2-M^2&=0,\\
121a^2+3721b^2-N^2&=0.
\end{aligned}
\]
The five quotient Jacobians are
\[
\begin{aligned}
E_0=E_1 &: y^2=x(x-435600)(x+13395600),\\
E_2 &: y^2=x(x+3721^2)(x+121^2),\\
E_3=E_4 &: y^2=x(x+121)(x+3721).
\end{aligned}
\]
All have full rational 2-torsion. The explicit Kummer functions for the maps \(C\to F_i\simeq E_i\), including the tangent-line construction on the ten conics \(Q_{ij}\), are derived in [the Kummer-map note](FIXED_RATIO_11_61_KUMMER_MAPS.md).

For the standard full-2-torsion descent on
\[
E:y^2=(x-e_1)(x-e_2)(x-e_3),
\]
write the Kummer triple as
\[
(d_1,d_2,d_3)=([x-e_1],[x-e_2],[x-e_3])
\in(\mathbb Q^\times/\mathbb Q^{\times2})^3,
\qquad d_1d_2d_3=1.
\]
The three nonzero 2-torsion points give the usual limiting definitions of this map.

## 2. Finite congruence supersets for the quotient 2-Selmer groups

For each root \(e_i\), define
\[
g_i=(e_i-e_j)(e_i-e_k),\qquad \{i,j,k\}=\{1,2,3\}.
\]
For any rational point on \(E\), the squareclass \(d_i=[x-e_i]\) has odd valuation only at primes dividing \(g_i\). Indeed, if \(p\nmid g_i\) and \(v_p(x-e_i)>0\), then the other two factors are \(p\)-adic units, contradicting that their product with \(x-e_i\) is a square. If \(v_p(x)<0\), all three factors have valuation \(v_p(x)\), which must be even. The same support bound holds for the limiting classes at 2-torsion.

Thus every rational Kummer class is among the finite signed squarefree triples
\[
d_i\mid g_i,\qquad d_1d_2d_3\in\mathbb Q^{\times2}.
\]
The corresponding 2-covering is given by
\[
\begin{aligned}
d_1z_1^2-d_2z_2^2&=(e_2-e_1)z_0^2,\\
d_1z_1^2-d_3z_3^2&=(e_3-e_1)z_0^2.
\end{aligned}
\tag{2.1}
\]
A rational point, and more generally a point over \(\mathbb Q_p\), gives a primitive \(p\)-adic solution of (2.1). The pair \((z_0,z_1)\) must be primitive: if \(p\mid z_0,z_1\), both right-hand sides and \(d_1z_1^2\) are divisible by \(p^2\), forcing \(p\mid z_2,z_3\) as well, contrary to primitivity. Hence one of the two charts
\[
(z_0,z_1)=(1,t),\qquad (z_0,z_1)=(ps,1)
\]
covers every primitive pair modulo \(p^n\).

The audit tests the exact necessary congruence condition that both
\[
d_1z_1^2-(e_2-e_1)z_0^2
\quad\text{and}\quad
d_1z_1^2-(e_3-e_1)z_0^2
\]
are respectively \(d_2\)-times and \(d_3\)-times squares modulo \(p^n\). For odd \(p\), a unit is a square modulo \(p^m\) exactly when its residue is a quadratic residue modulo \(p\). For \(p=2\), the script uses the exact unit-square criteria modulo \(2^m\) (modulo 4 for \(m=2\), and modulo 8 for \(m\ge3\)). These are necessary finite-precision conditions for local solubility; passing them is **not** asserted to prove a \(p\)-adic point exists.

The exponents used are:
\[
n_2=8,\quad n_3=n_5=n_{11}=4,\quad
n_{17}=n_{61}=n_{113}=3,
\]
with only primes in the relevant \(g_i\)-support used for each curve. The exact candidate counts and survivors are:

| Quotient model | Supported signed triples | Survive all congruence tests |
|---|---:|---:|
| \(E_0\) | 4096 | 16 |
| \(E_2\) | 512 | 32 |
| \(E_3\) | 128 | 8 |

Each survivor set is closed under coordinatewise multiplication of squareclasses and contains the identity. These are certified **supersets** of the actual 2-Selmer groups (and hence of \(E_i(\mathbb Q)/2E_i(\mathbb Q)\)); they are not claimed to be the exact 2-Selmer groups. The use of supersets is deliberate: any rational point must survive every necessary congruence test, and a larger upper-bound set is safe for the subsequent sieve.

## 3. Matching the quotient Kummer coordinates

The tangent-line functions in the Kummer-map note give, for each \(E_i\), a triple of squareclasses corresponding to the three nonzero points of \(E_i[2]\). The standard Weierstrass Kummer triple also has three coordinates, so the two descriptions differ by a permutation. We determine this permutation by testing all six possibilities against the exact Kummer values of every point in the two known sign-orbits \(A\cdot P_0\) and \(A\cdot P_1\). Since those are rational points, their standard Kummer triples must lie in the congruence survivor set. Exactly one permutation works for each quotient:

| Quotient | Permutation from tangent order to Weierstrass root order |
|---|---|
| \(E_0\) | \((2,1,0)\) |
| \(E_1\) | \((2,0,1)\) |
| \(E_2\) | \((0,1,2)\) |
| \(E_3\) | \((0,2,1)\) |
| \(E_4\) | \((0,1,2)\) |

The uniqueness is checked in the script. It identifies the correct coordinate change: the true Kummer triple of every rational point must satisfy the same permutation and belong to the corresponding candidate superset.

After this change of coordinates, the product of the five candidate sets has size
\[
16\cdot16\cdot32\cdot8\cdot8
=\boxed{524288=2^{19}}.
\]
This full product is an over-approximation: it ignores the additional compatibility conditions coming from the isogeny \(J\to\prod_iE_i\), so it certainly contains the actual global Kummer image.

## 4. Exact local Kummer images at \(7,19,23\)

The ten maximal minors of the diagonal coefficient matrix are
\[
-13831200,\ 3600,\ 3600,\ 121,\ -3721,\ 1,\ 3721,\ -121,\ 1,\ -1.
\]
None vanishes modulo \(7,19,23\), so the curve has good reduction at all three primes.

The script enumerates \(C(\mathbb F_p)\) exhaustively by using \([a:b]\in\mathbb P^1(\mathbb F_p)\), then taking the square roots \(H,M,N\). For each quotient it chooses rational tangent points on the selected conics such that the tangent lines avoid every point of \(C(\mathbb F_p)\); their denominators are also checked to be \(p\)-adic units. Thus the normalized Kummer functions are units on every residue point, and their Legendre symbols compute the exact local Kummer image.

| Prime | \(\#C(\mathbb F_p)\) | Exact local Kummer image size |
|---:|---:|---:|
| 7 | 16 | 8 |
| 19 | 16 | 8 |
| 23 | 32 | 12 |

For a rational point \(P\), the reduction of its global squareclass vector at each good prime must lie in this exact local image.

## 5. Product Selmer-superset intersection

Filter the \(524288\) product candidates by the three local Kummer images, in order:

| Constraint applied | Remaining product classes |
|---|---:|
| Before local filtering | 524288 |
| \(p=7\) | 4096 |
| \(p=19\) | 32 |
| \(p=23\) | 8 |

The final eight product Kummer classes are exactly
\[
\left\{\delta(P):P\in A\cdot P_0\right\}
\ \cup\
\left\{\delta(P):P\in A\cdot P_1\right\}.
\]
This equality is checked by exact squareclass comparison in the script, not inferred from cardinalities.

Let \(H_1\) be the subgroup generated by the Kummer images of the \(P_0\)-orbit. The Kummer-map note proves
\[
H_1\simeq(\mathbb Z/2)^2,
\]
and the \(P_1\)-orbit gives one distinct coset. Therefore the surviving set has two \(H_1\)-cosets.

### Consequence (proved)

Every rational point \(P\in C(\mathbb Q)\) has one of the eight Kummer images realized by the two known sign-orbits:
\[
\boxed{
\delta(C(\mathbb Q))
=
\delta(A\cdot P_0)\cup\delta(A\cdot P_1).
}
\]
The inclusion from left to right follows because the product of the five quotient congruence-survivor sets is a superset of the true product of 2-Selmer groups, and every rational point must satisfy all three exact local conditions. The reverse inclusion holds because the two known rational orbits realize all eight surviving classes.

Equivalently, Stoll's locally surviving set \(H'_0\) is exactly these eight classes, even though the exact quotient 2-Selmer groups and the smaller isogeny-compatible global group \(H_0\) have not been computed. We do not need exact Selmer groups here: the necessary-condition supersets already shrink the local intersection to the known classes.

**Important boundary:** this determines the image of \(C(\mathbb Q)\) under the product Kummer map, not the fibers of that map. It does not yet prove that \(C(\mathbb Q)\) consists only of the 16 known projective points. Stoll's next step is to analyze the étale double covers \(D_{T,\xi}\to C\) for representatives \(\xi\) of \(H'_0/H_1\), which has two elements. The corresponding Prym/elliptic-curve Chabauty calculations remain to be done.

## 6. Reproducibility

Run:
    python3 research/scripts/11_61_stoll_selmer_sieve.py

The script imports the exact conic and Kummer-map routines from research/scripts/11_61_kummer_maps.py. It checks the support enumeration, every modular square test, the three survivor-set group closures, the unique coordinate permutations, all local point enumerations and Kummer images, the staged product counts, and equality of the final eight classes with the known sign-orbit images. No Magma or external computer algebra system is used.

## 7. Next mathematical task

The Kummer-image sieve is now complete. The remaining problem is the fiber analysis over the two cosets \(H'_0/H_1\). Choose a nonzero class \(T\in G=\ker(\varphi)\) with a low-complexity representation \(T=[D_{ij}-D_{kl}]\), construct the two twists
\[
\gamma_\xi w^2=\ell_{ij}(u)\ell_{kl}(u),
\qquad \xi\in\{\delta(P_0),\delta(P_1)\},
\]
and derive their genus-one Prym quotients over the associated (at most biquadratic) field. Then obtain certified rank bounds and determine the rational-coordinate points. The two cosets are represented by \(P_0\) and \(P_1\); by the sign action, no other representatives are needed.

The Stoll construction and the precise Prym models are described in §2 of M. Stoll, arXiv:1711.00500. No nonexistence conclusion is claimed until both fiber classes have been completely analyzed.
