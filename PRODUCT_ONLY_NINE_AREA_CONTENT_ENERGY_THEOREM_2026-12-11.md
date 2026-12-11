# M-149 — product-only content energy across the nine primitive triangle areas

**Date:** 2026-12-11  
**Status:** exact hand-proved cross-program theorem for a hypothetical primitive positive perfect cuboid in the M-146 ordered product-only/master-tuple branch. The E1-root refinement is conditional on the E1 square condition. Candidate-new relative to the inspected literature; no E1 proof or cuboid nonexistence conclusion.

## 1. Cuboid and product-only notation

Let \(A\) be the odd edge, \(B,C\) the even edges, \(E,F,G\) the face diagonals, and \(D\) the body diagonal:
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2.
\]
Use the six pairwise-coprime physical atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\quad Q=q_Aq_Bq_C,\quad T=D/Q.
\]
Put
\[
\Omega_A=\gcd(q_A,A/q_A),\qquad \Delta_A=\gcd(q_A,T),
\]
and define the three ordinary-edge area-content factors
\[
g_u=\gcd\!\left(u,\frac{AC}{u^2}\right),\qquad
g_v=\gcd\!\left(v,\frac{AB}{v^2}\right),\qquad
g_e=\gcd\!\left(e,\frac{BC}{e^2}\right).
\]
The common content of the nine primitive triangle areas is
\[
\Gamma=\frac{g_ug_vg_e}{2}
\]
(M-142).

For reference, order the nine primitive triangle areas as
\[
\mathcal A_9=(\mathcal F_{AB},\mathcal F_{AC},\mathcal F_{BC},
\mathcal B_A,\mathcal B_B,\mathcal B_C,
\mathcal M_A,\mathcal M_B,\mathcal M_C),
\]
where
\[
\begin{aligned}
\mathcal F_{AB}&=\frac{AB}{2v^2},&
\mathcal F_{AC}&=\frac{AC}{2u^2},&
\mathcal F_{BC}&=\frac{BC}{2e^2},\\
\mathcal B_A&=\frac{AG}{2q_A^2},&
\mathcal B_B&=\frac{BF}{2q_B^2},&
\mathcal B_C&=\frac{CE}{2q_C^2},\\
\mathcal M_A&=\frac{ABCD}{2(uvq_Bq_C)^2},&
\mathcal M_B&=\frac{ABCD}{2(veq_Aq_C)^2},&
\mathcal M_C&=\frac{ABCD}{2(ueq_Aq_B)^2}.
\end{aligned}
\]

In the M-146 ordered product-only normal form put
\[
x=E-B,\qquad y=F-C,\qquad z=D-G,
\]
so \(x(E+B)=y(F+C)=z(D+G)=A^2\). Assume the M-146 ordered-branch conditions that \(x,y,z\) are odd, \(x>y>z>0\), \(\gcd(x,y,z)=1\), and \(y^2\ne xz\). Let \(h_1\) be the full prime-power part of the product-only gcd supported on primes dividing exactly one of \(x,y,z\). Its coordinate factors are
\[
h_1=h_{1,x}h_{1,y}h_{1,z},
\]
\[
h_{1,x}=\gcd(h_1,v),\qquad
h_{1,y}=\gcd(h_1,u),\qquad
h_{1,z}=\gcd(h_1,z).
\]
The corrected product-only support theorem gives pairwise coprimality of these factors and the exact local identities
\[
v_p(h_1)=v_p(v)\quad(p\mid h_{1,x}),\qquad
v_p(h_1)=v_p(u)\quad(p\mid h_{1,y}).
\]
M-147 sharpens the last coordinate to
\[
h_{1,z}=\gcd(q_A,d_{++}),\qquad
d_{++}=\gcd(a+b,m+n)
\]
in the master-tuple notation.

For any positive integer \(n\mid h_1\), write
\[
n_x=\gcd(n,h_{1,x}),\quad
n_y=\gcd(n,h_{1,y}),\quad
n_z=\gcd(n,h_{1,z}).
\]
Then \(n=n_xn_yn_z\), with the three factors pairwise coprime. Define its nine-area gcd-incidence energy by
\[
\mathscr E_{\mathcal A}(n)
=\prod_{U\in\mathcal A_9}\gcd(n,U).
\]

## 2. Theorem (M-149): exact nine-area energy formula in the M-146 branch

