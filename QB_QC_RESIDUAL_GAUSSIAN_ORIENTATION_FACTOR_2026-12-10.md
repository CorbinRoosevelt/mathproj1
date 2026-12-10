# Residual E1 orientation versus the q_B/q_C torsion signs

**Date:** 2026-12-10  
**Claim:** M-51  
**Status:** exact local factor identities on the q_B/q_C support strata, with a precise remaining compatibility problem. This does not prove a universal side-selection rule or a perfect-cuboid obstruction.

## 1. The residual selector in the Brahmagupta factorization

Retain
\[
X=W_1W_2,\qquad Y=V_1V_2,\qquad
R=X+Y,\quad L=X-Y,\quad H=\gcd(R,L)=q_Bq_C.
\]
For an odd prime \(p\mid q_Bq_C\), put \(h=v_p(H)\). If
\[
v_p(X)=v_p(Y)=h,
\]
the normalized leading-unit ratio
\[
\lambda_p=\overline{(X/p^h)/(Y/p^h)}\in\mathbb F_p^\times
\]
is defined. If \(\lambda_p=+1\), then \(L=X-Y\) has extra p-adic cancellation; if \(\lambda_p=-1\), then \(R=X+Y\) has extra cancellation. If \(\lambda_p\notin\{\pm1\}\), neither factor has cancellation beyond the common content at this first normalized level. If \(v_p(X)\ne v_p(Y)\), there is no residual-side choice: \(v_p(R)=v_p(L)=h\).

The unresolved question is whether this \(\lambda_p\) is determined by the torsion character \(\rho_2\) or \(\rho_3\).

## 2. Exact factorization on q_B

Let \(p\mid q_B=\gcd(F,B)=\gcd(W_2,V_1)\). The standard primitive master hypotheses imply
\[
p\nmid U_1U_2V_2W_1.
\]
On a Master-Hit, \(T^2=(V_1U_2)^2+(U_1V_2)^2\), so \(T\) is also a p-adic unit and
\[
\rho_2(p)=
\overline{W_1/U_1}\,
\overline{T/(U_1V_2)}.
\]
All quotients in this section are p-adic unit ratios; when numerator and denominator have a common positive valuation, divide both by that power before reducing.

Assume the equal-valuation condition \(v_p(W_2)=v_p(V_1)=h\), which is exactly \(v_p(X)=v_p(Y)=h\) here. Define the q_B body-triangle orientation
\[
\theta_B(p)=\overline{(F/p^h)/(B/p^h)}.
\]
Using \(F=(U_1/g)W_2\), \(B=(U_2/g)V_1\), \(K=U_1U_2\), and \(C/G=U_1V_2/T\), direct cancellation gives
\[
\boxed{\lambda_p=\rho_2(p)\,\theta_B(p)\,\overline{K/T}.}
\]
This is an exact identity in \(\mathbb F_p^\times\), not a conjectural correlation.

The identity separates three pieces:
- \(\rho_2\): the signed torsion character;
- \(\theta_B\): the slope/orientation of the normalized body-diagonal Gaussian integer \((F+iB)/q_B\);
- \(K/T\): the common master/difference-triangle factor.

In particular, \(\lambda_p=\rho_2\) is **not** an automatic consequence: it would additionally require \(\theta_B(K/T)=1\), which is not among the currently proved identities.

## 3. Exact factorization on q_C

For \(p\mid q_C=\gcd(E,C)=\gcd(W_1,V_2)\), the symmetric calculation gives
\[
p\nmid U_1U_2V_1W_2,
\qquad
\rho_3(p)=
\overline{W_2/U_2}\,
\overline{T/(V_1U_2)}.
\]
If \(v_p(W_1)=v_p(V_2)=h\), define
\[
\theta_C(p)=\overline{(E/p^h)/(C/p^h)}.
\]
Then
\[
\boxed{\lambda_p=\rho_3(p)\,\theta_C(p)\,\overline{K/T}.}
\]
Again this is exact. It says that the q_C residual selector is the torsion sign times the orientation of the normalized \((E+iC)/q_C\) body-triangle Gaussian integer and the same master factor \(K/T\).

