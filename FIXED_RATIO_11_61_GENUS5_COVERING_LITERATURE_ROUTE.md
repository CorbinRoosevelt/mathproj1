# 11/61: genus-five fiber-product model and literature-guided covering route


**Target-attribution correction (2026-12-17):** this note's diagonal model with coefficients \(61^2,11^2\) is the 11/61 problem, not 5/13. The original filename and the historical implementation paths containing 5_13 were misattributed. Those scripts operate on this 11/61 model. They are retained as historical files but must not be used as 5/13 evidence. The correct 5/13 covering work is in research/5_13_FULL_COVER_E0_AND_GENUS5.md.

**Status:** exact birational model, monic quartic factorizations, and normalized binary-quartic Jacobians proved; the covering/elliptic-Chabauty strategy is identified from the literature; Selmer sets, ranks over the factorization field, and rational-point determination remain open. No Magma is used.

## 1. Exact conversion to a fiber product of two quartics

Start from the exact genus-five curve
\[
C:\quad H^2=a^2+b^2,\quad
M^2=3721a^2+121b^2,\quad
N^2=121a^2+3721b^2.
\]
On the chart \(a\ne0\), put
\[
t=b/a,\quad h=H/a,\quad m=M/a,\quad n=N/a.
\]
Then \(h^2-t^2=1\). The rational parameter
\[
z=h+t
\]
is nonzero and satisfies
\[
h-t=z^{-1},\qquad
h=\frac{z+z^{-1}}2,\qquad
t=\frac{z-z^{-1}}2.
\]
Define \(Y_1=2zm\) and \(Y_2=2zn\). Direct substitution gives
\[
Y_1^2=4z^2(3721+121t^2)
=121z^4+14642z^2+121
=(z^2+121)(121z^2+1),
\]
and
\[
Y_2^2=4z^2(121+3721t^2)
=3721z^4-6958z^2+3721
=(61z^2+120z+61)(61z^2-120z+61).
\]
Thus the same smooth projective genus-five curve is birational to the fiber product
\[
Y_1^2=p_1(z)=(z^2+121)(121z^2+1),\qquad
Y_2^2=p_2(z)=(61z^2+120z+61)(61z^2-120z+61).
\tag{FP}
\]
The inverse formulas above recover \((t,h,m,n)\) from \((z,Y_1,Y_2)\), so this is birational, not merely a necessary quotient condition. The boundary point \([a:b:H:M:N]=[0:1:1:11:61]\) is the point at \(z=\infty\); the leading coefficients of \(p_1,p_2\) are \(11^2,61^2\), respectively.

The two quartics are separable and coprime. Each quadratic factor displayed in (FP) has discriminant \(-484\). A common root would have \(z^2=-121\) or \(z^2=-1/121\); substituting either value into \(p_2(z)=3721z^4-6958z^2+3721\) gives a nonzero positive rational number. Hence \(\gcd(p_1,p_2)=1\).

## 2. Monic normalization and quadratic factorization field

The covering construction in González-Jiménez is stated for monic quartics. The leading coefficients in (FP) are rational squares, so normalize without changing the original curve:
\[
\tilde p_1=p_1/121=z^4+(14642/121)z^2+1,
\]
\[
\tilde p_2=p_2/3721=z^4-(6958/3721)z^2+1,
\]
and scale the square-root coordinates by 11 and 61.

A useful non-rational pairing of the four roots gives monic factors over \(L=\mathbb Q(i)\):
\[
\tilde p_1(z)=
\left(z^2+\frac{122}{11}iz-1\right)
\left(z^2-\frac{122}{11}iz-1\right),
\]
\[
\tilde p_2(z)=
\left(z^2+\frac{22}{61}iz-1\right)
\left(z^2-\frac{22}{61}iz-1\right).
\]
Thus \([L:\mathbb Q]=2\). There are exactly three unordered pairings for each quartic. Label them A, B, C as follows:
\[
\begin{array}{c|c}
p_1\text{ pairing}&\text{two monic factors}\\
A&(z^2+121)(z^2+1/121)\\
B&(z^2-(120/11)iz+1)(z^2+(120/11)iz+1)\\
C&(z^2-(122/11)iz-1)(z^2+(122/11)iz-1)
\end{array}
\]
and
\[
\begin{array}{c|c}
p_2\text{ pairing}&\text{two monic factors}\\
A&(z^2-(120/61)z+1)(z^2+(120/61)z+1)\\
B&(z^2-(22/61)iz-1)(z^2+(22/61)iz-1)\\
C&\left(z^2-\frac{3479+1320i}{3721}\right)
\left(z^2-\frac{3479-1320i}{3721}\right)
\end{array}
\]
An exact Gaussian-rational enumeration of all nine combinations is in `research/scripts/5_13_genus5_all_root_pairings.py`. The only combination with factorization field \(\mathbb Q\) is (A,A); the other eight have field \(\mathbb Q(i)\). Four combinations have all four auxiliary Jacobians defined over \(\mathbb Q\): (A,A), (A,B), (B,B), and (C,B). The other five have at least one genuinely \(\mathbb Q(i)\)-defined Jacobian. Thus there is no reason to commit to (C,B) before comparing rank bounds.

For signs \(\epsilon,\eta\in\{+,-\}\), let
\[
H_{\epsilon\eta}:\quad
W^2=\tilde p_{1,\epsilon}(z)\tilde p_{2,\eta}(z)
\]
over \(L\), using the monic factors above. These are genus-one curves. Applying the binary-quartic invariants
\[
I=12ae-3bd+c^2,\qquad
J=72ace+9bcd-27ad^2-27b^2e-2c^3
\]
to \(az^4+bz^3+cz^2+dz+e\), with Jacobian model
\(y^2=x^3-27Ix-27J\), gives:

| Cover | \(I\) | \(J\) | Jacobian |
|---|---:|---:|---|
| \(H_{++},H_{--}\) | \(-155520000/671^2\) | \(0\) | \(y^2=x^3+(64800/671)^2x\) |
| \(H_{+-},H_{-+}\) | \(-148316144/671^2\) | \(3790110848/671^2\) | \(y^2=x^3+(4004535888/671^2)x-(102332992896/671^2)\) |

The invariants are exactly recomputed in `research/scripts/5_13_genus5_fiber_product_audit.py`.

**Normalization warning.** If instead one uses the nonmonic factors with leading coefficients 11 and 61, each product quartic is multiplied by 671. Since 671 is not a square in \(\mathbb Q(i)\), this changes the genus-one curves by a quadratic twist. The resulting integer-coefficient Jacobian table is a table for those twists, not for the monic-cover models required in the González-Jiménez construction. Entry 38 of the journal records the initial table; Entry 39 corrects it. All future rank and Selmer work must use the normalized models above.

These Jacobians are also distinct from the earlier \(E_0\) Jacobian of the Gaussian squarefree-cover intersections. Do not conflate those different auxiliary curves.

## 3. Literature method and what it actually requires

González-Jiménez, *Covering Techniques and Rational Points on Some Genus 5 Curves* (Contemporary Mathematics 649, 2015; arXiv:1311.5759), treats curves that are fiber products of two genus-one double covers. After factoring each quartic into two quadratics over a number field \(L\), it constructs a genus-17 \((\mathbb Z/2)^2\)-covering collection. Its four genus-one quotients have equations \(W^2=\tilde p_{1,\epsilon}\tilde p_{2,\eta}\). The twists that can contain rational points are controlled by the two relevant isogeny Selmer sets. Elliptic-curve Chabauty then determines points over \(L\) whose parameter \(z\) lies in \(\mathbb P^1(\mathbb Q)\), provided the Mordell-Weil rank over \(L\) is strictly less than \([L:\mathbb Q]\). Here \([L:\mathbb Q]=2\). Crucially, the condition is **per covering twist**: for each \(\delta\) in the finite covering set, it is enough to find some sign pair \(s\) for which the corresponding twist \(H_s^\delta\) has rank at most one. The same sign pair need not work for every \(\delta\), and the four untwisted Jacobians need not all have rank at most one. A finite-index subgroup or equivalent Selmer-Chabauty certificate is still required.

This is a genuine new route for the present 11/61 curve: the transformation (FP) places it in precisely the fiber-product shape of that paper, and the chosen monic quadratic pairings keep \(L=\mathbb Q(i)\). It is not yet an application of the theorem: the Selmer sets, ranks over \(\mathbb Q(i)\), and the rational-parameter points have not been computed.

Stoll, *Diagonal genus 5 curves, elliptic curves over \(\mathbb Q(t)\), and rational diophantine quintuples* (2018), gives a more general complementary route for diagonal genus-five curves. It uses the rational \((\mathbb Z/2)^4\) sign group, the five elliptic quotient factors, a rational 2-torsion kernel of dimension five, covering collections, and Prym varieties that are Weil restrictions of elliptic curves over quartic étale algebras. It proposes up to 90 auxiliary elliptic curves and elliptic Chabauty when a rank bound below four is found. Our curve satisfies the diagonal genus-five hypotheses exactly. This route is a fallback and a cross-check; the simpler \(\mathbb Q(i)\) fiber-product model (FP) should be tested first.

Bruin–Stoll's *Two-cover descent on hyperelliptic curves* supplies the general covering-collection principle: rational points lift to one of finitely many twists, and local solubility of every twist is a necessary filter. The lesson is not to confuse a surviving local twist with a global point, or a finite local sieve with a complete rational-point determination.

## 4. Research plan