For every hypothetical primitive positive perfect cuboid in the M-146 ordered product-only branch, and every positive divisor \(n\mid h_1\),
\[
\boxed{
\begin{aligned}
\mathscr E_{\mathcal A}(n)
={}&n_x^6n_y^6n_z^3
\gcd(n_x,g_v)^3\gcd(n_y,g_u)^3\\
&\qquad\cdot\gcd(n_z,\Omega_A)^3
\gcd(n_z,\Delta_A)^2.
\end{aligned}}
\tag{1}
\]

In particular,
\[
\boxed{
\mathscr E_{\mathcal A}(h_1)
=h_{1,x}^6h_{1,y}^6h_{1,z}^3
\gcd(h_1,\Gamma)^3
\gcd(h_{1,z},\Omega_A)^3
\gcd(h_{1,z},\Delta_A)^2.
}
\tag{2}
\]
Here
\[
\gcd(h_1,\Gamma)
=\gcd(h_{1,x},g_v)\gcd(h_{1,y},g_u);
\]
the factor \(1/2\) in \(\Gamma\) is immaterial because \(h_1\) is odd. Taking squareclasses in (2) gives the compact parity signature
\[
\boxed{
[\mathscr E_{\mathcal A}(h_1)]
=
[h_{1,z}\,\gcd(h_1,\Gamma)\,\gcd(h_{1,z},\Omega_A)]
\quad\text{in }\mathbb Q^\*/\mathbb Q^{\*2}.
}
\tag{2a}
\]
The \(\Delta_A\)-factor disappears from this squareclass because it occurs to exponent \(2\).

Formula (1) is an incidence-energy identity for the whole nine-area family. It distinguishes the ordinary-edge content carried by \(h_{1,x},h_{1,y}\) from the diagonal content carried by \(h_{1,z}\). In the diagonal term, the exponent \(3\) records the \(A\)-leading orientation and the exponent \(2\) records the body-diagonal-leading orientation.

## 3. Proof

It suffices to compare prime valuations. For a prime \(p\) and \(k=v_p(n)\),
\[
v_p(\mathscr E_{\mathcal A}(n))
=\sum_{U\in\mathcal A_9}\min\{k,v_p(U)\}.
\tag{3}
\]
Every prime dividing \(h_1\) divides exactly one of \(x,y,z\), and the product-only/master-tuple support crosswalk places these three cases on the physical atoms \(v,u,q_A\), respectively. The diagonal atom q_A has unequal endpoint valuations. On the ordinary atoms v and u, endpoint valuations are unequal for primes inside the master gcd g but can be equal for primes outside g; both cases are included below.

### 3.1. The \(x\)-only case: the ordinary \(AB\)-atom

Suppose \(p\mid h_{1,x}\). Then \(p\mid v=\gcd(A,B)\), \(p\nmid C\), and \(p\nmid D\). Write
\[
\alpha=v_p(A),\qquad \beta=v_p(B),\qquad
c=\min(\alpha,\beta),\qquad \delta=|\alpha-\beta|.
\]
The product-only valuation identity gives
\[
v_p(h_{1,x})=v_p(v)=c.
\]
If \(\alpha\ne\beta\), the nine area valuations are exactly
\[
(\delta,\alpha,\beta,\alpha,\beta,c,\delta,\delta,\alpha+\beta).
\]
Here \(v_p(E)=c\), while \(F,G,q_A,q_B,q_C,u,e\) are p-units. If \(\alpha=\beta=c\), then \(v_p(E)\ge c\); the nine valuations are
\[
(0,c,c,c,c,\ge c,0,0,2c).
\]
The sixth entry is the valuation of \(\mathcal B_C=CE/(2q_C^2)\), and only its lower bound is needed because every content exponent satisfies \(k\le c\). In either case, substituting the nine valuations into (3) gives
\[
v_p(\mathscr E_{\mathcal A}(n))
=6k+3\min(k,\delta).
\tag{5}
\]
Also
\[
v_p(g_v)=\min\!\left(c,v_p(AB/v^2)\right)
=\min(c,\delta),
\]
so (5) is exactly the p-valuation of
\[
n_x^6\gcd(n_x,g_v)^3.
\]

### 3.2. The \(y\)-only case: the ordinary \(AC\)-atom

If \(p\mid h_{1,y}\), the same argument applies with \(B,v,E\) replaced by \(C,u,F\). When the endpoint valuations differ, the nine-area vector is the corresponding permutation of the unequal case above; when they tie at c, \(v_p(F)\ge c\), and the relevant body-area entry is at least c. In either case the same capped-valuation calculation gives the formula below. If
\[
\alpha=v_p(A),\quad \gamma=v_p(C),\quad
c=\min(\alpha,\gamma),\quad\delta=|\alpha-\gamma|,
\]
then \(v_p(h_{1,y})=c\) and
\[
v_p(\mathscr E_{\mathcal A}(n))
=6k+3\min(k,\delta).
\]
Since \(v_p(g_u)=\min(c,\delta)\), this is the p-valuation of
\[
n_y^6\gcd(n_y,g_u)^3.
\]

