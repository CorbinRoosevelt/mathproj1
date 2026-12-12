# Six-leg / 81-entry cross-gcd energy squareclass crosswalk

**Date:** 2026-12-11  
**Type:** cross-era scan result from the main-branch theorem registry and dependency map.  
**Status:** exact hand-derived identity from M-142, M-171, and M-175. This is a new comparison of two existing aggregates, not a new independent obstruction or a new M-number.

## 1. Pattern and question

The early matching-triangle branch gives the product of the six normalized matching legs. The later nine-triangle branch gives the product of all 81 gcds between the nine primitive triangle areas and nine primitive triangle hypotenuses. M-171 repaired the latter aggregate by adding the balanced ordinary-edge correction factor, while M-175 resolved the former against the nine-area product.

This leaves a natural cross-network question:

> **Question.** What is the rational squareclass of the six normalized matching-leg product divided by the 81-entry area–hypotenuse cross-gcd energy? At a balanced ordinary-edge prime, does the M-171 correction survive, cancel, or leave a thresholded residue?

The exact answer is
\[
\boxed{\left[\frac{\mathcal L_6}{\mathscr C}\right]
=[2ND\Omega Z\mathcal B]\quad\text{in }\mathbb Q_{>0}^*/\mathbb Q_{>0}^{*2}.}
\tag{1}
\]
At a balanced prime with \(c=v_p(v)>0\) and \(\alpha=v_p(x_E)>0\) (or cyclically), its local parity is
\[
\boxed{v_p(\mathcal L_6/\mathscr C)
\equiv \alpha+\min(2c,\alpha)
\equiv
\begin{cases}
0,&\alpha\le 2c,\\
\alpha,&\alpha>2c
\end{cases}\pmod2.}
\tag{2}
\]
Thus the balanced correction does not simply survive unchanged: together with the \(Z\)-factor it cancels below the threshold \(\alpha\le2c\), and above that threshold leaves the parity of \(\alpha\).

## 2. Definitions and input identities

Use the notation of M-139/M-171:
\[
P=uveq_Aq_Bq_C,\qquad Q=q_Aq_Bq_C,\qquad
Z=\frac{EFG}{P}=x_Ex_Fx_G,
\]
\[
\Omega=\prod_{X=A,B,C}\gcd(q_X,X/q_X),\quad
\Delta=\gcd(Q,D/Q),\quad R=\gcd(h_A,h_B,h_C).
\]
Let
\[
\mathcal L_6=\prod_{\text{six normalized matching-triangle legs}}L,
\]
\[
\Pi_A=\prod_{\text{nine primitive triangle areas}}U,\qquad
\mathscr C=\prod_{U\in\mathcal A_9}\prod_{K\in\mathcal H_9}\gcd(U,K).
\]
The M-171 balanced correction is
\[
\mathcal B=\prod_{p\in\mathcal P_{\rm bal}}
p^{12\min(c_p,\alpha_p)+3\min(2c_p,\alpha_p)},
\]
where the three disjoint balanced supports are \(p\mid(v,x_E)\), \(p\mid(u,x_F)\), and \(p\mid(e,x_G)\), with \(c_p\) the valuation in the ordinary atom and \(\alpha_p\) the valuation in its corresponding normalized face hypotenuse.

The three established inputs are:
\[
\mathscr C=D^9\Omega^9\Delta^4Z^3R^4\mathcal B
\qquad\text{(M-171),}
\tag{3}
\]
\[
\left[\frac{\mathcal L_6}{\Pi_A}\right]=[NPDZ]
\qquad\text{(M-175),}
\tag{4}
\]
and
\[
\Pi_A=2DEFG\,W^2,\qquad EFG=PZ
\qquad\text{(M-142 and M-139).}
\tag{5}
\]
Here \(N=\operatorname{sf}(ABCD/2)\), and \(W\) is the integer in M-142.

## 3. Proof of the global squareclass

From (5),
\[
[\Pi_A]=[2DEFG]=[2DPZ].
\]
Multiplying this by (4) gives
\[
[\mathcal L_6]
=[\Pi_A]\left[\frac{\mathcal L_6}{\Pi_A}\right]
=[2DPZ]\,[NPDZ]=[2N],
\tag{6}
\]
because \(P^2D^2Z^2\) is a square.

From (3), all factors except \(D^9\Omega^9Z^3\mathcal B\) are squares, so
\[
[\mathscr C]=[D\Omega Z\mathcal B].
\tag{7}
\]
Dividing (6) by (7), and using that every class has order two, proves
\[
\left[\frac{\mathcal L_6}{\mathscr C}\right]
=[2N]\,[D\Omega Z\mathcal B]
=[2ND\Omega Z\mathcal B].
\]
This is (1). No integrality of \(\mathcal L_6/\mathscr C\) is asserted.

