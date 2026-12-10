# Exact split-cubic reduction for the all-odd torsion-\(T\) branch

**Date:** 2026-12-09  
**Branch:** \`research/internet-update-2026-12-09\`  
**Status:** exact necessary reduction; not an exclusion theorem.

**Branch status update (2026-12-09):** the companion note
\`ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md\`
proves that the other all-odd Kummer target, \(O\), is impossible. Thus this
\(T=(N,0)\) case is the only remaining all-odd Kummer-target branch. It
is not eliminated by the present reduction.


## 1. Starting point

Assume a positive cuboid configuration
\[
N\eta_i^2=t_i(1-t_i^2),\quad 0<t_i<1,\quad
t_1t_2+t_1t_3+t_2t_3=1,
\]
and an all-odd rank-two relation whose Kummer torsion target is
\(T=(N,0)\). Put
\[
q=t_1t_2t_3,\quad A=\prod_i(1+t_i),\quad B=\prod_i(1-t_i).
\]
The corrected Kummer conditions give \([q]=[N]\), \([B]=1\).
The product of the three curve equations gives \([qAB]=[N]\), hence
\([A]=1\). Since \(A,B>0\) and \(A+B=4\), there are positive
rationals \(a,b,c\) with
\[
A=a^2,\quad B=b^2,\quad q=Nc^2,\quad a^2+b^2=4.
\]

Parameterize the positive rational circle by
\[
a=\frac{2(1-u^2)}{1+u^2},\qquad
b=\frac{4u}{1+u^2},\qquad 0<u<1.
\]
Writing \(s_1=t_1+t_2+t_3\), the identity
\(A=2+s_1+q\) gives
\[
s_1=C-q,\qquad
C:=a^2-2=\frac{2(1-6u^2+u^4)}{(1+u^2)^2}.
\]
Since \(s_1,q>0\), necessarily \(C>0\), so
\[
0<u<\sqrt2-1,\qquad 0<C<2.
\]

## 2. Exact split-cubic reduction

The \(t_i\) are the roots of
\[
f(X)=X^3-(C-q)X^2+X-q.
\]
Choose one root \(r\in\mathbb Q\cap(0,1)\). Solving \(f(r)=0\)
for \(q\) gives
\[
\boxed{\displaystyle q=\frac{r(1-Cr+r^2)}{1-r^2}.}
\]
The other two roots have sum and product
\[
\boxed{\displaystyle S=\frac{C-2r}{1-r^2},\qquad
P=\frac{1-Cr+r^2}{1-r^2}.}
\]
Their discriminant is
\[
S^2-4P=\frac{D}{(1-r^2)^2},\qquad
D:=C^2-4Cr^3+4r^4+4r^2-4.
\]
Since the denominator is a rational square, the remaining roots are
rational precisely when \(D=d^2\) for some \(d\in\mathbb Q\). They are
then
\[
t_2=\frac{S+d/(1-r^2)}{2},\qquad
t_3=\frac{S-d/(1-r^2)}{2}.
\]

Since \(S=t_2+t_3>0\), this immediately sharpens the root range to
\[
\boxed{0<r<C/2.}
\]

The positivity conditions simplify further. From the formulas above,
\[
P-1=\frac{r(2r-C)}{1-r^2}<0,\qquad
1-S+P=\frac{2-C}{1-r}>0,
\]
and \(P>0\) follows from \(C<2\), \(0<r<C/2\). Thus, once
\(0<r<C/2\), the only remaining root-splitting condition is \(D\ge0\)
(and then \(D\) must in fact be a rational square).

There is a useful factorization:
\[
D=(C-2r^3)^2-4(1-r^2)^2(1+r^2).
\]
Because \(C>2r>2r^3\), the condition \(D\ge0\) implies
\[
C\ge 2\left(r^3+(1-r^2)\sqrt{1+r^2}\right).
\]
The function
\[
h(r)=r^3+(1-r^2)\sqrt{1+r^2}
\]
has derivative
\[
h'(r)=-\frac{r(3r^2-3r\sqrt{1+r^2}+1)}{\sqrt{1+r^2}},
\]
and its unique interior minimum on \((0,1)\) occurs at
\(r=1/\sqrt3\). Its minimum is \(5\sqrt3/9\). Therefore
\[
\boxed{C\ge\frac{10\sqrt3}{9}\approx1.9245008973.}
\]
Since
\[
C(u)=\frac{2(1-6u^2+u^4)}{(1+u^2)^2}
\]
is strictly decreasing for \(0<u<\sqrt2-1\), this forces
\[
u<0.06902\ldots,\qquad\text{in particular}\qquad
\boxed{u<\frac7{100}.}
\]
The last rational bound follows by evaluating
\(C(7/100)=194124802/100982401<10\sqrt3/9\).

This is a sharper real restriction on the all-odd \(T\)-branch:
the circle parameter is not merely below \(\sqrt2-1\), but below
\(0.07\). It is still only necessary; it does not rule out rational
\(u,r\) satisfying the square conditions.
The necessary arithmetic system for this branch is therefore
\[
\begin{gathered}
0<u<7/100,\quad C=\frac{2(1-6u^2+u^4)}{(1+u^2)^2},\quad
0<r<C/2,\\
q=\frac{r(1-Cr+r^2)}{1-r^2}=Nc^2,\quad 0<q<1,\\
d^2=C^2-4Cr^3+4r^4+4r^2-4,\quad c,d\in\mathbb Q.
\end{gathered}
\]
For this range the positivity checks are automatic: (S>0) by
(r<C/2), (P>0) since (1-Cr+r^2>(1-r)^2>0),
(P<1) since (r<C/2), and
(1-S+P=(2-C)/(1-r)>0). Thus, together with (D=d^2),
the two remaining roots are indeed in ((0,1)).

This is an exact reduction of rational splitting and positivity, not
a sufficient condition for a cuboid: the individual equations
\(N\eta_i^2=t_i(1-t_i^2)\) must still be imposed.

## 3. What this does and does not accomplish

The remaining split condition is now a single explicit quartic
square condition in \(r\), with \(C\) rationally parametrized by
\(u\); simultaneously \(q/N\) must be a rational square. This is
more explicit than the original requirement that a cubic split into
three rational roots. It also gives the strict bound \(r<C/2\).

No contradiction with \(N\) being squarefree or congruent has been
derived from this system. The system is a concrete residual
Diophantine target, not an exclusion theorem, and no novelty claim
is made.

## References

- V. Asiryan, *On the Rank Condition for Perfect Cuboids*,
  arXiv:2610.10643 (2026): https://arxiv.org/abs/2610.10643
- The corrected Kummer identities and product identity are recorded in
  \`RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md\` and
  \`RANK_TWO_ALL_ODD_CONIC_OBSTRUCTION_2026-12-09.md\`.



## 4. Explicit elliptic model of the residual quartic

The residual square condition is itself a genus-one problem. For fixed
rational \(C\) in the admissible interval
\[
\frac{10\sqrt3}{9}\le C<2,
\]
consider
\[
\mathcal E_C:\quad y^2=D_C(r)
=4r^4-4Cr^3+4r^2+C^2-4.
\]
The rational point \((r,y)=(1,2-C)\) is available because
\(D_C(1)=(2-C)^2\). Put \(h=r-1\), and write
\[
a=4,\quad b=16-4C,\quad c_0=28-12C,\quad
d_0=24-12C,\quad Q_0=2-C.
\]
Then
\[
y^2=ah^4+bh^3+c_0h^2+d_0h+Q_0^2.
\]
Since \(Q_0\ne0\), the standard quartic-to-Weierstrass substitution is
\[
X=\frac{2Q_0(y+Q_0)+d_0h}{h^2},
\]
\[
Y=\frac{4Q_0^2(y+Q_0)+2Q_0(d_0h+c_0h^2)
-d_0^2h^2/(2Q_0)}{h^3}.
\]
It gives the Weierstrass equation
\[
\boxed{
Y^2+12XY+8(C-4)(C-2)Y
=X^3-4(3C+2)X^2-16(C-2)^2X
+64(C-2)^2(3C+2).
}
\]
The inverse map, on its domain of definition, is
\[
h=\frac{2Q_0(X+c_0)-d_0^2/(2Q_0)}{Y},
\qquad
y=-Q_0+\frac{h(hX-d_0)}{2Q_0},
\qquad r=1+h.
\]
In particular, this is a birational equivalence over \(\mathbb Q\) for
each rational admissible \(C\). The chosen point \((1,2-C)\) maps to
the point at infinity.

The other rational point above \(r=1\), namely \((1,C-2)\), maps
to the finite rational point
\[
\boxed{Q_C=\bigl(4(3C+2),\,-8(C+2)(C+10)\bigr).}
\]
This follows by taking the limit of the displayed quartic-to-Weierstrass
formulas along the branch \(y(1)=C-2\). Direct substitution verifies
that \(Q_C\) lies on the displayed Weierstrass model. Thus the model
comes with a visible rational point in addition to its identity. No
claim about the order or generation of \(Q_C\) is made here; its
Mordell--Weil role would need to be determined for each specialization
of \(C\).

The Weierstrass discriminant, computed from the standard
invariants
\[
b_2=a_1^2+4a_2,\quad b_4=2a_4+a_1a_3,\quad
b_6=a_3^2+4a_6,
\]
\\[
b_8=a_1^2a_6+4a_2a_6-a_1a_3a_4+a_2a_3^2-a_4^2,
\quad
\Delta=-(b_2^2b_8+8b_4^3+27b_6^2-9b_2b_4b_6),
\]
simplifies to
\[
\boxed{\Delta_C=-\frac{4096}{27}(C-2)^3(C+2)^3(27C^2-100).}
\]
**Correction:** an earlier edit incorrectly changed the coefficient to
\(-64/27\). The standard expression in the \(b_i\)-invariants has no
factor of \(1/1728\); that denominator occurs instead in
\((c_4^3-c_6^2)/1728\). The corrected discriminant is nonzero
throughout the admissible rational range: \(C\ne\pm2\), and
\(27C^2=100\) would force \(C=10/(3\sqrt3)\), which is irrational.
Thus every rational parameter \(C\) arising in this branch gives a
nonsingular elliptic curve, not a degenerate quartic.

This reformulation does not by itself settle the branch: the desired
points must map back to rational \(r\) with \(0<r<C/2\), and must also
satisfy \(q/N\in\mathbb Q^{*2}\) and the three individual curve
conditions. It does, however, replace the quartic-square test by a
specific elliptic-curve rational-point problem, making rank and
descent computations available for fixed \(C\).

The transformation is the standard quartic-to-Weierstrass formula;
see I. Connell, *Elliptic Curve Handbook*, §1.2,
https://www.math.rug.nl/~top/ian.pdf.


## 5. A normalized model and the first Mordell--Weil multiple

For arithmetic on the displayed family, put
\[
k:=2-C.
\]
The real restriction above gives
\[
0<k\le 2-\frac{10\sqrt3}{9}<\frac2{25}.
\]
Completing the square by setting
\[
W:=Y+6X+4k(k+2)
\]
puts the same elliptic curve into the simpler form
\[
\boxed{
W^2=X^3+(4+12k)X^2+(32k^2+96k)X
+16k^2(k^2-8k+36).
}
\]
The rational point coming from the second point above \(r=1\) becomes
\[
Q=\left(32-12k,\,-4(k-12)(k-4)\right).
\]
Using the ordinary chord-and-tangent law on this completed-square
model gives
\[
x(2Q)=
\frac{4(3k-16)(k^2+16k-16)}{(k-12)^2},
\]
\[
w(2Q)=
\frac{4(k-4)(k^4+84k^3-288k^2+512k-2560)}
{(k-12)^3}.
\]
Here \((x,w)\) denotes the coordinates \((X,W)\), not the original
quartic coordinates.

Applying the inverse birational map to \(2Q\) gives the particularly
simple quartic abscissa
\[
\boxed{
r(2Q)=\frac{k^2-4k-16}{8(k-2)}
=\frac{16+4k-k^2}{8(2-k)}.
}
\]
Since \(0<k<2/25<12\), comparison with 1 is exact:
\[
r(2Q)-1=\frac{k(12-k)}{8(2-k)}>0.
\]
Thus this first nonidentity multiple maps to the region \(r>1\),
whereas the cuboid branch requires \(0<r<C/2<1\). In particular,
neither the boundary point \(Q\) nor its double supplies an admissible
split-cubic root.

This is only a first orbit check, not a restriction on all of
\(E_C(\mathbb Q)\): higher multiples and points outside the subgroup
generated by \(Q\) remain to be analyzed. The calculation does,
however, give an explicit rational point and its first multiple in a
model with small polynomial coefficients in the small parameter
\(k\), which is convenient for specialization and descent
experiments. The completed-square equation and the doubling formulas
were checked by direct substitution into the curve and inverse
birational map.


## 6. Generic absence of rational 2-torsion

The completed-square model has cubic
\[
g_k(X)=X^3+(4+12k)X^2+(32k^2+96k)X
+16k^2(k^2-8k+36).
\]
As a polynomial in \(X\) over the function field \(\mathbb Q(k)\),
this cubic is irreducible. Indeed, it is monic in \(X\), and its
specialization at \(k=1\) is
\[
g_1(X)=X^3+16X^2+128X+464.
\]
Modulo 5 this becomes
\[
\overline g_1(X)=X^3+X^2+3X+4.
\]
Its values at \(X=0,1,2,3,4\) are respectively
\(4,4,2,4,1\) modulo 5, so it has no root in \(\mathbb F_5\).
A cubic over a field is irreducible exactly when it has no root;
hence \(\overline g_1\), and therefore \(g_1\) over \(\mathbb Q\),
is irreducible. If \(g_k\) factored over \(\mathbb Q(k)\), its
monicity and Gauss's lemma would give a factorization by positive
degree monic polynomials in \(\mathbb Q[k][X]\); specializing
\(k=1\) would preserve their degrees and contradict irreducibility
of \(g_1\).

Consequently the generic elliptic curve over \(\mathbb Q(k)\) has
no nonidentity rational point of order 2: such a point would have
\(W=0\), hence its \(X\)-coordinate would be a root of \(g_k\)
in \(\mathbb Q(k)\).

This is a generic-function-field statement only. It does **not**
exclude rational 2-torsion on individual rational specializations
\(k=k_0\); specialization can make an irreducible cubic reducible.
It also does not imply that the specialized Mordell--Weil rank is
zero or one. Its value is that the family has no rational 2-torsion
section over the parameter line, so a generic 2-descent cannot start
from a rational 2-torsion point.


## 7. Verification audit and generic nontorsion of the visible section

The formulas in §§4--6 were independently rechecked algebraically.
In particular:

- Substitution of the quartic-to-Weierstrass map into the quartic
  relation gives the displayed generalized Weierstrass equation.
- Completing the square with
  \(W=Y+6X+4k(k+2)\), where \(k=2-C\), gives exactly the cubic
  model in §5.
- The displayed coordinates of \(Q\) satisfy that cubic identically.
- The chord-and-tangent formulas for \(2Q\), followed by the inverse
  birational map, give the displayed formula for \(r(2Q)\).
- The cubic discriminant in the completed-square model is
  \[
  \operatorname{disc}(g_k)
  =-256k^3(k-4)^3(27k^2-108k+8).
  \]
  Since the upper endpoint of the admissible interval is
  \(k_*=2-10\sqrt3/9\), and
  \(27k^2-108k+8\) is positive for \(0<k<k_*\) and zero at
  \(k=k_*\), while \(k-4<0\), the cubic has **positive**
  discriminant for every admissible rational \(k\). It therefore has
  three distinct real roots throughout the rational admissible interval.
  Every coefficient of \(g_k(X)\) is positive for \(k>0\), so
  \(g_k(X)>0\) for \(X\ge0\); all three roots are therefore negative.
  At the endpoint it has a repeated root, but that endpoint is irrational
  and so is not a rational parameter.
- The Weierstrass discriminant is
  \[
  \Delta=-\frac{4096}{27}(C-2)^3(C+2)^3(27C^2-100),
  \]
  consistent with the nonsingularity assertion for rational
  admissible \(C\).

There is also a useful strengthening: the visible section \(Q\) is
of infinite order over the function field \(\mathbb Q(k)\).

To prove this, specialize at \(k=1\). The specialized integral model
is
\[
E_1:\quad W^2=X^3+16X^2+128X+464,
\qquad Q_1=(20,-132).
\]
Its discriminant is
\[
\Delta(E_1)=-8073216=-2^{12}\,3^3\,73,
\]
so 5 and 7 are primes of good reduction. Reducing \(Q_1\) gives
\[
Q_1\bmod5=(0,3),\qquad Q_1\bmod7=(6,1).
\]
Direct addition on the two finite-field curves gives
\[
\operatorname{ord}(Q_1\bmod5)=9,qquad
\operatorname{ord}(Q_1\bmod7)=12.
\]
For clarity, the successive nonidentity multiples are:

\[
\begin{array}{c|ccccccccc}
\mathbb F_5 & Q&2Q&3Q&4Q&5Q&6Q&7Q&8Q&9Q\\
\hline
(X,W)&(0,3)&(3,3)&(1,2)&(4,1)&(4,4)&(1,3)&(3,2)&(0,2)&O
\end{array}
\]
and
\[
\begin{array}{c|cccccccccccc}
\mathbb F_7 & Q&2Q&3Q&4Q&5Q&6Q&7Q&8Q&9Q&10Q&11Q&12Q\\
\hline
(X,W)&(6,1)&(2,1)&(4,6)&(3,2)&(0,4)&(1,0)&(0,3)&(3,5)&(4,1)&(2,6)&(6,6)&O.
\end{array}
\]
If \(Q_1\) were a rational torsion point, reduction at every good
prime would preserve its primary component of order prime to that
prime. The 3-primary component would therefore have order 9 modulo
5 and order 3 modulo 7, which is impossible: both reductions must
preserve the same rational 3-primary subgroup. Hence \(Q_1\) is
nontorsion.

If the generic section \(Q\) were torsion over \(\mathbb Q(k)\),
some fixed multiple \(nQ\) would be the identity section. Since the
model has good reduction at \(k=1\) and the section specializes to
the finite point \(Q_1\), this identity would specialize to
\(nQ_1=O\), contradicting nontorsion. Thus \(Q\) has infinite
order over \(\mathbb Q(k)\).

The specialization \(k=1\) is only a device to prove generic
nontorsion; it is outside the small real interval required by the
cuboid branch. This result does not prove that the specialized curves
for admissible rational \(k\) have positive rank, nor that their
rational points enter \(0<r<C/2\). **Update from §8:** the geometric generic rank is exactly two;
over \\(\\mathbb Q(k)\\) the rank is either one or two.


## 8. The geometric generic Mordell--Weil rank is exactly two

The completed-square family from §5 is
\[
E_k:\quad W^2=X^3+A_2(k)X^2+A_4(k)X+A_6(k),
\]
where
\[
A_2=4+12k,\quad A_4=32k^2+96k,\quad
A_6=16k^2(k^2-8k+36).
\]
Its standard invariants, computed from the short Weierstrass
coefficients, are
\[
c_4=256(3k^2-12k+1),
\]
\[
c_6=-512(27k^4-216k^3+468k^2-144k+8),
\]
\[
\Delta=-4096k^3(k-4)^3(27k^2-108k+8).
\]

We determine all singular fibers of the minimal elliptic surface over
\(\mathbb P^1_k\).

**Finite fibers.**
- At \(k=0\), \(v(\Delta)=3\) and \(c_4(0)=256\ne0\), so the
  fiber is multiplicative of type \(I_3\).
- At \(k=4\), \(v(\Delta)=3\) and \(c_4(4)=256\ne0\), again
  type \(I_3\).
- At each root of \(27k^2-108k+8\), the discriminant has a simple
  zero. The resultant of this quadratic with
  \(3k^2-12k+1\) is \(9\ne0\), so \(c_4\ne0\) there. Each such
  fiber is type \(I_1\). The two roots are distinct.

**The fiber at infinity.**
Put \(t=1/k\) and use the integral local coordinates
\(x=t^2X\), \(w=t^3W\). The local equation has coefficients
\[
a_2=t^2A_2=4t^2+12t,\quad
a_4=t^4A_4=32t^2+96t^3,
\]
\[
a_6=t^6A_6=16t^2-128t^3+576t^4.
\]
It is minimal at \(t=0\), since \(v_t(a_2)=1\). The transformed
invariants have
\[
v_t(c_4)=2,\qquad v_t(c_6)=2,\qquad
v_t(\Delta)=4.
\]
Tate's algorithm in characteristic zero gives Kodaira type \(IV\)
at infinity.

The coefficient degrees show that this is an elliptic surface with
fundamental line bundle \(\mathcal O_{\mathbb P^1}(1)\), hence
\(\chi(\mathcal O_S)=1\). Its relatively minimal smooth model is
therefore a rational elliptic surface, so its geometric Picard number
is \(\rho(S)=10\).

The reducible fibers are \(I_3,I_3,IV\). Their root lattices are
\(A_2,A_2,A_2\), with total rank 6; the two \(I_1\) fibers
contribute no root lattice. The Shioda--Tate formula now gives
\[
\boxed{
\operatorname{rank}E_k(\overline{\mathbb Q}(k))
=10-2-(2+2+2)=2.
}
\]
This is an exact **geometric** generic rank computation.

The section \(Q\) from §5 is nontorsion, as established by the
good-reduction specialization at \(k=1\). Thus it accounts for one
of these two independent geometric directions. Consequently
\[
1\le \operatorname{rank}E_k(\mathbb Q(k))\le2.
\]
The calculation does not yet decide whether the second independent
section is defined over \(\mathbb Q(k)\) or only over an algebraic
extension of the parameter field. In particular, it does not give a
rank statement for every rational specialization in the cuboid
interval. The Shioda--Tate formula used here is the standard identity
\(\rho=2+\sum_v(m_v-1)+\operatorname{rank}MW\); see the cited
elliptic-surface references.


## 9. New real-component specialization obstruction

The companion note
\`TORSION_T_BRANCH_REAL_COMPONENT_SPECIALIZATION_OBSTRUCTION_2026-12-09.md\`
proves that every rational point satisfying the admissible split-quartic
conditions \(0<r<C/2\) maps to the compact, nonidentity real component
of the auxiliary elliptic curve \(E_k\). The visible section \(Q_k\)
lies on the identity component. Consequently, any rational
specialization supporting the residual quartic point must satisfy at
least one of:
\[
E_k(\mathbb Q)[2]\ne0,\qquad
Q_k\in2E_k(\mathbb Q),\qquad
\operatorname{rank}E_k(\mathbb Q)\ge2.
\]
The companion note also proves \(Q\notin2E(\mathbb Q(k))\) by a
mod-7 obstruction after specializing at \(k=1\). This isolates the
remaining rational parameters to specializations where 2-torsion or
a half of \(Q\) appears, or the rank jumps. It does not eliminate
those specializations.


## Cross-program links (second-generation)

RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md supplies the branch coordinates; CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md fixes the total product class; TORSION_T_BRANCH_REAL_COMPONENT_SPECIALIZATION_OBSTRUCTION_2026-12-09.md and torsion_t_branch_real_component_audit.py are the real-component theorem/audit pair; RANK_TWO_ELLIPTIC_SURFACE_MW_LATTICE_2026-12-09.md records the related Mordell-Weil lattice viewpoint.