The formula is symmetric under the q_B/q_C exchange, but it does not identify \(\theta_B\) with \(\theta_C\), nor does it force either one from the torsion signs.

## 4. What the face-triangle Gaussian square actually contributes

The face Gaussian integer
\[
\alpha_e=(B+iC)/e
\]
does supply a concrete part of the q_B and q_C torsion characters.

For \(p\mid q_B\), pairwise coprimality of the six physical atoms gives \(p\nmid eAC\), while \(p\mid B\). Hence
\[
(E/A)^2\equiv1\pmod p
\quad\text{from }E^2=A^2+B^2,
\]
and
\[
(G/C)^2\equiv1\pmod p
\quad\text{from }G^2=B^2+C^2.
\]
The second sign is precisely the face-triangle orientation read from \(\alpha_e\): since \(p\nmid eC\) and \(p\mid B\), its normalized real coordinate vanishes modulo p and its hypotenuse-to-imaginary-coordinate ratio is \(G/C=\pm1\). Thus
\[
\boxed{\rho_2=(E/A)(G/C)}
\]
is the product of the \(A,B,E\) face orientation and the \(B,C,G\) face orientation.

For \(p\mid q_C\), the same argument gives
\[
(F/A)^2\equiv1,\qquad (G/B)^2\equiv1\pmod p,
\]
and
\[
\boxed{\rho_3=(F/A)(G/B).}
\]
Here \(G/B\) is read from the same face Gaussian integer \(\alpha_e\), with the roles of B and C exchanged.

So the face-triangle Gaussian square is not irrelevant: it supplies one of the two local signs in each torsion character. But it does **not yet** supply the missing equality \(\theta_B(K/T)=1\) or \(\theta_C(K/T)=1\). Those involve the q_B/q_C body-diagonal Gaussian orientations and the master difference triangle, not just the face triangle.

## 5. Six-Gaussian interpretation and the actual gluing target

The six normalized Gaussian integers are
\[
\alpha_v=(A+iB)/v,\quad \alpha_u=(A+iC)/u,\quad
\alpha_e=(B+iC)/e,
\]
\[
\alpha_{q_A}=(G+iA)/q_A,\quad
\alpha_{q_B}=(F+iB)/q_B,\quad
\alpha_{q_C}=(E+iC)/q_C.
\]
Their square norms are the six primitive Pythagorean hypotenuse quotients. M-50 proves that the three body-diagonal representations share the same unnormalized norm \(g^2D^2\), while the three face representations share the physical sides A, B, C pairwise.

M-51 identifies the *local missing factors* in the q_B/q_C residual selector:
\[
\lambda_{q_B}=\rho_2\cdot\theta_B\cdot(K/T),\qquad
\lambda_{q_C}=\rho_3\cdot\theta_C\cdot(K/T).
\]
A true compatibility theorem would have to constrain \(\theta_B,\theta_C\) using the common space diagonal D and the shared face sides B,C. The face Gaussian square already determines the face-orientation factors in \(\rho_2,\rho_3\), but the remaining body/face gluing has not been proved to force a particular \(\lambda\).

A useful equivalent geometric formulation is to compare the three body-triangle Gaussian squares after their distinct normalizations \(q_A,q_B,q_C\), and then impose the three face-triangle Gaussian squares on their shared legs. This is the six-square gluing problem; treating the three body representations as independent sums of two squares loses exactly the shared-side information needed here.

## 6. Proof boundary and next computation

- The two boxed \(\lambda\)-factorizations are algebraic identities in the residue field under the stated equal-valuation and Master-Hit hypotheses.
- The face-orientation interpretations follow from the three physical Pythagorean equations and pairwise coprimality of the six atoms.
- No theorem currently forces \(\theta_B K/T=1\), \(\theta_C K/T=1\), or any fixed relation between them.
- If \(v_p(X)\ne v_p(Y)\), the residual-side selector is absent at the first normalized level; such primes must be treated separately rather than assigned an artificial sign.
- No absolute novelty claim is made. This is a precise algebraic decomposition of the open M-48 question, not a solution of the global compatibility problem.

Next target: construct and audit the complete local orientation diagram at q_B and q_C, recording the residues of
\[
E/A,\quad F/A,\quad G/B,\quad G/C,\quad
F/B,\quad E/C,\quad K/T
\]
and the face/body Gaussian-square parameters. Then determine whether the shared-D Pythagorean parameter equations force a relation among the three remaining factors.


