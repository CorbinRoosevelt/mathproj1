# 11/61: explicit Kummer maps on the five elliptic quotients

**Status:** the quotient Kummer functions and the images of the two known rational sign-orbits are now derived explicitly and checked by exact rational arithmetic. The local Kummer images at the two good primes 7 and 19 are also computed exactly. The five quotient 2-Selmer groups, the global compatible set \(H_0\), and the global local-intersection \(H'_0\) remain uncomputed. This is not a rational-point classification.

## 1. The curve and its five quotient curves

Write the genus-five curve as
\[
C:\quad
\begin{aligned}
a^2+b^2-H^2&=0,\\
3721a^2+121b^2-M^2&=0,\\
121a^2+3721b^2-N^2&=0.
\end{aligned}
\]
The coordinates are ordered \((u_0,u_1,u_2,u_3,u_4)=(a,b,H,M,N)\). The coefficient matrix of the three diagonal quadrics is
\[
A=\begin{pmatrix}
1&1&-1&0&0\\
3721&121&0&-1&0\\
121&3721&0&0&-1
\end{pmatrix}.
\]
A basis of its nullspace is
\[
V=(0,1,1,121,3721),\qquad W=(1,0,1,3721,121).
\]

For each \(i\), let \(F_i=C/\langle\sigma_i\rangle\), where \(\sigma_i\) changes the sign of \(u_i\). The five Jacobians are the elliptic curves
\[
\begin{aligned}
E_0=E_1 &: y^2=x(x-435600)(x+13395600),\\
E_2 &: y^2=x(x+3721^2)(x+121^2),\\
E_3=E_4 &: y^2=x(x+121)(x+3721).
\end{aligned}
\]
The three distinct isomorphism classes and their models are independently audited in research/scripts/5_13_stoll_quotient_curves.py; that historical filename is explicitly marked as operating on this 11/61 curve, not the 5/13 system.

## 2. Conics and tangent-line Kummer functions

For each pair \(i\ne j\), eliminating \(u_i,u_j\) gives a conic \(Q_{ij}\) in the other three coordinates. If \(k,l,m\) are the remaining indices in increasing order, its equation is
\[
c_k u_k^2+c_lu_l^2+c_mu_m^2=0,
\]
where
\[
(c_k,c_l,c_m)=
\bigl(\det(C_l,C_m),\det(C_m,C_k),\det(C_k,C_l)\bigr),
\quad C_r=(V_r,W_r).
\]
The ten equations are:

| Conic | Equation |
|---|---|
| \(Q_{01}\) | \(-13831200H^2+3600M^2+3600N^2=0\) |
| \(Q_{02}\) | \(-13831200b^2-121M^2+3721N^2=0\) |
| \(Q_{03}\) | \(-3600b^2-121H^2+N^2=0\) |
| \(Q_{04}\) | \(3600b^2-3721H^2+M^2=0\) |
| \(Q_{12}\) | \(-13831200a^2+3721M^2-121N^2=0\) |
| \(Q_{13}\) | \(-3600a^2+3721H^2-N^2=0\) |
| \(Q_{14}\) | \(3600a^2+121H^2-M^2=0\) |
| \(Q_{23}\) | \(121a^2+3721b^2-N^2=0\) |
| \(Q_{24}\) | \(3721a^2+121b^2-M^2=0\) |
| \(Q_{34}\) | \(a^2+b^2-H^2=0\) |

Let \(R_{ij}\in Q_{ij}(\mathbb Q)\) be any rational point, and let
\[
\ell_{ij}(u)=\sum_{r\notin\{i,j\}}c_r(R_{ij})_r u_r
\]
be the tangent line to \(Q_{ij}\) at \(R_{ij}\). The projection \(F_i\to Q_{ij}\) is a double cover. Its fiber \(D_{ij}\) over \(R_{ij}\) is a degree-two divisor on \(F_i\). Since a tangent line cuts out \(2R_{ij}\) on the conic, its pullback cuts out \(2D_{ij}\). Thus, for fixed \(i\),
\[
\operatorname{div}_{F_i}\!\left(\frac{\ell_{ij}}{\ell_{ik}}\right)
=2(D_{ij}-D_{ik}).
\]
The divisor class \(D_{ij}-D_{ik}\) is a 2-torsion point of \(\operatorname{Pic}^0(F_i)\): the divisors \(2D_{ij}\) and \(2D_{ik}\) are both hyperplane sections. The four choices \(j\ne i\) give the four half-hyperplane classes, and their pairwise differences give the three nonzero points of \(E_i[2]\).

Consequently, after identifying \(F_i\) with \(E_i\) by taking the image of \(P_0\) as origin, the normalized functions
\[
f_{i,j}(P)=
\frac{\ell_{ij}(P)\ell_{i,j_0}(P_0)}
     {\ell_{i,j_0}(P)\ell_{ij}(P_0)}
\qquad (j\ne i,j_0)
\]
give the Kummer squareclasses of \(\pi_i(P)-\pi_i(P_0)\) at the three nonzero 2-torsion points. Here \(j_0\) is any fixed reference index different from \(i\). The normalization makes \(f_{i,j}(P_0)=1\). The three resulting squareclasses have product 1, so two are independent.

This construction is the tangent-line realization of the Kummer functions in Stoll's diagonal-genus-five setup. It is independent of the chosen rational tangent points: changing \(R_{ij}\) changes the corresponding function by a square times a constant, and the normalization at \(P_0\) removes the constant squareclass.

For reproducibility, the script chooses \(R_{ij}\) as the second intersection of a rational line through the projection of \(P_0\). If \(p\) is that projected point and \(v\) a rational direction, the second intersection is
\[
R_{ij}=p+\lambda v,\qquad
\lambda=-\frac{2\sum c_rp_rv_r}{\sum c_rv_r^2}.
\]
All ten conic identities, tangent identities, and nonvanishing conditions on the two known orbits are checked exactly.

## 3. Exact images of the known rational orbits

The two known points are
\[
P_0=(0:1:1:11:61),\qquad
P_1=(1:0:1:61:11).
\]
Each has an eight-point orbit under the sign group \(A\simeq(\mathbb Z/2)^4\). With the three Kummer coordinates ordered by increasing \(j\ne i,j_0\), the values at \(P_0\) are all \((1,1,1)\). The values at \(P_1\), and at the two indicated sign changes of \(P_0\), are:

| Quotient | flip \(M\) at \(P_0\) | flip \(N\) at \(P_0\) | \(P_1\) |
|---|---|---|---|
| \(E_0\) | \((1,3842,3842)\) | \((-1,-3842,3842)\) | \((671,21131,117181)\) |
| \(E_1\) | \((-1,3842,-3842)\) | \((1,3842,3842)\) | \((671,117181,21131)\) |
| \(E_2\) | \((-1,3842,-3842)\) | \((-1,3842,-3842)\) | \((1,3842,3842)\) |
| \(E_3\) | \((1,1,1)\) | \((-1,1,-1)\) | \((671,122,22)\) |
| \(E_4\) | \((-1,-1,1)\) | \((1,1,1)\) | \((671,22,122)\) |

All entries are squareclasses in \(\mathbb Q^\times/\mathbb Q^{\times2}\). In particular,
\[
671=11\cdot61,\quad
3842=2\cdot17\cdot113,\quad
21131=11\cdot17\cdot113,\quad
117181=17\cdot61\cdot113.
\]
For each quotient the product of the three entries is the trivial squareclass.

Let \(H_1\) be the subgroup generated by the Kummer images of the \(A\)-orbit of \(P_0\), as in Stoll's construction. Exact \(\mathbb F_2\)-linear algebra gives
\[
\boxed{H_1=\langle\delta(\sigma_M P_0),\delta(\sigma_N P_0)\rangle
\simeq(\mathbb Z/2)^2.}
\]
The image of the \(P_0\)-orbit is exactly this four-element subgroup. The image of the \(P_1\)-orbit is exactly one distinct coset
\[
\boxed{\delta(P_1)+H_1.}
\]
Thus the two known sign-orbits account for two distinct classes in the quotient by \(H_1\); their combined Kummer image has eight elements and \(\mathbb F_2\)-rank three.

## 4. Exact local Kummer images at 7 and 19

The ten \(3\times3\) minors of \(A\) are
\[
-13831200,\ 3600,\ 3600,\ 121,\ -3721,\ 1,\ 3721,\ -121,\ 1,\ -1.
\]
None is divisible by 7 or 19, so the projective model has good reduction at both primes.

Enumerating \([a:b]\in\mathbb P^1(\mathbb F_p)\) and then the square roots \(H,M,N\) gives
\[
\#C(\mathbb F_7)=\#C(\mathbb F_{19})=16.
\]
In each case the 16 points are exactly the reductions of the two known eight-point sign-orbits. This is an exhaustive enumeration: on the chart \(a\ne0\) set \(a=1,b=t\), and separately include \(a=0,b=1\).

For the local Kummer calculation, the script uses three conics for each \(i\), omitting one conic where necessary so that the chosen tangent lines avoid every point of \(C(\mathbb F_p)\). It constructs rational tangent points with denominators prime to \(p\), checks that every tangent-line value is nonzero on all 16 points, and evaluates the normalized ratios modulo \(p\). Therefore these functions give the local Kummer map on all of \(C(\mathbb F_p)\), not merely on the known points.

At each prime the exact image has eight elements:
\[
\boxed{
|\delta_7(C(\mathbb Q_7))|=|\delta_{19}(C(\mathbb Q_{19}))|=8
}
\]
in the chosen two-coordinate-per-quotient bases. Four elements come from the \(P_0\)-orbit and form a rank-two subgroup; the other four are the distinct coset from the \(P_1\)-orbit. Good reduction and the fact that all Kummer functions are units at every residue point justify passing from the finite-field enumeration to the full local image.

These local calculations are consistent with the two known rational orbits, but do not by themselves prove that there are no other rational points: a global Kummer class can have the same local images at 7 and 19 as one of the known classes.

## 5. Reproducibility and proof boundary

Run the standard-library script:
    python3 research/scripts/11_61_kummer_maps.py

The script checks the conic equations, tangent construction, rational squareclasses, \(H_1\), both sign-orbit images, good reduction, all points over \(\mathbb F_7,\mathbb F_{19}\), and the local Kummer image sizes.

**Proved in this note:** explicit Kummer functions for the five quotient maps; the exact \(H_1\) subgroup and the \(P_1\)-orbit coset; and the exact local Kummer images at 7 and 19.

**Still unresolved:** the five quotient 2-Selmer groups; the compatible global upper bound \(H_0\); the intersection \(H'_0\); and the rational-point classification on \(C\). In particular, no conclusion that \(C(\mathbb Q)\) consists only of the two known sign-orbits is claimed.

**Next concrete task:** compute exact 2-Selmer upper bounds for the three distinct quotient elliptic curves \(E_0,E_2,E_3\), using their full rational 2-torsion and an auditable local covering calculation. Then assemble the isogeny-compatible global \(H_0\) and intersect it with local images to determine \(H'_0/H_1\).

## Literature

M. Stoll, *Diagonal genus 5 curves, elliptic curves over \(\mathbb Q(t)\), and rational diophantine quintuples*, arXiv:1711.00500, §2 (especially the construction of \(F_i\), \(Q_{ij}\), the divisors \(D_{ij}\), and the Kummer map). The method's dependency order—quotient 2-Selmer groups, local images, \(H_1\), then Prym curves—is followed here.


## 6. Product Selmer-superset sieve

The new note [FIXED_RATIO_11_61_STOLL_SELMER_SIEVE.md](FIXED_RATIO_11_61_STOLL_SELMER_SIEVE.md) and script research/scripts/11_61_stoll_selmer_sieve.py extend the local Kummer analysis to \(p=23\) and combine it with finite congruence supersets of the three distinct quotient 2-Selmer groups. The \(2^{19}\)-element product candidate set is reduced by the exact local images at \(7,19,23\) to the eight known Kummer classes. Consequently the product Kummer image of \(C(\mathbb Q)\) is now determined, although its fibers are not.