### 3.3. The \(z\)-only case: the diagonal atom \(AD\)

Suppose \(p\mid h_{1,z}\). By M-147, \(p\mid q_A\), so the physical support is the diagonal atom \(AD\). Put
\[
a=v_p(A),\qquad d=v_p(D),\qquad
c=\min(a,d),\qquad k=v_p(n_z)\le c.
\]
The diagonal support theorem gives \(a\ne d\). The nine-area valuation vector is
\[
(a,a,0,\ a-c,0,0,\ a+d,\ a+d-2c,\ a+d-2c).
\tag{6}
\]
This follows either directly from the nine area formulas or from the diagonal-atom area profile in M-144.

If \(a>d\), then \(c=d\), and (6) gives
\[
v_p(\mathscr E_{\mathcal A}(n))
=3k+3\min(k,a-d).
\tag{7}
\]
In this orientation,
\[
v_p(\Omega_A)=\min(d,a-d),\qquad v_p(\Delta_A)=0.
\]
Because \(k\le d\), the right side of (7) is
\[
3k+3\min(k,v_p(\Omega_A)).
\]

If \(d>a\), then \(c=a\), and (6) gives
\[
v_p(\mathscr E_{\mathcal A}(n))
=3k+2\min(k,d-a).
\tag{8}
\]
In this orientation,
\[
v_p(\Omega_A)=0,\qquad v_p(\Delta_A)=\min(a,d-a),
\]
so (8) is
\[
3k+2\min(k,v_p(\Delta_A)).
\]

The two orientations are disjoint primewise: an odd prime cannot simultaneously be \(A\)-leading and \(D\)-leading. Thus their combined contribution is exactly the p-valuation of
\[
n_z^3\gcd(n_z,\Omega_A)^3\gcd(n_z,\Delta_A)^2.
\]

### 3.4. Assembly

The three supports \(h_{1,x},h_{1,y},h_{1,z}\) are pairwise coprime and exhaust \(h_1\). Equations (5), its \(AC\)-analogue, and (7)–(8) give every prime valuation in (1). This proves (1).

For \(n=h_1\), M-142 gives
\[
\Gamma=g_ug_vg_e/2.
\]
The \(x\)-only and \(y\)-only factors are supported on \(v\) and \(u\), respectively; the \(z\)-only factor is supported on \(q_A\). The six physical atoms are pairwise coprime, so
\[
\gcd(h_1,\Gamma)
=\gcd(h_{1,x},g_v)\gcd(h_{1,y},g_u).
\]
Substitution into (1) proves (2). \(\square\)

## 4. E1-root-resolved form

Assume in addition the E1 square condition. In the master tuple write
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\qquad
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
and put
\[
R_E=W_1W_2+V_1V_2,\qquad
L_E=W_1W_2-V_1V_2,\qquad H=q_Bq_C.
\]
Write
\[
R_E=H r_+^2,\qquad L_E=H r_-^2,\qquad
\gcd(r_+,r_-)=1.
\]
Let
\[
h_1^-=\gcd(h_1,r_-),\qquad
h_1^+=\gcd(h_1,r_+),\qquad
h_1^0=\frac{h_1}{h_1^-h_1^+}.
\]
M-148 gives
\[
h_1^-=\gcd(h_1,d_{++}),\qquad
h_1^+=\gcd(h_1,d_{+-}d_{-+}),
\tag{9}
\]
and proves that these factors are pairwise coprime, with no \(h_1\)-prime in \(d_{--}\). More explicitly,
\[
\begin{array}{lll}
(h_1^-)_{x}=\gcd(h_{1,x},d_{++}),&
(h_1^+)_{x}=\gcd(h_{1,x},d_{-+}),\\
(h_1^-)_{y}=\gcd(h_{1,y},d_{++}),&
(h_1^+)_{y}=\gcd(h_{1,y},d_{+-}),\\
(h_1^-)_{z}=h_{1,z},&
(h_1^+)_{z}=1,
\end{array}
\tag{10}
\]
and \(h_1^0\) is the remaining part outside the signed \(g\)-channels.