1. **Completed:** exact enumeration of the ten diagonal presentations and all 90 GJ factorization-field choices. Every field has degree at most two; distribution and script are in Section 7.
2. **Completed:** the original \((a,b)\) fiber product and one additional \((H,a)\) presentation over \(\mathbb Q(\sqrt{3842})\) have explicit quartics and auxiliary Jacobians.
3. **Primary Stoll Selmer task:** compute the five quotient elliptic curves' full 2-Selmer groups; derive the explicit Kummer maps; determine \(H_0,H_1,H_0'\) using the two known rational sign-orbits and local images.
4. **Completed:** enumerate all 30 representable nonzero \(T\)-classes (15 in each Prym case) and all 90 genus-one models. Their fields are classified; 22 rational-field quartics and Jacobians are exact. **Next:** 2-isogeny descent on the 12 distinct rational Jacobians, including the 2-isogenous curves. A rational-field Chabauty candidate needs rank zero.
5. Construct and rank-bound the 60 quadratic-field models. Over a quadratic field the Chabauty condition is rank at most one; exploit descent to rational twists whenever the Jacobian descends to \(\mathbb Q\).
6. Analyze the eight biquadratic models only after the lower-degree models have been tested. Their rank bound must be at most three.
7. For each surviving Selmer image \(\xi\), find one \(T\) with a certified rank bound below \([K:\mathbb Q]\), then perform elliptic Chabauty and test which points lift to the original curve.
8. If rank upper bounds are usable but the known subgroup has smaller rank, search for missing generators or use Selmer-group Chabauty; do not silently treat a rank gap as a proof.

## 5. Anti-loop / subtask control

The previous repeated “recomputing corrected invariant and polynomial factorization” task is now closed as a workflow failure, not left running as an open mathematical task. Its stable replacement is the exact displayed derivation and the executable invariant audit above.

For future research runs:
- Every subtask must have a one-sentence target, a named input identity, and a specific possible mathematical payoff before work begins.
- A repeated calculation is not a new attempt. A retry is permitted only after identifying a changed hypothesis, a new independent derivation, a counterexample, or a precise defect in the prior calculation.
- Keep an attempt ledger: method, exact output, verification, and disposition. If two independent attempts return the same result, freeze it and move to the next mathematical question rather than rerunning it.
- No task may be described as “in progress” across sessions unless a durable partial result or explicit next operation is recorded in the repository.
- On a failed route, record the failure mode and switch methods. Do not spin on an unresolved factorization without changing the mathematical object or the proof obligation.
- For each literature method, record its hypotheses, the exact objects in this problem to which they apply, and the remaining obligations. A published method is a candidate strategy, not a template that must be followed when its rank or field conditions are poor.



## 6. A rank-two obstruction for one sign quotient in pairing (C,B)

For the (C,B) root pairing, the monic factors in Section 2 give
\[
H_{++},H_{--}:\quad
E_A:y^2=x^3+(64800/671)^2x.
\]
This curve is Q-isomorphic to \(y^2=x^3+1342^2x\), since
\[
64800/671=1342(180/671)^2.
\]
The latter curve is 2-isogenous over Q to
\[
E_{2684}:y^2=x^3-2684^2x,
\]
and, because \(2684=4\cdot671\), the substitution \(x=4X, y=8Y\) identifies \(E_{2684}\) with the congruent-number curve
\[
E_{671}:y^2=x^3-671^2x.
\]

