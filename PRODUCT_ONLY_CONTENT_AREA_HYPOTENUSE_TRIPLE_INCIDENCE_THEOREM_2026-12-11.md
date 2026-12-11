# M-150 — product-only content / area / hypotenuse triple-incidence theorem

**Date:** 2026-12-11  
**Status:** exact hand-proved theorem for a hypothetical primitive positive perfect cuboid in the ordered M-146 product-only branch. Candidate-new relative to the inspected literature; no E1 or nonexistence conclusion.

## 1. Setup

Use the notation of M-144 and M-149. In particular,
\[
\mathcal A_9=(\mathcal F_{AB},\mathcal F_{AC},\mathcal F_{BC},
\mathcal B_A,\mathcal B_B,\mathcal B_C,
\mathcal M_A,\mathcal M_B,\mathcal M_C)
\]
is the ordered family of nine primitive triangle areas, and
\[
\mathcal H_9=(F_A,F_B,F_C,H_A,H_B,H_C,h_A,h_B,h_C)
\]
is the corresponding family of nine primitive hypotenuses. Recall
\[
x_E=\frac{E}{vq_C},\qquad x_F=\frac{F}{uq_B},\qquad
x_G=\frac{G}{eq_A}.
\]
Let \(h_1=h_{1,x}h_{1,y}h_{1,z}\) be the pairwise-coprime one-coordinate content from the M-146 ordered product-only branch. For \(n\mid h_1\), write
\[
n_x=\gcd(n,h_{1,x}),\qquad
n_y=\gcd(n,h_{1,y}),\qquad
n_z=\gcd(n,h_{1,z}).
\]
Finally, as in M-144, put
\[
\Omega_A=\gcd(q_A,A/q_A),\qquad
\Delta_A=\gcd(q_A,T),\qquad T=D/(q_Aq_Bq_C).
\]

Define the three-way incidence energy
\[
\mathscr J(n)=
\prod_{U\in\mathcal A_9}\prod_{K\in\mathcal H_9}
\gcd(n,U,K).
\tag{1}
\]
This is the product of the 81 gcds obtained by capping every area–hypotenuse intersection by the same divisor \(n\).

## 2. Theorem

For every hypothetical primitive positive perfect cuboid in the ordered M-146 product-only branch and every \(n\mid h_1\),
\[
\boxed{
\mathscr J(n)=
\gcd(n_x,x_E)^{18}
\gcd(n_y,x_F)^{18}
n_z^9
\gcd(n_z,\Omega_A)^9
\gcd(n_z,\Delta_A)^{11}.
}
\tag{2}
\]
In particular, the two ordinary-edge coordinates enter only through the excess normalized face-hypotenuse contents \(x_E,x_F\). The diagonal coordinate distinguishes the two strict valuation orientations by the exponents \(9\) and \(11\).

Taking squareclasses in (2) gives
\[
\boxed{
[\mathscr J(h_1)]
=
[h_{1,z}\,
\gcd(h_{1,z},\Omega_A)\,
\gcd(h_{1,z},\Delta_A)]
\quad\text{in }\mathbb Q^\*/\mathbb Q^{\*2}.
}
\tag{3}
\]
The ordinary-edge contributions disappear from the squareclass because their exponents are \(18\). Unlike the M-149 area-only squareclass, (3) retains both diagonal overlap channels.

## 3. Proof

For a prime \(p\), put \(k=v_p(n)\). By definition,
\[
v_p(\mathscr J(n))
=\sum_{U\in\mathcal A_9}\sum_{K\in\mathcal H_9}
\min\{k,v_p(U),v_p(K)\}.
\tag{4}
\]
Since \(n\mid h_1\), every such prime belongs to exactly one of the three pairwise-coprime coordinate factors \(h_{1,x},h_{1,y},h_{1,z}\). We treat these cases.

### 3.1. The \(x\)-only ordinary-edge case