Applying (1) separately to the divisors \(h_1^-,h_1^+,h_1^0\) gives exact area-energy factors for the two coprime E1 roots and the root-invisible residual content. Since \(\mathscr E_{\mathcal A}\) is multiplicative on coprime arguments,
\[
\boxed{
\mathscr E_{\mathcal A}(h_1)
=\mathscr E_{\mathcal A}(h_1^-)
 \mathscr E_{\mathcal A}(h_1^+)
 \mathscr E_{\mathcal A}(h_1^0).
}
\tag{11}
\]
Thus the nine-area incidence energy of the product-only one-coordinate content is not merely compatible with the signed Gaussian root allocation: it splits exactly into the \(L\)-root, \(R\)-root, and root-invisible factors, and each factor has the explicit formula (1).

This is conditional on E1. It does not prove the E1 square condition or force any of the three factors in (11) to be trivial.

## 5. Why this is a distinct synthesis

The component results address different data:

- M-142 computes the gcd of all nine primitive areas, \(\Gamma\), but does not weight the nine areas against the product-only one-coordinate content.
- The corrected product-only support theorem identifies \(h_1\), its three coordinate factors, and their exact ordinary-edge/master-tuple support.
- M-147 identifies the \(z\)-only factor with the \(q_A\)-part on \(d_{++}\).
- M-148 allocates all of \(h_1\) between the two coprime E1 roots and the part outside \(g\).
- M-144 supplies the nine-area valuation profile on diagonal support.

M-149 joins these into a single divisor-level incidence-energy formula. The ordinary-edge coordinates contribute the common-area correction \(\gcd(h_1,\Gamma)^3\); the diagonal coordinate contributes two distinct residual corrections, \(\gcd(h_{1,z},\Omega_A)^3\) and \(\gcd(h_{1,z},\Delta_A)^2\). The E1 refinement then resolves this energy into the two signed roots and the root-invisible part.

The result is a necessary arithmetic invariant in the M-146 ordered product-only branch, not a contradiction. It does not eliminate a product-only support pattern, prove E1, force \(T\) to be a square, or prove perfect-cuboid nonexistence.

## 6. Literature and novelty assessment

The targeted comparison focused on the exact invariant
\[
\prod_{U\in\mathcal A_9}\gcd(n,U),\qquad n\mid h_1,
\]
the exponents \(6,6,3\), and the orientation-sensitive \(3\)-versus-\(2\) diagonal correction in (1), together with the E1-root splitting (9)–(11).

Primary material inspected:

- Peschmann, *Odd-exponent blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573, especially §§2 and 4.5–4.6. This supplies the master-tuple/E1 setup and signed Gaussian square channels, but the inspected text does not state the nine-primitive-area incidence energy of \(h_1\). https://arxiv.org/html/2605.00573
- Dragan, *Notes on a Particular Class of Perfect Cuboids* (2014). This uses Euclid-generated face/body Pythagorean triangles and discusses nonprimitive triangle parametrizations, but the inspected paper does not state (1) or the \(h_1\)-root allocation. https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf
- Plick, *A New Constraint on Perfect Cuboids*, Integers 17 (2017), for segment divisibility constraints; no matching nine-area gcd-incidence energy was located. https://math.colgate.edu/~integers/r3/r3.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), for Gaussian-integer cuboid parametrization; no matching area-energy formula was located. https://www.fq.math.ca/Scanned/32-3/colman.pdf

The exact component ingredients are prior art or established in the project; the candidate-new object is their weighted nine-area incidence energy for the one-coordinate product-only content, with the signed E1-root refinement. Targeted searches for the exact invariant and formula did not locate an equivalent statement. This is candidate-new relative to the inspected corpus, not an absolute priority claim; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

## 7. Scope and evidence

- **Hypotheses:** hypothetical primitive positive perfect cuboid in the ordered M-146 product-only branch (in particular x>y>z>0, primitive product-only coordinates, and y²≠xz); all six physical atoms and the stated nine primitive triangles are defined as above.
- **E1 overlay:** only Section 4 assumes the E1 square condition.
- **Proof:** complete hand proof by the exhaustive one-coordinate support cases \(x\)-only, \(y\)-only, and \(z\)-only, with both strict diagonal valuation orientations separated.
- **Computation:** the companion script m149_product_only_area_energy_audit.py checks the local valuation profiles and every allowed content exponent in a bounded range. It is an algebraic transcription regression, not a cuboid search or independent proof.
- **Not claimed:** E1, nonexistence, a contradiction, or absolute literature priority.

\(\square\)