The rank of \(E_{671}(\mathbb Q)\) is exactly one by a fully explicit 2-descent bound plus a point:
- The prime factors are 11 and 61, so the divisor group in Monsky's local-kernel description is \(G=\{1,11,61,671\}\). Applying the four local criteria in the appendix to Heath-Brown's paper at \(p=11\) and \(p=61\), the only pairs \((a,b)\in G^2\) lying in both local kernels are
\[
(a,b)=(1,1),\qquad (a,b)=(11,61).
\]
Hence the local-kernel set has size 2, so \(s(671)=1\). The 2-Selmer rank bounds the Mordell-Weil rank, giving \(r(E_{671})\le1\). In the basis \((11,1),(61,1),(1,11),(1,61)\), the combined local map has matrix
\[
M_{\rm loc}=\begin{pmatrix}
0&1&1&0\\
1&0&1&1\\
1&0&0&1\\
0&1&1&0
\end{pmatrix},
\quad \operatorname{rank}_{\mathbb F_2}M_{\rm loc}=3,
\]
which independently records the same one-dimensional kernel.
- Euclid parameters \((m,n)=(36,25)\) give the integer right triangle \((671,1800,1921)\). Scaling by 1/30 gives a rational right triangle of area 671, hence the point
\[
P=\left(\frac{24156}{25},\frac{6\cdot671^2}{125}\right)\in E_{671}(\mathbb Q).
\]
It is non-torsion: \(\#E_{671}(\mathbb F_7)=8\) and \(\#E_{671}(\mathbb F_{13})=20\), so the rational torsion order divides 4; the curve already has all four rational 2-torsion points. Hence rank is at least one.

Therefore \(\operatorname{rank}E_A(\mathbb Q)=1\). Since \(E_A\) has j-invariant 1728 and its quadratic twist by -1 is the same Q-model, the quadratic-extension rank decomposition gives
\[
\operatorname{rank}E_A(\mathbb Q(i))=2.
\]
The exact calculation is in `research/scripts/5_13_congruent_671_monsky_audit.py`; the local-kernel conditions are Monsky's appendix to Heath-Brown's full 2-descent treatment.

**Interpretation:** the two sign quotients \(H_{++},H_{--}\) cannot be used for elliptic Chabauty at the untwisted class \(\delta=1\), because their rank is 2, not less than \([\mathbb Q(i):\mathbb Q]=2\). This does **not** invalidate the (C,B) pairing. González-Jiménez's algorithm only requires that, for each Selmer twist \(\delta\), there be *some* sign pair \(s\) for which \(H_s^\delta\) has rank below two. Thus \(H_{+-},H_{-+}\), and the twists of all four sign quotients, remain to be checked. Do not infer that the whole pairing fails from the rank of one sign quotient.



## 7. The ten diagonal presentations: a wider search than the first fiber product

The González-Jiménez algorithm is not restricted to one choice of the three quadrics as the conic to parametrize. There are ten choices of two free squared coordinates, hence ten reduced matrices \(\mathcal R_C\). For each matrix there are three choices of the relevant nonzero 2-torsion point on each of the two elliptic quotients, giving 90 candidate pairs \((\mathcal R_C,j_3,j_4)\). The generic paper retains 60 choices with field degree at most two; this particular curve is more favorable.

I performed exact row reduction for all ten choices, using the coordinate order \((H,M,N,a,b)\), and computed the three squareclasses of each set of radicands
\[
-cd,\quad -c(ad-bc),\quad d(ad-bc),
\]
\[
-ef,\quad -e(af-be),\quad f(af-be).
\]
The results are in `research/scripts/5_13_ten_diagonal_models.py`. The field-degree distribution over all 90 choices is
\[
\begin{array}{c|r}
L&\text{number of choices}\\
\mathbb Q&37\\
\mathbb Q(\sqrt{3842})&27\\
\mathbb Q(i)&17\\
\mathbb Q(\sqrt{-3842})&9
\end{array}
\]
and **none** of the 90 choices has degree-four factorization field. The 3842 is squarefree: \(3842=2\cdot17\cdot113\).

This means the first fiber product (free coordinates \(a,b\), field \(\mathbb Q(i)\)) is only one of many admissible models. The next search should construct the quartics and auxiliary genus-one quotients for the ten presentations, then compare the actual Selmer twist sets and per-twist rank conditions. A model with field \(\mathbb Q(\sqrt{3842})\) or \(\mathbb Q(\sqrt{-3842})\) may outperform the initial \(\mathbb Q(i)\) model; no field should be preferred on degree alone.

**Important boundary:** the script computes reduced matrices, radicand squareclasses, and field degrees only. It does not yet construct the quartics for all ten models, compute Selmer groups, or establish any rank bound for the new fields.



### Worked candidate: free coordinates (H,a), field Q(sqrt(3842))

One of the new degree-two presentations has free coordinates \((H,a)\), pivot coordinates \((M,N,b)\), and reduced matrix
\[
\mathcal R_C=
\begin{pmatrix}
121&3600\\
3721&-3600\\
1&-1
\end{pmatrix}.
\]
Thus
\[
M^2=121H^2+3600a^2,\quad
N^2=3721H^2-3600a^2,\quad
b^2=H^2-a^2.
\]
The rational point \((H,a,M,N,b)=(1,0,11,61,1)\) lies on this model. A direct line parametrization of the first conic through this point is
\[
H(t)=3600t^2-121,\quad a(t)=-242t,\quad
M(t)=11(3600t^2+121).
\]
The identities are exact:
\[
121H(t)^2+3600a(t)^2=M(t)^2.
\]
The remaining two square coordinates give
\[
p_3(t)=
(219600t^2-14520t-7381)(219600t^2+14520t-7381),
\]
\[
p_4(t)=(50t-11)(50t+11)(72t-11)(72t+11).
\]
Their leading coefficients are squares, so divide by \(219600^2\) and \(3600^2\) to make them monic.

Choose the non-rational pairing of the roots of \(p_3\):
\[
q_{3,+}=t^2-\frac{11\sqrt{3842}}{1830}t+\frac{7381}{219600},
\quad
q_{3,-}=t^2+\frac{11\sqrt{3842}}{1830}t+\frac{7381}{219600}.
\]
For \(p_4\), choose
\[
q_{4,+}=t^2-\frac{121}{2500},\qquad
q_{4,-}=t^2-\frac{121}{5184}.
\]
The products are exactly the two normalized quartics. The field is
\(K=\mathbb Q(\sqrt{3842})\).

The four auxiliary curves \(W^2=q_{3,\epsilon}q_{4,\eta}\) have rational binary-quartic invariants despite being defined over K. There are two distinct Jacobians:
\[
E_1:\quad
y^2=x^3-\frac{25724837281}{1116300000000}x
+\frac{67623581830189}{50233500000000000},
\]
\[
E_2:\quad
y^2=x^3-\frac{25724837281}{2314759680000}x
-\frac{67623581830189}{149996427264000000}.
\]
The ++ and -+ signs give \(E_1\); the +- and -- signs give \(E_2\). They are quadratic twists of one another by -1:
\[
A_2=(-25/36)^2A_1,\qquad B_2=(-25/36)^3B_1.
\]
The cubic of \(E_1\) factors over Q as
\[
\frac{(15000x-1331)(1830000x-158389)(1830000x+320771)}
{50233500000000000},
\]
so it has full rational 2-torsion.

A further rational change of variables identifies \(E_1\) with the quadratic twist
\[
y^2=671\,u(u+1)(u+121).
\]
Indeed, the difference between the first two cubic roots is
\(D=1331/610000=671(11/6100)^2\). Thus over K,
\[
\operatorname{rank}E_1(K)
=\operatorname{rank}E_{671}(\mathbb Q)
+\operatorname{rank}E_{671\cdot3842}(\mathbb Q),
\]
where \(E_d:y^2=d\,u(u+1)(u+121)\). Similarly,
\[
\operatorname{rank}E_2(K)
=\operatorname{rank}E_{-671}(\mathbb Q)
+\operatorname{rank}E_{-671\cdot3842}(\mathbb Q).
\]
This converts the rank question to four rational full-2-torsion curves. No rank bound for these four curves has yet been proved.

Exact conic, quartic, factorization, invariant, and twist checks are in
`research/scripts/5_13_Ha_model_quartic_audit.py`.



## 8. Stoll's Prym covering collection: a more general branch

I read Stoll's 2018 treatment of diagonal genus-five curves after the González-Jiménez paper. This is not merely another implementation of the same four sign quotients. Stoll constructs the full rational 2-torsion kernel
\[
G=\ker\bigl(J\longrightarrow E_0\times\cdots\times E_4\bigr),
\qquad \dim_{\mathbb F_2}G=5,
\]
and uses every nonzero \(T\in G\) to form an étale double cover of the genus-five curve. All but one of the 31 nonzero classes can be represented as differences of the conic divisors \(D_{ij}\). There are two geometric cases, each accounting for 15 classes. The Prym is isogenous to a Weil restriction of an elliptic curve over an étale quartic algebra, generically a biquadratic field. Stoll explicitly notes that González-Jiménez's earlier algorithm treats only Case 2.

For each rational-point Selmer image \(\xi\), the method seeks some \(T\) for which the corresponding elliptic curve \(F_{T,\xi}\) over \(K\) has
\[
\operatorname{rank}F_{T,\xi}(K)<[K:\mathbb Q].
\]
In the generic biquadratic case this means rank at most 3. It then performs elliptic Chabauty on the map \(F_{T,\xi}(K)\to\mathbb P^1(K)\), whose rational points from the original cover have rational parameter. One may choose among the different representations of \(T\), and also the 2-isogenous elliptic curve, to get a friendlier field or a better Selmer rank bound. This is a genuinely broader search than fixing one GJ pairing.



### Exact enumeration of the 30 Prym classes and 90 genus-one models

I translated Stoll's divisor relations into linear algebra over \(\mathbb F_2\). Index the ten divisors \(D_{ij}\) by the edges of \(K_5\). In the even-weight subspace of \(\mathbb F_2^{10}\), differences \(D_{ij}-D_{kl}\) are represented by \(e_{ij}+e_{kl}\). The four independent relations are
\[
\sum_{j\ne i}D_{ij}=2L
\quad (i=1,2,3,4)\quad\text{relative to }i=0,
\]
i.e. the four vectors \(\operatorname{star}(i)+\operatorname{star}(0)\). The quotient has dimension five and therefore 32 classes.

An exact enumeration proves:
- exactly 30 nonzero classes are represented by a difference of two \(D_{ij}\);
- 15 classes are represented by disjoint edges (Case 1), each with one edge-pair representation; Stoll's four choices of endpoint representatives give \(15\cdot4=60\) curves;
- 15 classes are represented by adjacent edges (Case 2), each with two edge-pair representations; this gives \(15\cdot2=30\) curves;
- the sole omitted nonzero class is represented by the sum of all six edges of a \(K_4\).

Thus Stoll's 90 candidates are exactly \(60+30\), before optionally adding their 2-isogenous curves. This is a finite, fully checked enumeration, not an assumption about how many cases to search. The exact implementation is `research/scripts/5_13_stoll_prym_class_enumeration.py`.



### Exact field screen of all 90 Stoll models

The field screen is now complete. Using the two rational points as a basis of the nullspace of the squared-coordinate matrix, I computed each conic relation by 2x2 determinants and extracted the two squareclasses defining the field in Stoll's Case 1 or Case 2. The 90 models fall into only five fields:
\[
\begin{array}{c|r|r}
K&\text{models}&|\operatorname{disc}(K)|\\ \hline
\mathbb Q&22&1\\
\mathbb Q(i)&32&4\\
\mathbb Q(\sqrt{3842})&20&15368\\
\mathbb Q(\sqrt{-3842})&8&15368\\
\mathbb Q(i,\sqrt{3842})&8&944701696
\end{array}
\]
Thus 82 of the 90 models are over fields of degree at most two; only eight require the single biquadratic field. Among the 82 lower-degree models, 54 are Case 1 and 28 are Case 2. The exact field-discriminant screen is `research/scripts/5_13_stoll_field_screen.py`. The biquadratic discriminant uses the product of the three quadratic-subfield discriminants.

This is much better than the generic quartic-field situation in Stoll's paper, but the field degree is only a first filter. For the 22 rational-field models, Chabauty requires rank zero; for the 60 quadratic-field models it requires rank at most one. The eight biquadratic models require rank at most three.

### All 22 rational-field genus-one quotients constructed

For each of the 22 rational-field models (15 Case 1, 7 Case 2), I parametrized the relevant conic through one of the two known rational points, inserted the chosen \(\gamma\)-twist, and formed the resulting binary quartic. The conic parametrization is checked as a polynomial identity, and the binary-quartic invariants are computed exactly. This yields 22 rational genus-one curves and 12 distinct rational Jacobian j-invariants. Each quartic splits as two rational quadratics, so its Jacobian has a rational point of order 2.

The exact audit is `research/scripts/5_13_stoll_rational_quotients.py`. **No rank upper bound has yet been established for these 12 Jacobians.** This is the next high-value computation: exact 2-isogeny descent on the 12 rational Jacobians, including the 2-isogenous curves. For each surviving Selmer image, a rank-zero candidate is required.

### The five quotient elliptic curves for this problem

For the original diagonal model
\[
H^2=a^2+b^2,\quad
M^2=3721a^2+121b^2,\quad
N^2=121a^2+3721b^2,
\]
the five elliptic quotients obtained by omitting one coordinate are
\[
E_0=E_1:\quad y^2=x(x-435600)(x+13395600),
\]
\[
E_2:\quad y^2=x(x+3721^2)(x+121^2),
\]
\[
E_3=E_4:\quad y^2=x(x+121)(x+3721).
\]
Each has full rational 2-torsion. Up to Q-isomorphism, these are three curves:
\[
y^2=x(x-1)\left(x+\left(\frac{61}{11}\right)^2\right),
\quad
y^2=x(x+1)\left(x+\left(\frac{61}{11}\right)^2\right),
\quad
y^2=x(x+1)\left(x+\left(\frac{61}{11}\right)^4\right).
\]
The exact models, discriminants, j-invariants, and all ten nonzero 3x3 pivot minors are checked in `research/scripts/5_13_stoll_quotient_curves.py`.

There are at least two distinct rational sign-orbits already known:
\[
P_0=(a:b:H:M:N)=(0:1:1:11:61),\qquad
P_1=(1:0:1:61:11).
\]
Each has an 8-point orbit under the sign automorphism group (the zero coordinate gives a stabilizer of order two). These orbits should be used to compute the subgroup \(H_1\) of Selmer images and to test whether the known points surject onto the locally surviving set \(H_0'\).

### Why this branch is now prioritized

Stoll's construction includes both geometric cases, all relevant \(T\)-classes, multiple representations, and the 2-isogenous curves. The GJ ten-presentation search remains useful, but it only explores a restricted family of Case-2-style covers. The more general Prym route should therefore be tested before spending effort on all remaining GJ presentations.

**Next tasks:** (i) compute the full 2-Selmer groups of the three distinct quotient elliptic curves; (ii) derive the explicit Kummer maps from the five quotient maps and evaluate them on both known sign-orbits; (iii) compute the local images at a small set of good primes to determine \(H_0'\) and quotient by \(H_1\); (iv) enumerate the Case 1 and Case 2 Prym curves for the surviving \((T,\xi)\), including 2-isogenous models; (v) rank-bound them over their quartic fields and select one with rank below the field degree.

The Stoll paper's worked computations use Magma, but this project will use only its mathematical constructions and independently written exact arithmetic. No Magma is to be used.



## 9. Literature used and the methodological lessons

- E. González-Jiménez, [*Covering Techniques and Rational Points on Some Genus 5 Curves*](https://doi.org/10.1090/conm/649/13021), Contemporary Mathematics 649 (2015). Useful for the fiber-product model, the three 2-torsion factorizations of each quartic, the ten reduced presentations, and the per-twist sign-dependent Chabauty condition. Its algorithm is the focused Case-2 branch of Stoll's later method.
- M. Stoll, [*Chabauty without the Mordell-Weil group*](https://www.mathe2.uni-bayreuth.de/stoll/papers/ratpts-selmer-2016-12-07.pdf) (2017). This is a possible fallback when a rank upper bound is below the genus but known generators do not span a finite-index subgroup; its hypotheses must be checked separately.
- M. Stoll, [*Diagonal genus 5 curves, elliptic curves over Q(t), and rational diophantine quintuples*](https://www.mathe2.uni-bayreuth.de/stoll/papers/dioph5.pdf) (2018). This is now the primary strategic reference: it uses the full 5-dimensional rational 2-torsion kernel, both Prym cases, multiple representations, and 2-isogenous curves. It emphasizes computing the finite Selmer-image set before attempting all Prym rank computations.
- D. R. Heath-Brown, [*The size of Selmer groups for the congruent number problem, II*](https://ora.ox.ac.uk/objects/uuid%3Ae494535c-67cd-4022-9042-f3e3f5363f78/files/m2c3a3a5b5a27021819e9f98078a124fc), Inventiones Mathematicae 111 (1993), 171–195, with P. Monsky's appendix. The local-kernel conditions in the appendix give the exact 2-Selmer rank bound used for \(E_{671}\).

The literature is being used as a source of constructions and exact lemmas, not as a template to follow blindly. The GJ and Stoll branches will be compared by the actual Selmer-image size, field discriminants, and certified rank bounds. The local scripts are independent exact-arithmetic audits; no Magma implementation is used.

## 10. Boundary of the result

**Proved:** the birational fiber-product model (FP), the two monic quadratic factorizations over \(\mathbb Q(i)\), and the normalized binary-quartic invariants/Jacobian models in the table.

**Not proved:** that any auxiliary curve has rank at most one over \(\mathbb Q(i)\); that the covering Selmer sets are small; that the relevant twists have rational points; or that the original positive 11/61 system is impossible.

**Next concrete task (superseded by §11):** construct the five quotient maps and Kummer functions, compute the three distinct quotient-curve 2-Selmer groups, and determine \(H_0,H_1,H'_0\). Defer the remaining root-pairing and Prym rank computations until the surviving Selmer-image classes are known. No Magma.


## 11. Corrected Stoll execution order (2026-12-17)

A direct rereading of Stoll §2, especially the algorithm on pp. 7–8, establishes that the 12 rational-field Prym Jacobian ranks are **not** the next task. The algorithm first computes the five quotient elliptic 2-Selmer groups (or their Mordell–Weil groups modulo 2), assembles the isogeny-compatible upper bound \(H_0\), computes the local images and \(H'_0\), and quotients by the subgroup \(H_1\) generated by the known sign-orbit points. Only the resulting representatives \(\xi\in H'_0/H_1\) require Prym rank computations.

This order can materially shorten the proof: if the known sign-orbits exhaust \(H'_0\), the rational points on the genus-five curve are determined without any Prym rank calculation. A direct sum of the five individual 2-Selmer groups is a valid coarse upper bound for the image of the five Mordell–Weil groups in \(H\); it is not generally the exact image \(H_0\). A sharper bound is obtained from the image of the \(\hat\phi\)-Selmer group of \(J\), which Stoll notes injects into that direct sum because the \(E_j\) have full rational 2-torsion and the product \(\prod E_j[2]\) surjects onto \(J[\phi]\). Thus the naive product is a valid first upper bound, not an exact answer. For the local sieve one must retain the actual squareclass elements and their factor labels, not merely multiply five Selmer cardinalities.

The immediate task is therefore now:
1. Construct and verify the five maps \(C\to F_j\to E_j\), taking account of the repeated isomorphism classes \(E_0\simeq E_1\) and \(E_3\simeq E_4\).
2. Derive the two Kummer squareclass functions on each \(E_j\) and evaluate them on the complete sign-orbits of \(P_0,P_1\).
3. Compute exact 2-Selmer upper bounds for the three distinct quotient elliptic curves.
4. Assemble the compatible \(H_0\), determine \(H_1\), and compute local images at good primes to obtain \(H'_0\).
5. Only then rank the Prym curves required by the surviving classes, including their 2-isogenous alternatives.

The 90-model field screen and 22 rational quartics remain completed precomputations; no previous arithmetic result is withdrawn. This is a dependency-order correction, not a new rank or nonexistence claim.


## 12. Handoff and execution discipline (2026-12-17)

The authoritative run-by-run handoff and user expectations are recorded in research journal Entry 48 (with Entry 47 immediately preceding it). Read those entries before any new work. In particular, work repo-first and autonomously; do not stop after a small subtask or send routine progress reports. At the end of every run, record exact work, proof status, errors/corrections, consulted literature, and the next single task in the journal. Do not claim background work continues after a response ends.

**Immediate mathematical task:** derive and verify the five quotient maps C -> F_j -> E_j and their Kummer squareclass functions; evaluate them on both known eight-point sign-orbits; compute the three distinct quotient elliptic curves' exact 2-Selmer data; assemble the compatible global H_0, then local H'_0 and H_1. Only surviving classes in H'_0/H_1 justify Prym rank computations. The 12 rational Prym Jacobians are not the next task.

**Status boundary:** the 90-model enumeration, five-field discriminant screen, and 22 rational quartics/12 rational Jacobians are completed exact precomputations. No quotient-map Kummer image, complete quotient Selmer group, H_0/H_1/H'_0, Prym rank bound, Chabauty result, or 11/61 impossibility proof has yet been established. Exploratory rank/torsion and finite local sieves are not certificates. No Magma.



## 13. Explicit birational crosswalk with the §34 Kummer-parameter model

The genus-five curve \(\mathcal C_{\rm K}\) in §34 of FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md and the fiber product (FP) in Section 1 are birational over \(\mathbb Q\) to the same original diagonal curve
\[
H^2=a^2+b^2,\quad M^2=3721a^2+121b^2,\quad N^2=121a^2+3721b^2.
\]

Write \(A=3721\), \(d=A-u^2\). In §34 the coordinates are
\[
t_K=a/b=22u/d,\quad h_K=H/b=w/d,\quad
m_K=M/b=11(A+u^2)/d,\quad n_K=N/b=v/d.
\]
In the literature model the coordinates are \(t=b/a,\ h=H/a,\ m=M/a,\ n=N/a\), with \(z=h+t\), \(Y_1=2zm\), \(Y_2=2zn\). The exact forward map is
\[
\boxed{
z=\frac{w+A-u^2}{22u},\quad
Y_1=\frac{(w+A-u^2)(A+u^2)}{22u^2},\quad
Y_2=\frac{v(w+A-u^2)}{242u^2}.
}
\tag{13.1}
\]
The inverse map on the dense chart \(z\ne0\) is
\[
\boxed{
u=\frac{Y_1-11(z^2-1)}{2z},\quad
v=\frac{11uY_2}{z},\quad
w=\frac{11u(z^2+1)}{z}.
}
\tag{13.2}
\]

For a direct derivation, put \(d=A-u^2\). The second §34 quartic says
\[
w^2-d^2=484u^2.
\]
Thus, for \(z=(w+d)/(22u)\), its reciprocal is \(z^{-1}=(w-d)/(22u)\), and
\[
t=\frac{z-z^{-1}}2=\frac{d}{22u},\qquad
h=\frac{z+z^{-1}}2=\frac{w}{22u}.
\]
The first §34 quartic is equivalently
\[
v^2=A d^2+484\cdot121\,u^2.
\]
Consequently \(m=(A+u^2)/(2u)\) and \(n=v/(22u)\) satisfy
\[
m^2=A+121t^2,\qquad n^2=121+A t^2.
\]
Setting \(Y_1=2zm\), \(Y_2=2zn\) gives (13.1), because
\[
4z^2(A+121t^2)=(z^2+121)(121z^2+1),
\]
\[
4z^2(121+A t^2)
=(61z^2+120z+61)(61z^2-120z+61).
\]
These are exactly the two equations (FP).

Conversely, from (FP), define \(t=(z-z^{-1})/2\), \(h=(z+z^{-1})/2\), \(m=Y_1/(2z)\), \(n=Y_2/(2z)\), and \(u=m-11t\). The two equations (FP) give \(m^2=A+121t^2\), \(n^2=121+A t^2\). Hence
\[
u(m+11t)=A,\quad t=\frac{A-u^2}{22u},\quad
v=22un,\quad w=22uh.
\]
These are precisely the inverse §34 coordinates and recover its two quartics. Thus (13.1) and (13.2) are inverse on dense open charts. The smooth projective genus-five models are \(\mathbb Q\)-isomorphic, and so are their Jacobians; no finite-index ambiguity or isogeny-kernel calculation is needed to transfer results between these two models.

**Positive-region correspondence.** If \(0<u<61\), \(v,w>0\), then \(d>0\), \(w>d\), and (13.1) gives \(z>1\), \(Y_1,Y_2>0\). Conversely, if \(z>1\), \(Y_1,Y_2>0\), then \(m,t>0\), \(u=m-11t>0\) because \(m^2-121t^2=A>0\), and \(t=(A-u^2)/(22u)>0\) forces \(u<61\); (13.2) gives \(v,w>0\). Therefore the positive real regions used in the two notes correspond exactly.

The exact coefficient identities for both §34 quotient maps, the \(E_L\)-to-\(E_{MN}\) change, the branch loci, and the displayed crosswalk constants are checked by scripts/11_61_dh_eh_kummer_map_check.py. The checker is an arithmetic regression audit, not a rational-point computation.

**Strategic consequence:** the earlier instruction to discover a Stoll/GJ crosswalk is superseded. The next task is to execute the Stoll dependency order already set out in Section 11: construct the five quotient maps and Kummer functions, evaluate the known sign-orbit points, assemble the compatible \(H_0\), determine \(H_1\) and \(H'_0\), and rank only Prym twists that survive.

## 14. Identification of the §34 genus-one factors among Stoll's five quotients

The §34 genus-one factors match two of Stoll's five quotient Jacobians by rational translations.

1. **Omitting H.** The quotient is \(D_H\), with Jacobian \(E_H\). Stoll's \(E_2\) is
\[
E_2:\quad Y^2=X(X+3721^2)(X+121^2).
\]
The translation \(x=X+121^2=X+14641,\ y=Y\) gives
\[
y^2=x(x-14641)(x+3721^2-121^2)
=x(x-14641)(x+13831200)=E_H.
\]
Thus \(E_H\cong_{\mathbb Q}E_2\).

2. **Omitting N.** The quotient is the second quartic \(D_L\), with Jacobian \(E_L\) and then \(E_{MN}\). Stoll's \(E_3=E_4\) model is
\[
E_3:\quad Y^2=X(X+121)(X+3721).
\]
The translation \(z=X+121,\ y=Y\) gives \(y^2=z(z-121)(z+3600)=E_{MN}\). Hence \(E_{MN}\cong_{\mathbb Q}E_3=E_4\).

3. **Omitting M.** The symmetry \(a\leftrightarrow b,\ M\leftrightarrow N\) preserves the original diagonal curve and carries the N-quotient to the M-quotient. Its Jacobian is also \(E_3=E_4\).

4. **Omitting a or b.** The two quotients are interchanged by the same symmetry and have one common Jacobian class, Stoll's \(E_0=E_1\). For example, omitting b and substituting \(b^2=H^2-a^2\) gives the intersection of quadrics
\[
M^2=121H^2+3600a^2,\qquad
N^2=3721H^2-3600a^2.
\]
The determinant of its pencil of quadrics is
\[
D(\lambda)=3600\lambda(1-\lambda)(121+3721\lambda),
\]
with branch parameters \(0,1,-121/3721,\infty\). The exact change \(x=-3721\lambda,\ y'=(3721/60)y\) gives \(y'^2=x(x-121)(x+3721)\); then \(X=3600x,\ Y=216000y'\) gives
\[
E_0:\quad Y^2=X(X-435600)(X+13395600).
\]
The a-omitted quotient is its symmetric mate.

Thus the five coordinate-sign quotients account for the three Jacobian isomorphism classes:
\[
(E_H,E_{MN},E_{MN},E_0,E_0)
\cong_{\mathbb Q}(E_2,E_3,E_4,E_0,E_1),
\]
up to coordinate ordering. This identifies the quotient factors, but the a/b quotient-to-Weierstrass maps and their Kummer functions still need to be written explicitly.

## 15. Full 2-descent Kummer functions for the H and N quotient factors

The two explicit genus-one quotients have full three-coordinate 2-descent Kummer functions, with one squareclass relation among the three coordinates.

### H-omitted quotient \(E_H\cong E_2\)

On the positive chart of §31 put
\[
D=M-11b,\qquad Q=1331M+226981N+13831200b.
\]
The elliptic coordinate is \(x_H=11Q/D\), and the three roots of \(E_H\) are \(0,14641,-13831200\). Direct numerator expansion gives
\[
x_H-14641=\frac{11\cdot61^3(N+61b)}{D},\qquad
x_H+13831200=\frac{61^3(61M+11N)}{D}.
\]
Therefore the full Kummer triple is
\[
\boxed{
\delta_H(P)=
\left(
[11DQ],\
[11\cdot61^3D(N+61b)],\
[61^3D(61M+11N)]
\right).
}
\]
The product of the three classes is trivial because the point lies on \(E_H\).

### N-omitted quotient \(E_{MN}\cong E_3\)

Use the §34 coordinates
\[
u=(M-11b)/a,\qquad w=H(3721-u^2)/b.
\]
The map to \(E_{MN}\) is obtained from \(X=(w+3721)/u^2\), \(x_N=(7442X-6958)/4\), giving
\[
x_N=\frac{3721(w+3721)-3479u^2}{2u^2},
\]
\[
x_N-121=\frac{3721(w+3721-u^2)}{2u^2},\qquad
x_N+3600=\frac{3721(w+3721+u^2)}{2u^2}.
\]
Since \(3721=61^2\), the Kummer triple is
\[
\boxed{
\delta_N(P)=
\left(
[2(3721(w+3721)-3479u^2)],\
[2(w+3721-u^2)],\
[2(w+3721+u^2)]
\right).
}
\]
The M-omitted quotient has the same formula after the symmetry \(a\leftrightarrow b,\ M\leftrightarrow N\).

The exact coefficient expansions for \(\delta_H\), and the constants in \(\delta_N\), are included in scripts/11_61_dh_eh_kummer_map_check.py. Exceptional boundary points must be handled separately when evaluating complete projective sign-orbits.

## 16. Explicit E0 quotient map and Kummer triple for the b-omitted factor

The b-omitted quotient is the genus-one intersection
\[
M^2=121H^2+3600a^2,\qquad N^2=3721H^2-3600a^2.
\]
Parametrize the first conic by
\[
H=3600t^2-121,\quad a=-242t,\quad M=11(3600t^2+121).
\]
Then
\[
N^2=219600^2t^4-3452565600t^2+7381^2,\qquad
t=-\frac{11a}{M-11H}.
\]
Choose the rational point \(t=0,N=-7381\). Put
\[
X=\frac{N+7381}{t^2},\qquad Y=t(X^2-219600^2).
\]
Substitution into the quartic gives
\[
Y^2=(X^2-219600^2)(14762X-3452565600).
\]
The exact affine change
\[
x_0=\frac{61}{2}(X-219600),\qquad y_0=\frac{61}{44}Y
\]
gives
\[
E_0:\quad y_0^2=x_0(x_0-435600)(x_0+13395600).
\]
This is the b-omitted quotient map to the Stoll \(E_0\) model. The formulas are on the dense chart \(t\ne0\); the point \(t=0,N=-7381\) has the finite limit \(X=14266800/61\) and maps to \((435600,0)\), while \(t=0,N=+7381\) maps to the point at infinity. The map extends to the smooth projective genus-one curve.

The three rational 2-torsion roots give
\[
x_0=\frac{61(N+7381)-13395600t^2}{2t^2},
\]
\[
x_0-435600=\frac{61(N+7381)-14266800t^2}{2t^2},
\]
\[
x_0+13395600=\frac{61(N+7381)+13395600t^2}{2t^2}.
\]
Thus the full Kummer triple is
\[
\boxed{
\delta_b(P)=
\left(
[2(61(N+7381)-13395600t^2)],\
[2(61(N+7381)-14266800t^2)],\
[2(61(N+7381)+13395600t^2)]
\right).
}
\]
The a-omitted quotient follows by \(a\leftrightarrow b,\ M\leftrightarrow N\): set \(t_a=-11b/(N-11H)\) and replace the quartic coordinate \(N\) by \(M\) in the displayed triple.

The exact constants underlying this map and its Kummer functions are added to scripts/11_61_dh_eh_kummer_map_check.py. The map has exceptional charts at \(t=0\) and at the chosen conic point at infinity; these must be treated by projective limits when evaluating the known sign-orbits. Do not substitute a formal \(0/0\) into the Kummer triple.

**Result:** all five quotient Jacobian classes and their generic rational quotient maps are now identified: H and N directly, M by symmetry, b by the quartic-to-\(E_0\) map above, and a by symmetry. The next task is the complete sign-orbit evaluation, including exceptional points, then the compatible Stoll images \(H_0,H_1,H'_0\).


**Regression status (2026-12-20 UTC):** the exact Python checker including the E0 scaling constants and H/N/E0 Kummer coefficient assertions passed in workflow run [50576668083](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50576668083), on script commit 5a700b36f07dd74cda9daebbeb015230b91ee438. This certifies the encoded algebraic identities and constants only; it does not certify sign-orbit evaluations, any Selmer group, a Prym rank, or nonexistence.


## 17. Complete known sign-orbit Kummer images and the subgroup they generate

The five quotient maps have now been evaluated on every point of the two known projective sign-orbits. The exact standard-library audit is scripts/11_61_stoll_sign_orbit_kummer.py; it checks all displayed rational points on their quotient elliptic curves, uses the correct 2-torsion Kummer convention, and treats every exceptional chart by its projective limit.

### Quotient coordinates used

Use factor order (E_a,E_b,E_H,E_M,E_N), where the subscript indicates the omitted coordinate. The Weierstrass root order for the two E0-class factors is
\[
(0,435600,-13395600),
\]
for E_H≅E_2 it is
\[
(0,14641,-13831200),
\]
and for E_M,E_N≅E_3,E_4 it is
\[
(0,121,-3600).
\]

For the H-omitted quotient, put
\[
D_H=M-11b,\quad Q=1331M+226981N+13831200b,\quad x_H=11Q/D_H.
\]
Its Kummer triple is the one in §15.

For the N-omitted quotient, put D_N=M-11b. The generic formula in §15 simplifies, using the original diagonal equations, to
\[
x_N=\frac{40931H+121M+39600b}{D_N},
\]
\[
x_N-121=\frac{40931(H+b)}{D_N},\qquad
x_N+3600=\frac{40931H+3721M}{D_N}.
\]
This simplified form is useful at b=0, where the unsimplified u,w expressions have apparent 0/0. The M-omitted map is obtained by a↔b, M↔N.

For the b-omitted quotient, set D_b=M-11H, t=-11a/D_b, and normalize the quartic coordinate as N_*=2662N/D_b. Then
\[
x_b=\frac{61}{2}\left(\frac{N_*+7381}{t^2}-219600\right).
\]
Writing
\[
B=61(2662ND_b+7381D_b^2),
\]
the full Kummer triple is
\[
\left(
[2(B-13395600\cdot121a^2)],
[2(B-14266800\cdot121a^2)],
[2(B+13395600\cdot121a^2)]
\right).
\]
The a-omitted map is the symmetric image under a↔b, M↔N.

### Exceptional charts

The projective sign-orbits are
\[
P_0=(0:1:\epsilon_H:11\epsilon_M:61\epsilon_N),\qquad
P_1=(1:0:\epsilon_H:61\epsilon_M:11\epsilon_N),
\]
with each sign independently ±1. There are eight points in each orbit after fixing the nonzero coordinate to +1.

The generic formulas have genuine exceptional charts:
- On E_H, at P_0 with M=11b,N=61b, the image is O; with M=11b,N=-61b, expansion in a gives x_H→0. The cases M=-11b give the roots -13831200 or 14641.
- On E_N, at P_0 with M=11b,H=b, the image is O; with M=11b,H=-b, expansion in a gives x_N→0. The cases M=-11b give the roots -3600 or 121.
- On E_b, a=0 gives t=0 or t=infinity. The two t=0 limits are x_b=435600 and O; the two t=infinity limits are x_b=0 and -13395600.
- The exceptional E_a and E_M charts are the exact symmetric cases.

At a nonidentity 2-torsion point T_i=(e_i,0), the Kummer triple is evaluated by
\[
\delta_j(T_i)=[e_i-e_j]\quad(j\ne i),\qquad
\delta_i(T_i)=[(e_i-e_j)(e_i-e_k)].
\]
At O, the triple is (1,1,1). No zero is inserted as a squareclass.

### Computed known-point subgroup

The first version of the table used the auxiliary origins of the explicit quotient-to-Weierstrass maps. Stoll's construction instead identifies each genus-one quotient F_j with E_j by sending the image of the basepoint P_0=(0:1:1:11:61) to O. Therefore each factor must be translated by its P_0 Kummer class. In squareclass coordinates this is multiplication by the raw P_0 triple, since the Kummer map is a homomorphism on E_j(Q)/2E_j(Q). The checker now performs this normalization and asserts that the P_0 image is the identity in all five factors.

The raw auxiliary-origin Kummer value at P_0 is
\[
\begin{aligned}
E_a &: (-671,-21131,117181),\\
E_b &: (-1,-1,1),\\
E_H &: (1,1,1),\\
E_M &: (22,671,122),\\
E_N &: (1,1,1).
\end{aligned}
\]
After basepoint normalization, the P_0-orbit subgroup has F_2-dimension 2 and order 4. The P_1 orbit is a single coset of that subgroup; adjoining P_1 gives the full known-point subgroup
\[
\boxed{\dim_{\mathbb F_2}H_{1,\mathrm{known}}=3,\qquad
|H_{1,\mathrm{known}}|=8.}
\]
There are eight distinct combined images among the 16 points. The prime squareclass basis is
\[
(-1,2,3,5,11,17,61,113).
\]
A deterministic independent generating set is P_0:(+,+,-), P_0:(+,-,+), and P_1:(+,+,+), with sign order (epsilon_H,epsilon_M,epsilon_N). The script prints the complete basepoint-normalized five-factor tuples and all 16 rows.

**Proof boundary:** H_{1,known} is only the subgroup generated by the two known sign-orbits, after the required Stoll basepoint normalization. It is not H_0 or H'_0. The next task remains the construction of the compatible upper bound H_0 from the three distinct quotient elliptic 2-Selmer groups, followed by local-image computation. Do not begin Prym rank computations until H'_0/H_{1,known} is known.


**CI verification:** the complete sign-orbit audit and the preceding local/model audits passed in [workflow run 50577359778](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50577359778), on commit 64554be8587662f9a48ec6ca4d050dad74bd1ad7. The passing job explicitly includes the new five-factor sign-orbit Kummer step. This certifies the exact table and F2 subgroup computation, not H0 or H0'.


**Basepoint-normalized CI verification:** the corrected script passed the full 11/61 workflow in [run 50577556820](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50577556820), on commit 78f255bb068fea9960bf7bcdab537f786753b8b7. The job explicitly ran the five-factor sign-orbit step successfully. This validates the corrected order-8 H_{1,known} computation and its encoded exceptional limits; it does not compute H_0 or H'_0.


## 18. Stoll H0 upper bound and five-prime local sieve

This is the first complete finite-prime computation of the Stoll upper-bound set for the 11/61 genus-five curve. It follows Stoll, *Diagonal genus 5 curves, elliptic curves over Q(t), and rational diophantine quintuples*, §2, especially pp. 4–5: the direct sum of the five quotient 2-Selmer groups gives a valid upper bound \(H_0\); local images define \(H'_0\); and \(H'_0\) is a union of cosets of the subgroup \(H_1\) generated by the \(A\)-orbit of \(P_0\).

### The coarse global upper bound

The five quotient factors, in order \((E_a,E_b,E_H,E_M,E_N)\), are
\[
E_0,\ E_0,\ E_H,\ E_3,\ E_3.
\]
The two repeated isomorphism classes remain separate factors in the product.

The E0 quotient curve is \(E_{ab}:y^2=x(x-121)(x+3721)\), Q-isomorphic to the E0 model by \(x_0=3600x,\ y_0=216000y\). Its two 2-isogeny Selmer groups are exactly
\[
\alpha(E_0)=\{1,-1,671,-671\},\qquad
\alpha'(E'_0)=\{1,34,113,3842\}.
\]
Every surviving quartic class is represented by an explicit rational point. The 2-isogeny rank formula gives \(r(E_0)=2\). A full Kummer basis is
\[
(-1,-1,1),\ (1,3842,3842),\
(-671,-22,122),\ (1,34,34),
\]
so \(|E_0(\mathbb Q)/2E_0(\mathbb Q)|=16\).

The E3 quotient curve is \(E_{MN}:y^2=x(x-121)(x+3600)\). Its exact isogeny Selmer groups are
\[
\alpha(E_3)=\{1,-1,5,-5,22,-22,110,-110\},\qquad
\alpha'(E'_3)=\{1\}.
\]
Every survivor is represented by an explicit rational point, and the rank formula gives \(r(E_3)=1\). A full Kummer basis is
\[
(22,671,122),\ (-22,-671,122),\ (5,1,5),
\]
so \(|E_3(\mathbb Q)/2E_3(\mathbb Q)|=8\).

For \(E_H\), the first-isogeny Selmer group has 32 classes and the dual-isogeny Selmer group has one. The exact full-2-descent covering model has coordinates \((d_1,d_2,d_3)\), with \(d_1d_2d_3\) square. The support restrictions and the exact \(d_1\) first-isogeny Selmer set leave 128 candidates. Necessary projective solubility modulo 8 at 2 and modulo \(p^2\) at every odd bad prime \(p\in\{3,5,11,17,61,113\}\) leave the following 32 triples:
\[
\begin{aligned}
&(1,1,1),(3842,1,3842),(5,1,5),(19210,1,19210),\\
&(21131,671,117181),(12430,671,68930),(-113,-1,113),\\
&(-110,-671,610),(22,671,122),(34,1,34),\\
&(935,671,5185),(170,1,170),(565,1,565),\\
&(2486,671,13786),(105655,671,585905),(187,671,1037),\\
&(-187,-671,1037),(-105655,-671,585905),\\
&(-2486,-671,13786),(-565,-1,565),(-170,-1,170),\\
&(-935,-671,5185),(-34,-1,34),(-22,-671,122),\\
&(110,671,610),(113,1,113),(-12430,-671,68930),\\
&(-21131,-671,117181),(-19210,-1,19210),(-1,-1,1),\\
&(-5,-1,5),(-3842,-1,3842).
\end{aligned}
\]
These 32 triples form a subgroup and are a certified superset for \(\mathrm{Sel}_2(E_H)\); singular survivors are retained, so no local solubility is presumed beyond the tested necessary conditions.

Consequently a valid coarse product upper bound is
\[
H_0^{\rm coarse}\subseteq
(E_0/2)^2\times H_E\times(E_3/2)^2,
\qquad |H_0^{\rm coarse}|=16^2\cdot32\cdot8^2=2^{19}=524288.
\]
This is deliberately the coarse direct-sum upper bound permitted by Stoll; no claim is made that it equals the exact \(\hat\phi\)-Selmer image.

### Good-prime local images

The genus-five curve has good reduction at \(13,19,23,29,31\). The branch quartics \(f_1,f_2\) have discriminants and resultant with prime support contained in \(\{2,3,5,11,17,61,113\}\), so these five primes are good.

All points of \(C(\mathbb F_p)\) are enumerated by the two projective charts:
- if \(a\ne0\), set \(a=1\), \(t=b^2\), and choose square roots of \(t,1+t,3721+121t,121+3721t\);
- if \(a=0\), set \(b=1\) and choose square roots of \(1,121,3721\).

The five quotient Kummer maps are evaluated at every point. The generic rational functions are those in §§15–17; the \(a=0\) and \(b=0\) boundary charts use the exact projective limits recorded there. Each factor is translated by its raw \(P_0\) Kummer class, so \(\pi_j(P_0)=O\). Since the curve has good reduction, these finite-field images are exactly the reductions of the corresponding local images.

The exact audit scripts/11_61_stoll_H0_local_sieve.py gives:

| Prime | \(\#C(\mathbb F_p)\) | Local image size | Surviving elements of \(H_0^{\rm coarse}\) |
|---:|---:|---:|---:|
| 13 | 24 | 6 | 3,072 |
| 19 | 16 | 8 | 32 |
| 23 | 32 | 12 | 16 |
| 29 | 24 | 4 | 16 |
| 31 | 48 | 16 | 8 |

After all five local conditions, the surviving eight elements are exactly the basepoint-normalized images of the two known sign-orbits \(P_0\) and \(P_1\).

Let \(H_1\) be Stoll's subgroup generated by the \(A\)-orbit of \(P_0\). Its order is 4. The \(P_1\)-orbit is one additional coset, and the union of the two known orbits has order 8. Thus the finite-prime upper bound \(H'_{0,\{13,19,23,29,31\}}\) equals this union. Since every global rational point satisfies these five local conditions, and the known points lie in every local image, the full Stoll set \(H'_0\) is exactly this union of two cosets:
\[
\boxed{|H'_0/H_1|=2.}
\]

### What this does and does not prove

The local sieve has exhausted the possible Kummer cosets. It has **not** yet proved that each coset contains only its known \(A\)-orbit. Distinct rational points can still have the same Kummer image. Stoll's next step is to construct the double covers \(D_{T,\xi}\to C\) for nonzero \(T\in J[\phi]\) and representatives \(\xi\) of the two surviving cosets, then use their Prym varieties (or a sharper alternative) to rule out further rational points.

The immediate strategy is therefore:
1. reduce the 31 nonzero \(T\)'s under the \(A\)-symmetry and identify the smallest set of Prym twists that must be checked;
2. prioritize the nontrivial \(P_1\) coset and seek the cheapest rank/Chabauty/local obstruction;
3. have an independent lead audit of the H0 product, all five local maps, and the finite-field point enumeration before declaring the case closed.

**Status:** the H0/H0' computation is now a finite, CI-verified result. The final rational-point exclusion still requires the Prym-cover step or another proof that the two surviving cosets contain no additional \(A\)-orbits.


## 19. Independent finite-field audit and rational-field Prym rank screen

The five-prime H0 script now has two independent consistency checks beyond the local-image computation:
- its parameterized enumeration of \(C(\mathbb F_p)\) is compared point-for-point with a direct brute-force enumeration in the \(a=1\) chart plus the \(a=0\) boundary chart;
- every computed quotient x-coordinate is checked to lie on its corresponding elliptic curve over \(\mathbb F_p\), and each three-coordinate Kummer triple is checked to have trivial product squareclass.

The strengthened script passed workflow [50579562777](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50579562777). The five-prime survivor set and \(|H'_0/H_1|=2\) are unchanged.

The rational-field Stoll model builder now constructs both twists independently, rather than selecting the first of P0/P1. It produces 41 genus-one models: 19 P0 and 22 P1. PARI/GP ellrank gives exact ranks 1–3 for all but one P0 model, whose rank interval is 0–2. Thus no rational-field model has a certified rank upper bound 0. For a split degree-four étale algebra, this does not give total Prym rank below 4. The rational-field-only approach is parked; the next target is the degree-four field \(K=\mathbb Q(i,\sqrt{3842})\), followed by quadratic-field components if needed. The rational rank screen passed workflow [50579725069](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50579725069).

The current degree-four screen constructs the Stoll quartics for both surviving cosets and computes the Jacobian over \(K\), then applies Denis Simon's PARI number-field 2-descent. Its output must be interpreted as a rank upper bound
\[
\dim_{\mathbb F_2}\operatorname{Sel}_2(E/K)-\dim_{\mathbb F_2}E[2](K).
\]
A bound at most 3 is only the Step 4a trigger; it still requires a finite-index Mordell–Weil subgroup and an elliptic-Chabauty computation. No Prym rank or final rational-point exclusion is claimed until the independent audit is complete.


## 20. Number-field 2-descent: GRH and certification boundary

The rank scripts use Denis Simon's PARI/GP ell.gp (pinned Sage commit b0f12799fee46cce320d97e031967834d061d8a5). Its bnfellrank routine returns \([r,s,V]\), where \(r\) is a lower bound and \(s\) is the 2-Selmer rank. The rank upper bound is \(s-\dim_{\mathbb F_2}E[2](K)\), with the 2-torsion dimension computed by factoring the cubic over the base field.

The routine selects its descent according to rational 2-torsion:
- no nontrivial 2-torsion: generic 2-descent, which calls bnfinit on a relative extension with the GRH flag;
- one rational nonzero 2-torsion point: 2-isogeny descent;
- full rational 2-torsion: complete 2-descent.

The scripts now certify each base-field BNF with bnfcertify and print whether the generic GRH-dependent branch is used. A rank bound from the generic branch is conditional on the GRH class-group computation; base-field certification does not certify that relative extension class group. For the 2-torsion/isogeny branches, retain the PARI output and certification evidence before describing the result as unconditional. Stoll's reference Magma implementation itself sets class-group bounds to GRH at the outset. No number-field rank result is yet claimed in this note.


## Reference implementation audit — Stoll Step 4a/4b boundary

The public Stoll reference file diophtuples.magma (linked in the README/literature note) has an ellcdeg4 routine that constructs the genus-one twists over degree-four fields and explicitly skips smaller-degree fields; its comments say these require separate handling as two curves over quadratic fields or four over Q. This confirms why the current split-field extension is necessary.

Its rank_bound routine:
1. computes a lower bound from points mapped from the known rational points on C;
2. computes the 2-Selmer upper bound;
3. if the upper bound is larger, checks 2-isogenous curves and takes the best bound;
4. requires rank below4 and matching parity before attempting elliptic Chabauty.

PARI bnfellrank already selects generic, 2-isogeny, or complete 2-descent according to E[2](K), but the current rank scripts do not yet pass the known C-point images as help points or verify a finite-index subgroup. Thus a rank upper bound below4 would complete only Step4a. Step4b still requires explicit C-to-quartic-to-Weierstrass point maps, a Mordell–Weil subgroup, and saturation.


## 21. The genus-three V4 quotient splits as \(E_{ab}^2\times E_{MN}\)

This section makes the genus-three factor \(C_3\) from §34 explicit. Put
\[
s=3721,\quad k=s^2,\quad
f_1(u)=3721u^4-27633118u^2+3721^3,\quad
f_2(u)=u^4-6958u^2+3721^2,
\]
so
\[
C_3:\ z^2=f_1(u)f_2(u).
\]
The two commuting involutions
\[
\iota_1(u,z)=(-u,z),\qquad
\iota_2(u,z)=(-u,-z)
\]
have product the hyperelliptic involution. Their quotients are the genus-one curve
\[
E_3:\ z^2=P(t),\qquad t=u^2,
\]
where
\[
P(t)=q_1(t)q_2(t),\qquad
q_1(t)=s t^2-27633118t+s^3,\qquad
q_2(t)=t^2-6958t+s^2.
\]
The leading coefficient of \(P\) is \(s=3721=61^2\), so \(E_3\) has rational points at infinity and its Jacobian is represented by this quartic model. The genus-two curve is
\[
G_2:\ y^2=tP(t).
\]
Riemann–Hurwitz gives genus 1 and 2 for these quotients: \(\iota_1\) has four fixed points, while \(\iota_2\) is fixed-point-free. Kani–Rosen gives
\[
J(C_3)\sim_{\mathbb Q}J(E_3)\times J(G_2).
\]

### 21.1 The genus-one quotient \(E_3\) is 2-isogenous to \(E_{ab}\)

The quartic invariants of \(P(t)\), in the convention
\[
I=12ae-3bd+c^2,\qquad
J=72ace+9bcd-27ad^2-27b^2e-2c^3,
\]
are
\[
I=64617182273825280000,\qquad
J=43201252683917961633792000000.
\]
Thus its Jacobian has the model
\[
y_0^2=x_0^3-27Ix_0-27J
\]
and the cubic factors as
\[
(x_0+41430787200)
(x_0^2-41430787200x_0-28153793381598720000).
\]
The rational 2-torsion point is \((x_0,y_0)=(-41430787200,0)\). Set
\[
X_0=x_0+41430787200.
\]
The model becomes
\[
y_0^2=X_0^3+a_2X_0^2+a_4X_0,
\]
where
\[
a_2=-124292361600,\qquad
a_4=3404866462641768960000.
\]
The standard 2-isogeny with kernel \(\{(0,0),O\}\) maps to
\[
Y_1^2=X_1^3+A_2X_1^2+B_2X_1,
\]
where
\[
A_2=-2a_2=248584723200,\qquad
B_2=a_2^2-4a_4=1829125301538078720000.
\]
One explicit isogeny map is
\[
X_1=\frac{y_0^2}{X_0^2},\qquad
Y_1=\frac{y_0(a_4-X_0^2)}{X_0^2}.
\]
After \(X_1=x_s-A_2/3\), the short Weierstrass coefficients are
\[
A'=-18768996234602127360000,\qquad
B'=986297651184429372329164800000000.
\]
For
\[
E_{ab}: y^2=x(x-121)(x+3721),
\]
the translation \(x=x_{ab,s}-1200\) gives short coefficients
\[
A_{ab}=-4770241,\qquad B_{ab}=3996289200.
\]
The exact identities
\[
A'=7920^4A_{ab},\qquad B'=7920^6B_{ab}
\]
show that the 2-isogenous curve is \(\mathbb Q\)-isomorphic to \(E_{ab}\): in short coordinates
\[
x_s=7920^2x_{ab,s},\qquad Y_1=7920^3y_{ab},
\]
followed by \(x_{ab}=x_{ab,s}-1200\). Hence
\[
J(E_3)\sim_{\mathbb Q}E_{ab}.
\]
The curve \(E_{ab}\) has rank 2.

### 21.2 The genus-two quotient \(G_2\) has elliptic quotients \(E_{ab}\) and \(E_{MN}\)

Both quadratic factors of \(P\) are reciprocal:
\[
t^2q_i(k/t)=kq_i(t),\qquad i=1,2.
\]
Consequently \(G_2\) has two further involutions
\[
\sigma(t,y)=\left(\frac{k}{t},\frac{s^3y}{t^3}\right),\qquad
\tau(t,y)=\left(\frac{k}{t},-\frac{s^3y}{t^3}\right).
\]
With the invariant \(X=t+k/t\), the invariant functions are
\[
Y_+=\frac{(t+s)y}{t^2}\quad(\sigma),\qquad
Y_-=\frac{(t-s)y}{t^2}\quad(\tau).
\]
The quotient elliptic curves are
\[
E_+:\quad Y_+^2=(X+7442)(3721X-27633118)(X-6958),
\]
\[
E_-:\quad Y_-^2=(X-7442)(3721X-27633118)(X-6958).
\]
Direct substitution gives rational isomorphisms
\[
x_{ab}=\frac{3721}{14400}(X+7442)-3721,\qquad
y_{ab}=\frac{3721}{120^3}Y_+,
\]
from \(E_+\) to \(E_{ab}:y^2=x(x-121)(x+3721)\), and
\[
z_{MN}=\frac{3721}{484}(X-7442)+121,\qquad
y_{MN}=\frac{3721}{22^3}Y_-,
\]
from \(E_-\) to \(E_{MN}:y^2=z(z-121)(z+3600)\). The two degree-two quotient maps induce a \((2,2)\)-isogeny
\[
J(G_2)\longrightarrow E_+\times E_-
\cong_{\mathbb Q}E_{ab}\times E_{MN}.
\]

Combining 21.1 and 21.2,
\[
\boxed{J(C_3)\sim_{\mathbb Q}E_{ab}^2\times E_{MN}.}
\]
The V4 decomposition of the genus-five common-lift curve therefore becomes
\[
J(\mathcal C_K)\sim_{\mathbb Q}
E_H\times E_{MN}\times J(C_3)
\sim_{\mathbb Q}
E_{ab}^2\times E_H\times E_{MN}^2.
\]
This exactly matches the elliptic factor product in the established Stoll/GJ genus-five Jacobian decomposition. The exact algebraic identities in this section are checked by scripts/11_61_c3_quotient_split_check.py (blob e359f1999d6fabd56a0b0df1c87f5e5655d34974), with the dedicated CI workflow .github/workflows/11-61-c3-quotient-split.yml. Section 13 already proves that the genus-five curves themselves are birational over \(\mathbb Q\), so this is an independent consistency check and an explicit splitting of the remaining genus-three Jacobian factor.

### 21.3 Kani–Rosen kernel degrees and the composite 2-primary index

Here is the natural kernel calculation for the three V4 quotient maps. Let \(X\to X/V_4\simeq\mathbb P^1\) be one of the V4 covers \(G_2,C_3,\mathcal C_K\). Write \(H_1,H_2,H_3\) for its three order-two subgroups, \(X_i=X/H_i\), and \(\pi_i:X\to X_i\) for the quotient maps. The pullback map
\[
\Phi_X:\prod_{i=1}^3J(X_i)\longrightarrow J(X),\qquad
(P_1,P_2,P_3)\longmapsto\sum_i\pi_i^*P_i
\]
has adjoint \(\widehat\Phi_X=(\pi_{1*},\pi_{2*},\pi_{3*})\) with respect to the principal polarizations. On the diagonal, \(\pi_{i*}\pi_i^*=[2]\). Off the diagonal, the correspondence \(\pi_{i*}\pi_j^*\) factors through \(J(X/V_4)=J(\mathbb P^1)=0\): the V4 cover is the normalization of the fiber product of the two distinct quotient curves over \(\mathbb P^1\). Thus
\[
\widehat\Phi_X\Phi_X=\operatorname{diag}([2],[2],[2]).
\]
Since \(\sum_i g(X_i)=g(X)\), it follows that
\[
\deg\Phi_X=2^{g(X)},\qquad
\ker\Phi_X\cong(\mathbb Z/2)^{g(X)}
\]
over \(\overline{\mathbb Q}\). This calculation includes the étale quotient maps \(C_3\to G_2\) and \(\mathcal C_K\to C_3\); their nontrivial pullback kernels are already contained in the full product kernel.

In particular, the Kani–Rosen maps have degrees and kernels
\[
\begin{array}{c|c|c}
X&\deg\Phi_X&\ker\Phi_X\\\hline
G_2&2^2=4&(\mathbb Z/2)^2\\
C_3&2^3=8&(\mathbb Z/2)^3\\
\mathcal C_K&2^5=32&(\mathbb Z/2)^5.
\end{array}
\]
The dual 2-isogeny \(E_{ab}\to E_3\) has degree 2 and kernel \(\mathbb Z/2\).

Order the source factors as
\[
A_0=E_H\times E_{MN}^{\mathrm{out}}\times E_{ab}^{(1)}
\times E_{ab}^{(2)}\times E_{MN}^{(1)}.
\]
Let \(\alpha:A_0\to E_H\times E_{MN}^{\mathrm{out}}\times E_3\times J(G_2)\)
be the identity on the first two factors, the dual 2-isogeny on \(E_{ab}^{(1)}\), and the \(G_2\) Kani–Rosen map on \(E_{ab}^{(2)}\times E_{MN}^{(1)}\). Let \(\beta\) be the identity on the first two factors and the \(C_3\) Kani–Rosen map on \(E_3\times J(G_2)\). Let \(\gamma\) be the genus-five Kani–Rosen map from \(E_H\times E_{MN}^{\mathrm{out}}\times J(C_3)\) to \(J(\mathcal C_K)\). Then
\[
\widehat\alpha\alpha=\operatorname{diag}(1,1,2,2,2),\quad
\widehat\beta\beta=\operatorname{diag}(1,1,2,2,2),\quad
\widehat\gamma\gamma=\operatorname{diag}(2,2,2,2,2).
\]
For \(\Psi=\gamma\beta\alpha\), composition gives
\[
\deg\Psi=2\cdot4\cdot8\cdot32=2^{11},
\qquad
\widehat\Psi\Psi=\operatorname{diag}(2,2,8,8,8).
\]
Thus \(\ker\Psi\) has order \(2^{11}\) and is killed by 8. Its exact group structure is not determined here; it may have cyclic factors of orders 2, 4, or 8.

Because \([8]\) kills \(\ker\Psi\), multiplication by 8 on \(A_0\) factors through \(\Psi\) over \(\mathbb Q\). Hence the rational-point cokernel
\[
J(\mathcal C_K)(\mathbb Q)/\Psi(A_0(\mathbb Q))
\]
is finite and killed by 8. In particular, no odd prime can divide this isogeny cokernel, and the remaining saturation issue for the full elliptic Mordell–Weil product is 2-primary of exponent at most 8. This does not bound the order of the cokernel by \(2^{11}\). If one uses proper subgroups rather than saturated Mordell–Weil groups on the elliptic factors, their own index/saturation factors must also be accounted for.

**Independent-review boundary.** The cross-correspondence factorization, the adjoint identities, and the composite \(\widehat\Psi\Psi\) calculation are manager-derived here and have been sent to ChatD for independent verification (M-COORD-045–047). The exact composite kernel structure and a concrete 2-primary saturation computation remain open. None of this establishes an individual Prym twist rank, a Chabauty result, or a rational point on the genus-five curve.

**Transfer boundary.** These isogenies transfer Mordell–Weil ranks. They do not by themselves produce saturated elliptic Mordell–Weil bases or an explicit Chabauty subgroup. The genus-five birational maps of Section 13 identify the curve models but do not remove the factor-isogeny saturation issue. No rational point or global 11/61 solution is established here.