Suppose \(p\mid h_{1,x}\). Then \(p\mid v=\gcd(A,B)\), \(p\nmid C\), and \(p\nmid D\). Write
\[
\alpha=v_p(A),\quad \beta=v_p(B),\quad
c=\min(\alpha,\beta),\quad k\le c.
\]
The M-149 local profile gives, if \(\alpha\ne\beta\), the area valuations
\[
(\lvert\alpha-\beta\rvert,\alpha,\beta,\alpha,\beta,c,
\lvert\alpha-\beta\rvert,\lvert\alpha-\beta\rvert,\alpha+\beta).
\tag{5}
\]
In this unequal case \(v_p(E)=c=v_p(v)\), so \(p\nmid x_E\). The other normalized face hypotenuse coordinates and all other primitive hypotenuses are \(p\)-units. Thus every summand in (4) is zero.

If \(\alpha=\beta=c\), then \(v_p(E)\ge c\). Put
\[
\rho=v_p(x_E)=v_p(E)-c\ge0.
\]
The area valuations are bounded below, entry by entry, by
\[
(0,c,c,c,c,c,0,0,2c),
\tag{6}
\]
where the sixth entry may be larger than \(c\). The only hypotenuses that can be divisible by \(p\) are
\[
F_C=q_Cx_E,\qquad h_A=x_Ex_F,\qquad h_B=x_Ex_G,
\]
and each has valuation \(\rho\); here \(x_F,x_G,q_C\) are \(p\)-units. Exactly six area entries in (6) are at least \(c\), and \(k\le c\). Each of the three nonzero hypotenuse columns therefore contributes \(6\min(k,\rho)\) to (4). Hence
\[
v_p(\mathscr J(n))=18\min(k,\rho)
=18\,v_p(\gcd(n_x,x_E)).
\tag{7}
\]
Together with the unequal case, this proves the \(x\)-factor in (2).

### 3.2. The \(y\)-only ordinary-edge case

If \(p\mid h_{1,y}\), interchange \(B,v,E,x_E\) with \(C,u,F,x_F\) in the preceding argument. If \(v_p(A)\ne v_p(C)\), all normalized hypotenuses are \(p\)-units. If \(v_p(A)=v_p(C)=c\), the only potentially nonunit hypotenuses are \(F_B=q_Bx_F,h_A=x_Ex_F,h_C=x_Fx_G\), all with valuation \(\rho=v_p(x_F)\); exactly six area entries have valuation at least \(c\). Thus
\[
v_p(\mathscr J(n))=18\min(k,\rho)
=18\,v_p(\gcd(n_y,x_F)).
\tag{8}
\]
This proves the \(y\)-factor.

### 3.3. The \(z\)-only diagonal case

Suppose \(p\mid h_{1,z}\). By M-147, \(p\mid q_A\), so the physical support is the diagonal atom \(AD\). Put
\[
a=v_p(A),\quad d=v_p(D),\quad c=\min(a,d),\quad k\le c.
\]
The diagonal support theorem gives \(a\ne d\). The M-144 area and hypotenuse valuation profiles, in the orders fixed above, are
\[
(v_p(U))_{U\in\mathcal A_9}
=(a,a,0,a-c,0,0,a+d,a+d-2c,a+d-2c),
\tag{9}
\]
\[
(v_p(K))_{K\in\mathcal H_9}
=(c,0,0,d-c,d,d,0,0,0).
\tag{10}
\]

If \(a>d\), then \(c=d\). Set \(g=a-d\). The nonzero hypotenuse valuations are the three entries \(d,d,d\) in columns \(F_A,H_B,H_C\). Among the nine area valuations, three are at least \(d\), and three equal \(g\); the other three are zero. Consequently each of those three hypotenuse columns contributes
\[
3k+3\min(k,g)
\]
to (4), and
\[
v_p(\mathscr J(n))=9k+9\min(k,g).
\tag{11}
\]
In this orientation
\[
v_p(\Omega_A)=\min(d,a-d),\qquad v_p(\Delta_A)=0.
\]
Since \(k\le d\), (11) is
\[
9k+9\min(k,v_p(\Omega_A)).
\]