## 4. Balanced-prime threshold law

Take \(p\mid v\) and \(p\mid x_E\), with
\[
c=v_p(v)>0,\qquad \alpha=v_p(x_E)>0.
\]
The cyclic cases are identical. M-171's local calculation gives
\[
v_p(\mathscr C)
=12\min(c,\alpha)+3\alpha+3\min(2c,\alpha).
\tag{8}
\]
M-164 gives the six normalized matching-leg valuation vector
\[
(0,0,0,0,0,2c),
\]
so
\[
v_p(\mathcal L_6)=2c.
\tag{9}
\]
Subtracting (8) from (9) and reducing modulo two yields
\[
v_p(\mathcal L_6/\mathscr C)
\equiv \alpha+\min(2c,\alpha)\pmod2,
\]
since \(2c\) and \(12\min(c,\alpha)\) are even. If \(\alpha\le2c\), this is \(2\alpha\equiv0\). If \(\alpha>2c\), it is \(\alpha+2c\equiv\alpha\). This proves (2).

The same threshold is visible in (1): a balanced prime is outside \(N,D,\Omega\), occurs in \(Z\) with exponent \(\alpha\), and occurs in \(\mathcal B\) with squareclass exponent \(\min(2c,\alpha)\). Their sum is exactly (2).

**Interpretation.** The 81-entry correction's own squareclass bit is \(\min(2c,\alpha)\bmod2\). The normalized hypotenuse product \(Z\) contributes a second bit \(\alpha\bmod2\). The six-leg / cross-energy quotient sees their sum, not either bit separately. It is therefore blind to balanced overlaps below the \(2c\) threshold and sees only the odd part of the excess exponent above that threshold.

This is a precise arithmetic pattern, but it is not an exclusion: no theorem here proves that a balanced prime with \(\alpha>2c\) occurs, or that it cannot occur, on a genuine perfect cuboid.

## 5. What this adds—and what it does not

- M-171 alone gives the 81-entry energy squareclass \([D\Omega Z\mathcal B]\).
- M-175/M-142 give the six-leg squareclass \([2N]\).
- Their quotient gives the new crosswalk (1), with the balanced threshold law (2).

This is not an independent restriction on a hypothetical cuboid: it is forced by the cited product identities. Its value is that it isolates the exact balanced-prime residue left when the early matching-leg product is compared directly with the late cross-incidence energy. In particular, it prevents the mistaken inference that the M-171 correction either always survives or always cancels.

No E1 theorem, forced-square result, perfect-cuboid construction, or nonexistence proof follows.

## 6. Literature search and boundary

The targeted search asked for a perfect-cuboid identity comparing (i) the product of the six normalized matching-triangle legs with (ii) the 81 gcds between the nine primitive triangle areas and nine primitive hypotenuses, including the balanced ordinary-edge/normalized-face-hypotenuse correction. No equivalent published identity was located in the inspected sources.

Adjacent literature inspected:
- Tim S. Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), gives modular and divisibility constraints on the seven physical lengths, including restrictions on prime divisors of the space diagonal; it does not formulate these normalized triangle networks or their cross-gcd energy. https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- John Leech, *A Remark on Rational Cuboids* (1981), studies rational-cuboid transformations and simultaneous quadratic conditions; the inspected paper does not state the six-leg/81-entry identity. https://doi.org/10.4153/CMB-1981-058-1
- René Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks* (2026), develops the master-tuple/E1 and Gaussian framework, but the targeted search did not locate this cross-network aggregate. https://arxiv.org/abs/2605.00573
- Valeriu Dragan, *Notes on a Particular Class of Perfect Cuboids* (2014), uses Euclid-generated face triangles in a restricted class; its generating pairs are not assumed coprime, so its triangles need not be primitive. https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf

The search is targeted, not exhaustive across MathSciNet, zbMATH, dissertations, or multilingual literature. The squareclass derivation itself is a short composition of existing repository theorems, not a claim of a new independent theorem or absolute bibliographic priority.

## 7. Repository disposition

Record this as a crosswalk/scan result, not a new M-number. It closes the specific comparison question between M-171 and the early six-leg product. The remaining arithmetic question is whether the thresholded balanced contribution in (2) is constrained by the global Master-Hit/E1 and shared-triangle equations; the current local results do not decide that.