## M-52 local test crosslink

The proposed simplification lambda_p=rho_2 is not a consequence of the six Pythagorean equations alone: M-52 gives an exact 13-adic q_B-support solution with rho_2=1 but theta_B(K/T)=6 mod 13. The integral master-tuple/global compatibility question remains open. See `QB_LOCAL_13ADIC_ORIENTATION_COUNTERMODEL_2026-12-10.md`.


## M-53: literature composition selector is not the residual side selector

The exact Wongpradit–Sangwisut translation identifies the q_B/q_C common-content allocation between the two Gaussian representations
\[
Z_B=U_1W_2+iV_1U_2,\qquad Z_C=W_1U_2+iU_1V_2
\]
of f_1=RL. q_B primes divide both coordinates of Z_B; q_C primes divide both coordinates of Z_C, to their full common-content exponent. This is the conjugate/direct composition choice of the two Brahmagupta Gaussian factors P_++iQ_+ and P_-+iQ_-.

It does not constrain the ratio lambda_p=(X/p^h)/(Y/p^h) beyond the common-content divisibility. In particular the M-52 value lambda_13=6 is compatible with the q_B composition branch. Thus the literature tool is translated exactly, but the M-51 torsion/body/master residual factor problem remains open. See E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md.


## M-54: symmetric product-diagonal reduction

The two M-51 formulas now collapse to one physical ratio on both equal-valuation strata:
\[
\lambda_p=\overline{(EF/p^h)/(BC/p^h)}.
\]
Indeed, on q_B, multiply \(\rho_2=(E/A)(G/C)\), \(\theta_B=F/B\), and \(K/T=A/G\); on q_C, multiply \(\rho_3=(F/A)(G/B)\), \(\theta_C=E/C\), and \(K/T=A/G\). Both give EF/BC.

The six cuboid equations also imply \((EF)^2=(BC)^2+(AD)^2\). After dividing by \(p^{2h}\), this yields \(\lambda_p^2-1=\delta_p^2\pmod p\), where \(\delta_p=\overline{(AD/p^h)/(BC/p^h)}\). This is a local quadratic-residue restriction, not a side selector; M-52's value 6 mod 13 satisfies it. Full proof and scope: `E1_RESIDUAL_SELECTOR_PRODUCT_DIAGONAL_IDENTITY_2026-12-10.md`.


## M-55: Korec's three-body compatibility translated to the residual slopes

Korec 1992, Theorem 3.1, uses the even-first body triangles
\[
(x_1,y_1)=(B,F),\quad(x_2,y_2)=(C,E),\quad(x_3,y_3)=(G,A),
\]
corresponding to q_B,q_C,q_A. On the rational q-block k_i=0, his exact formulas give
\[
\theta_B=F/B=a_1/(4b_1),\quad
\theta_C=E/C=a_2/(4b_2),\quad
\theta_A=A/G=a_3/(4b_3),
\]
after removing the common p-adic valuation. For k_i=1,2, the other body slopes are the explicit formulas in KOREC_1992_THREE_BODY_TRIANGLE_E1_CROSSWALK_2026-12-10.md.

Korec Theorem 3.2 is exactly
\[
Q_1+Q_2-Q_3=0,
\quad
Q_i=
\begin{cases}
b_i^2(u^2+16v^2),&k_i=0,\\
(b_i u-a_i v)^2,&k_i=1,\\
(b_i u+a_i v)^2,&k_i=2.
\end{cases}
\]
Combining with M-54, the q_B/q_C residual selector is
\[
\lambda_p=\theta_B\theta_C.
\]
Thus on q_B, k_1=0 and theta_B is a_1/(4b_1); on q_C, k_2=0 and theta_C is a_2/(4b_2). The common quadratic relation now gives an exact equation to eliminate the remaining Korec factor coordinates against the M-51/M-54 variables. It does not yet yield a lambda-only constraint, and k_i=1,2 are not torsion signs. Full derivation and caveats are in KOREC_1992_THREE_BODY_TRIANGLE_E1_CROSSWALK_2026-12-10.md.