If \(d>a\), then \(c=a\). Set \(g=d-a\). The four nonzero hypotenuse valuations are \(a,g,d,d\), in columns \(F_A,H_A,H_B,H_C\). For each of \(F_A,H_B,H_C\), the sum in (4) is
\[
3k+2\min(k,g),
\]
because three area entries are at least \(a\) and two equal \(g\). For \(H_A\), whose valuation is \(g\), the sum is \(5\min(k,g)\), since exactly five area entries are positive. Therefore
\[
v_p(\mathscr J(n))=9k+11\min(k,g).
\tag{12}
\]
In this orientation
\[
v_p(\Omega_A)=0,\qquad v_p(\Delta_A)=\min(a,d-a),
\]
so (12) is
\[
9k+11\min(k,v_p(\Delta_A)).
\]
Equations (11) and (12) give precisely the \(z\)-factor in (2).

The three support cases are exhaustive and pairwise disjoint. Adding their prime valuations proves (2). Taking parity of the exponents in (2) proves (3). \(\square\)

## 4. What the new invariant detects

M-149's area-only energy has diagonal exponents \(3\) and \(2\). M-150's three-way energy has diagonal exponents \(9\) and \(11\). The reason for the change is geometric incidence:

- In the \(A\)-leading case, three hypotenuse columns each meet three full-height area entries and three gap-height entries. This produces \(9k+9\min(k,g)\).
- In the \(D\)-leading case, the extra \(H_A\) column has the gap valuation itself and meets five positive area entries. That additional contribution changes the gap coefficient from \(9\) to \(11\).

The squareclass (3) therefore sees the \(\Delta_A\) channel with odd parity, whereas the area-only squareclass in M-149 loses that channel. This is a new necessary signature, not a contradiction.

## 5. Literature boundary

The targeted search asked whether a perfect-cuboid paper already studies the exact 81-term object (1), or an equivalent three-way gcd energy coupling a distinguished content divisor, primitive triangle areas, and primitive triangle hypotenuses.

The inspected sources provide adjacent ingredients, but no equivalent formula was located:

- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks* (2026), develops the master-tuple and Gaussian/E1 divisibility structure, not the nine-area/nine-hypotenuse triple-incidence energy: https://arxiv.org/abs/2605.00573
- Dragan, *Notes on a Particular Class of Perfect Cuboids* (2014), studies Euclid-generated face triangles and explicitly notes that the generating pairs need not be coprime, so the triangles need not be primitive: https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf
- Roberts, *Some constraints on the existence of a perfect cuboid* (2010), proves modular and prime-divisibility constraints on the seven physical lengths, not this incidence invariant: https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), develops a Gaussian-integer parametrization, but the inspected text does not state (1)–(3): https://www.fq.math.ca/Scanned/32-3/colman.pdf

Thus M-150 is **candidate-new relative to the inspected corpus**. This is not an absolute priority claim: no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

## 6. Dependencies and limits

- M-144 supplies the nine area/hypotenuse valuation profiles.
- M-147 identifies the \(z\)-only product-content support with the \(q_A\), \(d_{++}\) diagonal channel.
- M-149 supplies the ordered product-only branch, the \(x/y/z\) support decomposition, and the nine-area local profiles.
- M-140/M-139 supply the global nine-hypotenuse support classification.

M-150 is a hand-proved necessary identity for a hypothetical cuboid in the ordered M-146 product-only branch. It does not prove E1, eliminate the branch, force \(T\) to be a square, or prove perfect-cuboid nonexistence. The accompanying bounded script is a local arithmetic regression only, not an independent proof or a cuboid search.
