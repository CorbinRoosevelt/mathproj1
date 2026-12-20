# Fixed ratio 11/61 — exact reduction and local support condition

**Date:** 2026-12-16  
**Status:** exact Diophantine reduction and local condition proved; nonexistence remains open. The former §22 parity argument is withdrawn because of a false factorization.  
**Scope:** one fixed edge/body-diagonal ratio only.

## 1. Target

Determine whether a perfect cuboid can have one edge \(A\) and space diagonal \(D\) with
\[
\frac{A}{D}=\frac{11}{61}.
\]
Since \(\gcd(11,61)=1\), write \(A=11k\), \(D=61k\), with \(k\in\mathbb Z_{>0}\).

The face diagonal opposite \(A\) must satisfy
\[
F^2=B^2+C^2=D^2-A^2=(61^2-11^2)k^2=3600k^2.
\]
Thus \(F=60k\), and
\[
B^2+C^2=3600k^2. \tag{1.1}
\]

This is an exceptional ratio for the elementary square-gap test: \(61^2-11^2=60^2\). The opposite-face diagonal alone does not rule it out.

## 2. Exact integer-system reduction

**Lemma.** If a rational number \(q\) has \(q^2\in\mathbb Z\), then \(q\in\mathbb Z\). Indeed, writing \(q=r/s\) in lowest terms, \(s^2\mid r^2\), so \(s=1\).

Let \(g=\gcd(B,C)\), and write
\[
B=ga,\qquad C=gb,\qquad \gcd(a,b)=1.
\]
Equation (1.1) gives
\[
a^2+b^2=(60k/g)^2.
\]
The right-hand square root is rational, while its square is an integer. Hence
\[
H=60k/g\in\mathbb Z_{>0},\qquad a^2+b^2=H^2. \tag{2.1}
\]

Let \(U,V\in\mathbb Z_{>0}\) be the two remaining face diagonals:
\[
U^2=(11k)^2+(ga)^2,\qquad
V^2=(11k)^2+(gb)^2.
\]
Set \(M=60U/g\) and \(N=60V/g\), initially rational. Since \(60k/g=H\),
\[
\begin{aligned}
M^2
&=121H^2+3600a^2\\
&=121(a^2+b^2)+3600a^2\\
&=3721a^2+121b^2,
\end{aligned}
\]
and similarly
\[
N^2=121a^2+3721b^2.
\]
Both right sides are integers, so the lemma implies \(M,N\in\mathbb Z\).

Therefore every such cuboid gives a positive integer solution of
\[
\boxed{
\begin{aligned}
a^2+b^2&=H^2,\\
M^2&=3721a^2+121b^2,\\
N^2&=121a^2+3721b^2,\\
\gcd(a,b)&=1.
\end{aligned}}
\tag{R}
\]

Conversely, every positive integer solution of (R) gives a perfect cuboid with edges
\[
(11H,\ 60a,\ 60b)
\]
and space diagonal \(61H\). The opposite face diagonal is \(60H\), while the other two face diagonals are \(M,N\), since
\[
\begin{aligned}
(11H)^2+(60a)^2
&=121(a^2+b^2)+3600a^2\\
&=3721a^2+121b^2=M^2,
\end{aligned}
\]
and analogously for \(N\).

Thus (R) is an **exact equivalence**, not merely a necessary reduction.

After interchanging \(a,b\), we may assume \(a\) odd and \(b\) even. Then \((a,b,H)\) is a primitive Pythagorean triple.

## 3. A local support restriction: \(399\mid ab\)

For \(p\in\{3,7,19\}\), suppose \(p\nmid ab\). Define
\[
t\equiv a^2b^{-2}\pmod p.
\]
Then \(t\) is a nonzero quadratic residue. Dividing the three square conditions in (R) by \(b^2\) gives the additional requirements that
\[
1+t,\qquad 3721t+121,\qquad 121t+3721
\]
are quadratic residues modulo \(p\).

The following table lists the four necessary sets. All residues are modulo the indicated prime; zero is included among the quadratic residues, but \(t\) itself is required to be nonzero.

| \(p\) | Nonzero square \(t\) | \(1+t\) square | \(3721t+121\) square | \(121t+3721\) square | Common intersection |
|---:|---|---|---|---|---|
| 3 | \(\{1\}\) | \(\{2\}\) | \(\{2\}\) | \(\{2\}\) | \(\varnothing\) |
| 7 | \(\{1,2,4\}\) | \(\{1,3,6\}\) | \(\{3,4,5\}\) | \(\{2,5,6\}\) | \(\varnothing\) |
| 19 | \(\{1,4,5,6,7,9,11,16,17\}\) | \(\{3,4,5,6,8,10,15,16,18\}\) | \(\{1,2,3,5,7,12,13,15,16\}\) | \(\{1,2,4,6,11,12,14,15,18\}\) | \(\varnothing\) |

In each case the intersection is empty. Therefore \(a,b\) cannot both be units modulo any of \(3,7,19\). Hence
\[
3\mid ab,\qquad 7\mid ab,\qquad 19\mid ab.
\]
Since \(\gcd(a,b)=1\), each prime divides exactly one of \(a,b\), and
\[
\boxed{399=3\cdot7\cdot19\mid ab.} \tag{3.1}
\]
By the pigeonhole principle, at least two of \(3,7,19\) divide the same one of \(a,b\). Thus at least one of
\[
21\mid a\text{ or }b,\qquad
57\mid a\text{ or }b,\qquad
133\mid a\text{ or }b
\]
must hold.

This is a strict necessary condition for (R). It is **not** a contradiction: for each of these primes, the coordinate-axis cases \(a\equiv0\pmod p\) or \(b\equiv0\pmod p\) survive the local square tests.

## 4. Status: nonexistence remains open

The exact reduction (R) is an equivalence: §2 proves that a positive integer solution of (R) exists if and only if a perfect cuboid with edge/body-diagonal ratio 11/61 exists. The local support condition (399\\mid ab) is a proved necessary condition, not a contradiction.

**No nonexistence proof is established in this note.** The former parity argument is explicitly withdrawn in §22 because it relied on the false factorization 3721=121\\cdot31. The genus-five model, elliptic quotients, and Selmer calculations are auxiliary reductions; they do not settle the remaining simultaneous-square system. The exact Mordell–Weil rank interval for the remaining quotient is recorded in the later sections and must not be described as a complete rational-point determination.

## 5. Audit disposition of the earlier Gaussian exploration

The earlier conversational Gaussian-integer route is **not used** in this note. Its full unit/conjugation/sign coverage was not established in the written derivation, and some subsequent modulo-9 statements overclaimed exact valuations. In particular, divisibility of a square parameter by \(3\) does not imply that its quotient by \(3\) is a \(3\)-adic unit. The identity
\[
5(15X+8Y)+2(39X-20Y)=153X
\]
is correct, but it does not by itself determine the valuations of the individual summands.

Do not treat the earlier Family I/II square-class assertions or their modulo-9 eliminations as proved premises until they are independently rederived and all Gaussian unit cases are checked.

## 6. Repository cross-references

- M-214, the fixed \(7/25\) case, is a useful methodological comparison: it converts a rational-diagonal condition into linked rational points on an elliptic curve, then uses a certified Mordell–Weil group and height bounds. No analogous curve/rank computation has yet been completed for this ratio.
- The central [fixed-ratio ledger](FIXED_RATIO_LEDGER.md) records the \(11/61\) exception and its current open status.
- The global research priority remains the universal master-tuple E1 obstruction; the 11/61 slice is an auxiliary fixed-ratio problem and does not change that priority.


## 7. Genus-five curve and its five elliptic quotients

The projective closure of (R) in coordinates ([a:b:H:M:N]) is the intersection of the three diagonal quadrics with coefficient matrix
[
A=\begin{pmatrix}
1&1&-1&0&0\
3721&121&0&-1&0\
121&3721&0&0&-1
end{pmatrix}.
]
Its ten (3\times3) minors are
[
-13831200,\ 3600,\ 3600,\ 121,\ -3721,\ 1,\ 3721,\ -121,\ 1,\ -1,
]
all nonzero. At a point of the curve, if at least three coordinates are nonzero, the corresponding Jacobian columns have rank 3. If at most two coordinates are nonzero, the diagonal equations would give a dependence among at most two columns of (A), which is impossible. Thus the intersection is smooth. It is nonempty, for example at ([0:1:1:11:61]), and is a smooth complete intersection of three quadrics in (mathbb P^4). Its degree is 8; adjunction gives (K_C=\mathcal O_C(1)), so (2g-2=8) and (g=5).

For each coordinate, forgetting that coordinate gives a degree-two quotient by its sign involution. The five quotient curves in (mathbb P^3) are:
[
D_a:\quad M^2+3600b^2=3721H^2,\quad N^2=3600b^2+121H^2;
]
[
D_b:\quad M^2=3600a^2+121H^2,\quad N^2=3721H^2-3600a^2;
]
[
D_H:\quad M^2=3721a^2+121b^2,\quad N^2=121a^2+3721b^2;
]
[
D_M:\quad H^2=a^2+b^2,\quad N^2=121a^2+3721b^2;
]
[
D_N:\quad H^2=a^2+b^2,\quad M^2=3721a^2+121b^2.
]
For each quotient, every (2\times2) minor of its diagonal coefficient matrix is a nonzero scalar multiple of one of the ten maximal minors of (A). The same support/Jacobian argument proves each quotient smooth. Each is a smooth intersection of two quadrics in (mathbb P^3), hence genus one. The rational point ([0:1:1:11:61]) on (C) projects to a rational point on every quotient, so all five are elliptic curves over (mathbb Q) after choosing basepoints.

For the two quadrics (Q_0,Q_1) in each quotient, the binary pencil determinants are:
[
\begin{aligned}
D_a:&\quad 3600st(t-s)(3721s+121t),\\
D_b:&\quad 3600st(s-t)(121s+3721t),\\
D_H:&\quad st(3721s+121t)(121s+3721t),\\
D_M:&\quad st(s+121t)(s+3721t),\\
D_N:&\quad st(s+3721t)(s+121t).
end{aligned}
]
These determinant factorizations are exact input for the next Jacobian-model calculation. They are not, by themselves, a Mordell–Weil computation or a rational-point classification. In particular, no rank, Selmer group, or common-lift obstruction is claimed here.

The five quotient curves are a genuine geometric reduction, but their rational points must be made compatible: rational points on the five quotients separately need not lift to one common point of the genus-five curve.


## 8. Explicit Jacobian models of the five elliptic quotients

For a binary quartic (f(s,t)=A s^4+B s^3t+C s^2t^2+D st^3+E t^4), set
[
I=12AE-3BD+C^2,qquad
J=72ACE+9BCD-27AD^2-27B^2E-2C^3.
]
The Jacobian model is (y^2=x^3-27Ix-27J). Applying this to the five pencil determinants in §7 (removing the square factor (3600) from the first two) and factoring gives three distinct elliptic Jacobians:
[
operatorname{Jac}(D_a)congoperatorname{Jac}(D_b):
quad y^2=x(x-121)(x+3721);
]
[
operatorname{Jac}(D_H):
quad y^2=x(x-14641)(x+13831200);
]
[
operatorname{Jac}(D_M)congoperatorname{Jac}(D_N):
quad y^2=x(x-121)(x+3600).
]
The equalities here are equalities of Jacobian models; they do not assert that the corresponding quotient curves have identical chosen embeddings or lifting maps.

There are verified non-torsion points on the first and third models:
[
(671,40260)in E_{ab}(mathbb Q),qquad
(605,35090)in E_{MN}(mathbb Q).
]
For the first, translate (x=z-1200) to the short integral model
[
y^2=z^3-4770241z+3996289200.
]
The point becomes ((1871,40260)), and (40260^2) does not divide (|4A^3+27B^2|=2992297720423150084) (remainder (866263684)). Lutz–Nagell proves it is non-torsion.

For the third, use (X=9x+10437, Y=27y), obtaining
[
Y^2=X^3-362076507X+2642079980106.
]
The point becomes ((15882,947430)), and (947430^2) does not divide (|4A^3+27B^2|=1396208053837040384160000) (remainder (458951427000)). It too is non-torsion.

Consequently two of the three distinct quotient Jacobians have positive rank. No full rank, Selmer group, complete rational-point list, or common-lift obstruction has yet been computed. This rules out the naive hope that all quotient Jacobians are rank zero; the unresolved arithmetic is the compatibility of points under the degree-two maps from the genus-five curve.


## 9. Jacobian decomposition and lifting conditions

The five quotient Jacobians reduce to three models:
[
E_{ab}:y^2=x(x-121)(x+3721)
quad(D_a,D_b);
]
[
E_H:y^2=x(x-14641)(x+13831200)
quad(D_H);
]
[
E_{MN}:y^2=x(x-121)(x+3600)
quad(D_M,D_N).
]
The models are obtained from the exact binary-quartic pencil determinants by the invariants (I=12AE-3BD+C^2), (J=72ACE+9BCD-27AD^2-27B^2E-2C^3), and Jacobian equation (y^2=x^3-27Ix-27J).

There are non-torsion rational points ((671,40260)) on (E_{ab}) and ((605,35090)) on (E_{MN}). Lutz–Nagell proves non-torsion after transforming to integral short Weierstrass models. Hence both these elliptic curves have rank at least one; their exact ranks are not determined here.

The sign-change group (Gcong(mathbb Z/2)^4) acts on (C). Since (K_Ccongmathcal O_C(1)), the five coordinate sections give five distinct one-dimensional characters under the canonical linearization. The five coordinate sign involutions therefore give the five elliptic quotient factors, and the character decomposition yields
[
\boxed{operatorname{Jac}(C)sim_{mathbb Q}E_{ab}^{,2}\times E_H\times E_{MN}^{,2}.}
]
Thus the Jacobian rank is at least four. Classical Chabauty for genus five could only be used if the total rank is exactly four, requiring (E_{ab}) and (E_{MN}) each to have rank one and (E_H) to have rank zero. These rank conditions have not been established.

For a rational point on each quotient, the omitted coordinate is recovered by:
[
\begin{array}{c|c}
D_a&H^2-b^2\text{ square}\
D_b&H^2-a^2\text{ square}\
D_H&a^2+b^2\text{ square}\
D_M&3721a^2+121b^2\text{ square}\
D_N&121a^2+3721b^2\text{ square}.
end{array}
]
These are the exact double-cover lifting conditions (zero permitted on the boundary). A positive point on (C) must satisfy all five simultaneously. This is the remaining compatibility obstruction; separate rational-point lists on the elliptic quotients do not settle it.

No exact elliptic ranks, complete rational-point lists, or global nonexistence proof are claimed in this note.


## 10. Exact torsion subgroup of the remaining quotient Jacobian

For
[
E_H:y^2=x(x-14641)(x+13831200),
]
the point (P=(464882,1729825922)) lies on the curve and has
[
2P=(14641,0).
]
The point (Q=(0,0)) is independent 2-torsion. Thus (E_H(mathbb Q)_{\rm tors}) contains (mathbb Z/4\timesmathbb Z/2), of order 8.

The displayed model has discriminant
[
2^{14}3^4 5^4 11^8 17^2 61^8 113^2.
]
Exact counts at good primes are:
[
\begin{array}{c|rrrrrr}
p&7&13&19&23&29&31\hline
#E_H(mathbb F_p)&8&16&16&16&32&40.
end{array}
]
For every prime (ell), two primes from this list different from (ell) can be chosen so that the gcd of their group orders is 8. Prime-to-(p) injectivity of reduction bounds each (ell)-primary torsion subgroup by 8; hence the total torsion order divides 8. Therefore
[
\boxed{E_H(mathbb Q)_{\rm tors}congmathbb Z/4mathbb Z\timesmathbb Z/2mathbb Z.}
]

This does not determine the rank. If the rank were zero, the rational points on (D_H) would consist only of its eight torsion points, which are precisely the expected axis-boundary points; that would rule out a positive solution of (R). But no rank-zero claim is made until a descent certifies it.


## 11. The remaining quotient Jacobian has positive rank

The curve
[
E_H:y^2=x(x-14641)(x+13831200)
]
has the rational point
[
R=(-116875,459131750).
]
Direct substitution gives
[
(-116875)(-131516)(13714325)=459131750^2
=210801963858062500.
]
The integral change (X=9x+3(13816559), Y=27y) gives
[
Y^2=X^3-5170629880748187X+143107254646910092033866,
]
and (R) maps to ((40397802,12396557250)). Here
[
4A^3+27B^2=-4177870176733018748332512276068696269440000,
]
while (12396557250^2) has remainder (17052008894111565000) modulo its absolute value. Lutz–Nagell proves (R) is non-torsion. Thus (operatorname{rank}E_H(mathbb Q)geq1).

Consequently all three distinct elliptic factors have positive rank, and
[
operatorname{rank}operatorname{Jac}(C)(mathbb Q)geq5=g(C).
]
Classical Chabauty on the genus-five curve is therefore unavailable. This refutes the earlier rank-zero (E_H) shortcut. Quadratic Chabauty or a Mordell–Weil sieve may still be possible, but exact ranks and the common-lift obstruction remain unresolved.


## 12. Initial mod-\(p\) 2-isogeny rank bounds (superseded by §13)

For \(E:y^2=x^3+Ax^2+Bx\), let
\[
E':y^2=x^3-2Ax^2+(A^2-4B)x.
\]
The standard 2-isogeny rank formula is
\[
2^{r(E)+2}=|\operatorname{Im}\alpha_E|\,|\operatorname{Im}\alpha_{E'}|.
\]
Every class in the descent image is represented by a signed squarefree divisor \(d\) of \(B\) (or \(B'=A^2-4B\)), and requires a rational solution of
\[
N^2=dU^4+A U^2V^2+(B/d)V^4.
\]
The original script tested this necessary condition projectively modulo every prime \(p\le199\). Its survivor counts were \((4,4)\), \((16,1)\), and \((64,1)\) for \(E_{ab},E_{MN},E_H\), respectively. These gave the preliminary upper bounds \((2,2,4)\) and the preliminary Jacobian interval \([5,12]\).

Those bounds are valid but have been strictly improved by the prime-square sieve in §13. This section is retained as the audit trail for the earlier, weaker calculation.

## 13. Prime-square strengthening of the 2-isogeny rank bounds

The local descent test is now primitive projective solubility modulo \(p^2\), for every prime \(p\le199\). For a primitive pair \((U,V)\bmod p^2\), either \(V\) is a unit and one scales to \((u,1)\), or \(p\mid V\) and primitivity forces \(U\) to be a unit, giving the chart \((1,ps)\). The updated script enumerates both charts completely.

The resulting survivor supersets for the two descent images are:
\[
\begin{array}{c|rr|r}
&\#\alpha_E\text{ survivors}&\#\alpha_{E'}\text{ survivors}&r(E)\text{ upper bound}\\
\hline
E_{ab}&4&4&2\\
E_{MN}&8&1&1\\
E_H&32&1&3
\end{array}
\]
These are still supersets, not actual descent images. Since image sizes are powers of two, the standard 2-isogeny rank formula gives the displayed rigorous upper bounds. The already established non-torsion points then give
\[
r(E_{ab})\in\{1,2\},\quad r(E_{MN})=1,\quad r(E_H)\in\{1,2,3\},
\]
and hence
\[
\boxed{5\le\operatorname{rank}\operatorname{Jac}(C)(\mathbb Q)\le10.}
\]
The updated reproducible script is research/scripts/11_61_two_isogeny_local_sieve.py. It tests every prime \(p\le199\) modulo \(p^2\), and does not claim a full Selmer computation. The \(p^3\) spot-check at \(p=2,3,5,7,11,13,17,19\) removed no further classes.



## 14. Exact 2-isogeny images and ranks of \(E_{ab}\) and \(E_{MN}\)

The prime-square survivor supersets in §13 can be saturated for two of the three elliptic factors.

For \(E_{ab}\), the first-image survivor set is
\[
\{1,-1,671,-671\}.
\]
The rational 2-torsion point \((0,0)\) maps to \([-1]\), because \(450241=671^2\); the non-torsion point \((671,40260)\) maps to \([671]\). Thus the first descent image has exactly four elements.

Its 2-isogenous curve is
\[
E'_{ab}:y^2=x^3-7200x^2+14760964x.
\]
Direct substitution verifies
\[
(306,62220),\qquad(28928,4313888)
\]
on \(E'_{ab}\). Their x-coordinate squareclasses are \(34\) and \(113\), which generate the four-element survivor set
\[
\{1,34,113,3842\}.
\]
Thus both descent images have size four, and the 2-isogeny formula proves
\[
\boxed{r(E_{ab})=2.}
\]

For \(E_{MN}\), the dual-image survivor set is the singleton \(\{1\}\), so its actual dual image is trivial. The known non-torsion point gives \(r(E_{MN})\ge1\). The rank formula then forces the first image to have size at least eight; its local survivor set has exactly eight elements. Hence its actual first image is that entire set,
\[
\{1,-1,5,-5,22,-22,110,-110\},
\]
and
\[
\boxed{r(E_{MN})=1.}
\]
This is an exact image/rank deduction, not a claim that the local sieve alone computed the images.

Combining with \(1\le r(E_H)\le3\), the genus-five Jacobian rank is now
\[
\boxed{7\le\operatorname{rank}\operatorname{Jac}(C)(\mathbb Q)\le9.}
\]
The exact rank of \(E_H\) remains open.



## 15. Further finite local and covering searches

The \(p^3\) test was extended to all primes dividing \(2BB'\) in the three isogeny pairs, \(2,3,5,11,17,61,113\), and the \(p^4\) test was run at \(2,3,5,11,17\). Neither precision increase removed any class from the prime-square survivor sets. These are finite congruence checks only, not a proof of \(p\)-adic solubility.

For \(E_H\), the known points give the eight actual image classes
\[
\{1,-1,3842,-3842,187,-187,2486,-2486\}.
\]
The 24 remaining local candidates are
\[
\pm5,\ \pm22,\ \pm34,\ \pm110,\ \pm113,\ \pm170,\ \pm565,\ \pm935,\
\pm12430,\ \pm19210,\ \pm21131,\ \pm105655.
\]
For each candidate \(d\), a bounded exact search of the covering quartic
\[
N^2=dU^4+13816559U^2V^2+\frac{-202502599200}{d}V^4
\]
over coprime nonnegative integers \(U,V\le1000\) found no solution. This is exploratory finite evidence only; it does not exclude rational points with larger primitive coordinates and does not improve the rank interval \([7,9]\).



## 16. Extended \(E_H\) prime-square and covering searches

The three rational points
\[
(0,0),\quad (464882,1729825922),\quad(-116875,459131750)
\]
give descent classes \(-3842,3842,-187\), respectively. These generate the known eight-element subgroup
\[
\{1,-1,3842,-3842,187,-187,2486,-2486\}
\subseteq\operatorname{Im}\alpha_{E_H}.
\]

The primitive projective \(p^2\) sieve was extended to every prime \(p\le2000\). Its 32 survivors are unchanged from the earlier \(p\le199\) calculation. Removing the known eight classes leaves the same 24 candidates listed in §15.

The 24 remaining quartics were searched exactly over coprime nonnegative integers \(0\le U,V\le5000\). No point was found. The computation uses signed 128-bit integer arithmetic and exact square verification. This is only a bounded search and does not establish that any of the quartics is globally insoluble. It does not improve
\[
7\le\operatorname{rank}\operatorname{Jac}(C)(\mathbb Q)\le9.
\]
The reproducible program is research/scripts/11_61_eh_extended_search.cpp; compile with c++ -O3 -std=c++17. Its defaults are prime limit 2000 and coordinate box 5000.



## 17. Incomplete larger-box attempt

An attempted extension of the 24-covering integer search from \(U,V\le5000\) to \(U,V\le10000\) exceeded the available execution time and terminated without a result. This is not a completed search and supplies no evidence either way. The last completed bound remains 5000, with no points found. No rank or global solubility claim changes.



## 18. Coset reduction of the remaining \(E_H\) descent

The known eight-element subgroup
\[
G_0=\{1,-1,3842,-3842,187,-187,2486,-2486\}
\]
is contained in \(\operatorname{Im}\alpha_{E_H}\). The 32 local survivors split into exactly four cosets:
\[
\begin{aligned}
G_0={}&\{\pm1,\pm3842,\pm187,\pm2486\},\\
5G_0={}&\{\pm5,\pm935,\pm12430,\pm19210\},\\
22G_0={}&\{\pm22,\pm34,\pm113,\pm21131\},\\
110G_0={}&\{\pm110,\pm170,\pm565,\pm105655\}.
\end{aligned}
\]
Since the Kummer image is a subgroup, membership is constant on each coset. It is therefore enough to decide the three representative classes \(5,22,110\), rather than 24 separate classes. With the dual image trivial, the possible image sizes are \(8,16,32\), giving \(r(E_H)=1,2,3\), respectively.

The three representative quartics were searched over coprime nonnegative integers \(0\le U,V\le10000\); no point was found. This is bounded evidence only. An attempted extension to 20000 timed out and is excluded. The exact rank remains undetermined.



## 19. Higher prime-power tests on the three representative coverings

The three representatives \(d=5,22,110\) were tested for primitive projective solubility modulo \(p^e\), using both projective charts, at:
\[
\begin{array}{c|l}
p&e\\\hline
2&7,8,9,10,11,12\\
3&7,8,9,10\\
5&7,8\\
11&5,6\\
17&5,6\\
61&4\\
113&4
\end{array}
\]
All three pass every completed test. These finite congruence checks are necessary conditions only and do not prove \(p\)-adic solubility.

An attempted test at \(61^5=844,596,301\) timed out before producing a result and is excluded. Reproducible source: research/scripts/11_61_eh_local_precision.cpp.


## 20. Exact local Selmer groups for the \(E_H\) isogeny

The earlier finite \(p^2\) sieve is now upgraded to an exact Selmer calculation. For
\[
E_H:y^2=x^3+13816559x^2-202502599200x,
\]
the first-isogeny covering for a signed squarefree divisor \(d\mid B\) is
\[
N^2=dU^4+13816559U^2V^2+\frac{-202502599200}{d}V^4.
\]
Its discriminant has prime support \(\{2,3,5,11,17,61,113\}\). At every other prime the curve has smooth genus-one reduction; the Hasse bound supplies a finite-field point, and smoothness lifts it to a local point. Thus only those seven primes need explicit analysis.

Exhaustive primitive projective tests modulo \(p^2\), on both charts, over all 128 signed squarefree divisors of \(B\), leave exactly
\[
\begin{gathered}
\pm1,\ \pm5,\ \pm22,\ \pm110,\ \pm34,\ \pm170,\ \pm187,\ \pm935,\\
\pm113,\ \pm565,\ \pm2486,\ \pm12430,\ \pm3842,\ \pm19210,\ \pm21131,\ \pm105655.
\end{gathered}
\]
All 128 classes pass the tests at \(p=2,5,11,17,113\); the intersection of the \(p=3\) and \(p=61\) survivors is the 32-element set above.

The eight classes
\[
G_0=\{\pm1,\pm3842,\pm187,\pm2486\}
\]
come from the known rational points \((0,0)\), \((464882,1729825922)\), and \((-116875,459131750)\). The remaining three cosets have representatives \(d=5,22,110\). For each representative, nonsingular points modulo all odd bad primes are:

\[
\begin{array}{c|rrrrrr}
d\backslash p&3&5&11&17&61&113\\\hline
5&(1,1,1)&(1,1,2)&(1,0,4)&(1,1,1)&(0,1,7)&(1,2,38)\\
22&(1,0,1)&(1,1,1)&(1,1,3)&(1,1,1)&(0,1,5)&(1,0,19)\\
110&(1,1,1)&(1,1,2)&(1,1,3)&(1,0,5)&(0,1,26)&(1,3,41)
\end{array}
\]
Each entry is \((U,V,N)\) modulo the column prime, with \(N\ne0\), so Hensel's criterion applies. At 2, the pairs \((U,V)=(1,2),(4,3),(0,1)\) for \(d=5,22,110\) give right-hand sides respectively
\[
-647953051199,\quad -743588161472,\quad -1840932720.
\]
Their 2-adic valuations are \(0,6,4\), and their odd parts are all \(1\pmod8\); hence they are squares in \(\mathbb Q_2\). The representatives are real-soluble, and the local Kummer images are subgroups, so every class in all four cosets is locally soluble everywhere.

Consequently,
\[
\boxed{|\operatorname{Sel}^{(\phi)}(E_H/\mathbb Q)|=32.}
\]

For the dual curve
\[
E_H':y^2=x^3-27633118x^2+61^8x,
\]
real solubility leaves only positive classes \(1,61\). The class 61 fails modulo \(11^2\) and \(17^2\), while 1 is trivial; the same good-reduction argument covers all other primes. Hence
\[
\boxed{|\operatorname{Sel}^{(\hat\phi)}(E_H'/\mathbb Q)|=1.}
\]

The standard 2-isogeny inequality now gives \(1\le r(E_H)\le3\). This is an exact Selmer computation, not an exact Mordell–Weil rank: the three remaining cosets may or may not contain global rational points. The rank-parity prediction from root number \(-1\) remains conditional on the parity conjecture. The reproducible calculation is in `research/scripts/11_61_eh_exact_selmer_local.py`.


## 21. Next global step: higher 2-power descent on all rational 2-torsion kernels

The curve
\[
E_H:y^2=x^3+13816559x^2-202502599200x
\]
has full rational 2-torsion at
\[
(0,0),\quad(14641,0),\quad(-13831200,0).
\]
It also has the rational point
\[
P=(464882,1729825922),\qquad 2P=(14641,0),
\]
so one of these 2-torsion points is twice a rational point of order four. Because the three nonzero rational 2-torsion points define three distinct 2-isogeny directions, a higher 2-power descent should compare all three rather than privilege the kernel at \((0,0)\).

A Magma driver is maintained at `research/scripts/11_61_eh_higher_2power_magma.m`. It verifies the displayed torsion coordinates and calls
`TwoPowerIsogenyDescentRankBound(E,T : MaxSteps:=6, Cutoff:=0)`
for each of the three kernels. The optional sixth step is the documented 8-descent step available when the curve or its 2-isogenous partner has full rational 2-torsion. The rank-bound mode leaves `ReturnFourCoverings` false. **Important API detail:** setting `ReturnFourCoverings:=true` switches to a separate minimum descent sequence for producing 4-coverings and ignores `MaxSteps` and `Cutoff`; the driver documents this as a separate optional call rather than combining the modes.

**Execution status:** prepared but not run; Magma is not installed in the present environment. No computed rank improvement or global-coset decision is claimed. The exact rank interval remains
\[
1\le r(E_H)\le3.
\]


## 22. Audit correction: the former parity contradiction is invalid

The former version of this section claimed that (R) has no positive integer solutions. That claim is withdrawn.

The argument asserted
\[
3721=121\cdot31.
\]
This is an arithmetic error:
\[
3721=61^2,\qquad 121\cdot31=3751.
\]
Therefore the equations
\[
M^2=3721a^2+121b^2,\qquad N^2=121a^2+3721b^2
\]
do **not** imply (11\mid M,N). The integers (M/11,N/11) were not justified, so the subsequent sum-of-squares modulo (16) argument does not apply.

The exact reduction (R) in §2 and the local necessary condition (399\mid ab) in the earlier sections are unaffected. They do not, however, prove nonexistence.

**Current status:** the (11/61) fixed-ratio problem remains open in this project. The elliptic-curve and Selmer computations recorded earlier are auxiliary; they do not settle the remaining simultaneous-square system.

## 23. A primitive Pythagorean triple surviving all bad-prime local tests

In the branch 5 does not divide H, the product-triple leg gcd is g = gcd(671,ab); if 5 divides H, the exact formula has an extra factor 25 (see §29). The example below has 5 not dividing H and g=671. Even in this branch, the support condition 399 | ab does not force a contradiction at the primes dividing the coefficients or the known support. The following explicit primitive Pythagorean triple survives the full local square test at

\[
\{2,3,5,7,11,19,61\}.
\]

Take

\[
r=2856,\quad s=2185,\quad
a=2rs=12\,480\,720,\quad
b=r^2-s^2=3\,382\,511,\quad
H=r^2+s^2=12\,930\,961.
\]

Then gcd(r,s) = gcd(a,b) = 1, r,s have opposite parity, and

\[
a=2^4\cdot3\cdot5\cdot7\cdot17\cdot19\cdot23,\qquad
b=11\cdot61\cdot71^2.
\]

Consequently 399 | ab and g = gcd(671,ab) = 671, with v_11(ab) = v_61(ab) = 1.

Write

\[
M_2=3721a^2+121b^2,\qquad N_2=121a^2+3721b^2.
\]

The local square tests are:

| Prime | H² | M₂ | N₂ | Additional valuation check |
|---:|---:|---:|---:|---|
| 2 | 1 mod 8 | 1 mod 8 | 1 mod 8 | all are 2-adic unit squares |
| 3 | 1 | 1 | 1 | nonzero square residues |
| 5 | 1 | 1 | 1 | nonzero square residues |
| 7 | 1 | 2 | 4 | nonzero square residues |
| 11 | 1 | 3 | 0 | v₁₁(N₂)=2 and N₂/11² ≡ 5 mod 11 |
| 19 | 4 | 9 | 7 | nonzero square residues |
| 61 | 4 | 0 | 57 | v₆₁(M₂)=4 and M₂/61⁴ ≡ 46 mod 61 |

Every displayed nonzero residue is a square modulo its prime, and the two zero-residue cases have even valuation and square unit part. Thus H², M₂, N₂ are all squares in each of these seven local fields. In the product triple, v₁₁(MN)=1 and v₆₁(MN)=2, so the normalized hypotenuse MN/g is a 11-adic unit but is divisible by 61.

This is only a finite bad-prime local-survival example. It is **not** a solution of (R): the same candidate has

\[
v_{13}(M_2)=1,\qquad v_{881}(N_2)=1,
\]

so it fails to be a square in \(\mathbb Q_{13}\) and \(\mathbb Q_{881}\), respectively. This explicitly shows why the bad-prime screens cannot replace the full local/global analysis.

The exact standard-library checker is [scripts/11_61_product_triple_bad_prime_survivor.py](scripts/11_61_product_triple_bad_prime_survivor.py). It verifies the Pythagorean identity, gcd and support data, all seven local square conditions, the 11/61 valuations, and the two good-prime obstructions.

## 24. Lifted Pythagorean-parameter congruences for the exceptional 61-adic cancellation

Assume v₆₁(ab)=1, so exactly one of a,b is divisible by 61. The exceptional product-hypotenuse branch 61 | MN/g requires the square root carrying the factor 61 to have valuation at least 2.

If 61 | a, write the divisible one of r,s as 61d, and the other as R. Then

\[
a/61=2dR,\qquad b\equiv\pm R^2\pmod{61^2}.
\]

The relevant square bracket is

\[
S=121(a/61)^2+b^2
\equiv R^2(R^2+484d^2)\pmod{61^2}.
\]

Therefore cancellation requires

\[
1+484(d/R)^2\equiv0\pmod{3721}.
\]

Its two roots are

\[
\boxed{d/R\equiv31,\ 3690\pmod{3721}.}
\]

If 61 | b, write the divisible one of r-s,r+s as 61d, and set R=r. In either sign placement,

\[
\frac{a^2+121(b/61)^2}{4R^4}
\equiv P(d/R)\pmod{3721},\qquad
P(X)=1-122X+121X^2+61X^3.
\]

The two roots of P modulo 3721 are

\[
\boxed{d/R\equiv1768,\ 1892\pmod{3721}.}
\]

They are the unique lifts of the simple roots X ≡ -1,+1 mod 61.

For the primitive Pythagorean survivor in §23, r-s=671=61·11, and

\[
\frac{(r-s)/61}{r}\equiv1768\pmod{3721}.
\]

Thus the explicit maximal-gcd survivor lies on one of the lifted exceptional branches. The updated checker verifies both root sets and this exact parameter residue.

These are necessary congruences for the exceptional local branch, not sufficient square conditions: the bracket must still have even valuation and square unit part. They do not eliminate the branch or imply a global point.

## 25. Bounded scan for further all-unit residue obstructions

The exact checker also scans every prime p ≤ 5000, excluding 2,11,61, for a nonzero square t=a²b⁻² such that all four residues

\[
t,\quad 1+t,\quad3721t+121,\quad121t+3721
\]

are quadratic residues modulo p. The only primes in this range for which no such t exists are

\[
\boxed{3,7,19.}
\]

Thus the elementary all-unit residue screen yields no additional support prime up to 5000. This is a finite computation only; it does not prove that no further obstructing prime exists above 5000. The bounded scan is included in the same standard-library checker linked in §23.

## 26. Complete classification of one-prime support obstructions

The support condition 399 | ab is not only necessary: it is the **complete set of odd primes forced by one-prime local solubility**. More precisely, for every **odd** prime p not in {3,7,19}, there exists a p-adic solution of the three square equations with a,b both p-adic units. This is a local existence statement prime by prime, not a single global pair (a,b).

The prime p=2 is a separate local-solubility case. The pair (a,b)=(1,4) gives the three right sides 17, 5657, and 59657, all congruent to 1 modulo 8 and hence squares in Q_2. However, no 2-adic solution can have both a,b units: if both are odd, then a^2+b^2 is congruent to 2 modulo 8 and has 2-adic valuation 1, so it is not a square in Q_2. Thus the “both legs units” assertion is intentionally restricted to odd primes; p=2 does not belong to the odd-prime support set {3,7,19}.

Put

\[
L_1(T)=T,\quad L_2(T)=1+T,\quad
L_3(T)=3721T+121,\quad L_4(T)=121T+3721.
\]

When a,b are units, T=(a/b)² must be a nonzero square and the four Lᵢ(T) must be quadratic residues (zero is allowed for this necessary test).

### The three forced primes

Direct finite-field checks give:

- p=3: the only nonzero square T is 1, but L₂(1)=2 is a nonsquare.
- p=7: the only nonzero square T passing L₁,L₂ is 1, but L₃(1)=3842 ≡ 6 mod 7 is a nonsquare.
- p=19: the only nonzero squares passing L₁,L₂,L₃ are T=5,16; the corresponding L₄ residues are 13 and 14, both nonsquares.

Thus a primitive global solution must have 3·7·19 | ab.

### All primes p ≥ 409

For p ≥ 409, the four linear polynomials Lᵢ have distinct roots modulo p. The possible collision primes divide one of

\[
121,\quad3721,\quad3600,\quad3600\cdot3842,
\]

whose prime factors are all below 409.

Let χ be the quadratic character and let R be the four roots. For each nonempty subset S of k forms, the product F_S=∏_{i∈S}Lᵢ is squarefree of degree k. The Weil bound gives

\[
\left|\sum_{t\in\mathbb F_p}\chi(F_S(t))\right|
\le (k-1)\sqrt p.
\]

The number N of t outside R for which all four Lᵢ(t) are nonzero squares is

\[
16N=\sum_{t\notin R}\prod_{i=1}^4(1+\chi(L_i(t))).
\]

Expanding, removing the four roots costs at most 4 in each of the 15 nonempty character sums. Since

\[
\sum_{\varnothing\ne S\subseteq\{1,2,3,4\}}(|S|-1)
=6+8+3=17,
\]

we obtain

\[
16N\ge p-4-60-17\sqrt p
=p-64-17\sqrt p.
\]

This is positive for every p ≥ 409: at p=409, 345²=119025 > 289·409=118201, and the lower-bound expression increases thereafter. Hence such a t exists. Taking b=1, a a p-adic square root of t, and Hensel-lifting the three nonzero square residues gives a local solution with a,b units.

### The finite base primes below 409

The exact finite check is encoded in the standard-library checker linked in §23:

- p=2: (a,b)=(1,4) gives all three right sides 1 mod 8.
- p=11,61: T=3 makes all four Lᵢ(T) nonzero square residues.
- p=5: T=624=-1+5⁴; T,1+T,L₃(T),L₄(T) are all squares in Q₅; the last two have valuation 2 and square unit parts.
- p in {13,17,29,37,53}: T=p²-1. Here T ≡ -1 mod p, 1+T=p², and L₃(T),L₄(T) ≡ -3600,3600 mod p; since each such p ≡ 1 mod 4, these are square units.
- For the remaining 67 primes below 409, exhaustive finite enumeration finds a T for which all four Lᵢ(T) are nonzero square residues. The checker verifies this finite base list exactly.
- For p=3,7,19, it verifies that no T works even when zero values of the Lᵢ are allowed.

**Conclusion:** among odd primes, 3, 7, and 19 are exactly the primes forced to divide ab by the separate one-prime local tests. This proves the necessity of 399 | ab and shows that no stronger product-of-primes support condition can come from a single prime in isolation. It does not solve the global problem: the p-adic witnesses for different primes need not arise from one common integer pair (a,b), and the individual square conditions at all primes remain coupled globally.

## 27. Global gcd of the two face-diagonal roots

Assume a global integer solution of (R), and put D=a²-b². Adding and subtracting the two individual square equations gives

\[
M^2+N^2=3842H^2=2\cdot1921H^2,\qquad
M^2-N^2=3600D.
\]

For a primitive Pythagorean triple, gcd(H,D)=1, 3 does not divide H, and M,N are odd. Indeed, if an odd prime divided both H and D, then it would divide 2a² and 2b², hence a and b, contradicting gcd(a,b)=1; H is odd. If 3 divided H, then a²+b² ≡ 0 mod 3, and since -1 is a nonsquare mod 3 this would again force 3|a,b. Finally, M,N are odd because a,b have opposite parity and all four coefficients are odd.

Let d=gcd(M,N). If an odd prime q divides d, then q² divides both displayed identities.

- If q divides H, then q does not divide D, so q² divides 3600, whence q is 3 or 5. The case q=3 is impossible because 3 does not divide H.
- If q does not divide H, then q² divides 1921=17·113, impossible because 1921 is squarefree.

Since v₅(3600)=2, this proves d | 5. Moreover

\[
5\mid d\quad\Longleftrightarrow\quad5\mid H:
\]

if 5 divides H, then M² ≡ N² ≡ H² ≡ 0 mod 5; conversely, if 5 divides d, then 25 divides M²+N²=3842H², and 3842 is a 5-adic unit. Therefore

\[
\boxed{
\gcd(M,N)=
\begin{cases}
5,&5\mid H,\\
1,&5\nmid H.
\end{cases}}
\]

There is a sharper valuation statement in the first branch. If 5 divides H, then a,b are 5-adic units and D is a 5-adic unit. Thus

\[
v_5(M^2-N^2)=v_5(3600D)=2.
\]

Write x=v₅(M), y=v₅(N), both at least 1. If x≠y, the sum and difference both have valuation 2, so v₅(H)=1. Dividing the sum identity by 25 would then make (M²+N²)/25 both a nonzero square residue (the term with smaller valuation dominates) and 3842(H/5)² ≡ 2(H/5)² mod 5, a nonsquare. Hence x=y; the difference valuation forces x=y=1. Now m=M/5,n=N/5 are units. Modulo 5,

\[
m^2-n^2=144D\equiv3a^2\ne0.
\]

If m²+n² were 2 or 3 mod 5, the two unit squares would be equal and their difference would vanish. Thus m²+n² ≡ 0 mod 5, which by the sum identity forces 25 | H. Consequently

\[
5\mid H\quad\Longrightarrow\quad
25\mid H,\qquad v_5(M)=v_5(N)=1.
\]

Finally, neither 17 nor 113 divides D. If q in {17,113} divided D, it would divide both M²-N² and M²+N², hence M,N, contradicting gcd(M,N) | 5.

This is a global necessary gcd/valuation lemma, not a contradiction. It adds a second global coupling constraint beyond the one-prime support theorem: either gcd(M,N)=1, or 25 | H and both roots have exact 5-adic valuation 1. The exact 11/61 problem remains open.

## 28. Gaussian square-twist form of the remaining global coupling

Continue under a hypothetical global solution and use d,h,x,y from §27:

\[
d=\gcd(M,N)\in\{1,5\},\quad h=H/d,\quad
x=(M+N)/(2d),\quad y=(M-N)/(2d).
\]

Then

\[
x^2+y^2=1921h^2,\qquad xy=(900/d^2)D,
\quad D=a^2-b^2.
\]

Because gcd(x,y)=1 and x,y have opposite parity, x+iy and x-iy are coprime in Z[i]. Also every prime factor of h is 1 mod 4, since h=H or H/5 and H is the odd hypotenuse of a primitive Pythagorean triple.

In Z[i],

\[
17=N(4+i),\qquad113=N(8+7i).
\]

Unique factorization therefore gives

\[
x+iy=\varepsilon\,\pi_{17}\pi_{113}\gamma^2,\qquad
N(\gamma)=h,
\]

where ε is in {±1,±i}, π₁₇ is either 4+i or 4-i, and π₁₁₃ is either 8+7i or 8-7i. The 17 and 113 factors occur to odd exponent 1+2v_q(h); all factors coming from h occur to even exponent in the coprime Gaussian factor x+iy.

The original primitive Pythagorean parameters satisfy

\[
b+ia=(r+is)^2,\qquad a+ib=i(r-is)^2,
\]

so

\[
D=a^2-b^2=-\Re((r-is)^4).
\]

Squaring the Gaussian representation of x+iy and taking imaginary parts yields the exact coupling equation

\[
\boxed{
\Im\!\left(\varepsilon^2(\pi_{17}\pi_{113})^2\gamma^4\right)
=-\frac{1800}{d^2}\Re((r-is)^4),
\qquad
N(\gamma)=\frac{r^2+s^2}{d}.
}
\]

Here ε² is in {±1}. This is a global quartic relation between the Gaussian square root attached to (M,N) and the original Pythagorean parameters. It is an exact reformulation, not yet an obstruction or a solution. Its possible value is to expose a fixed Gaussian twist by 17·113 that can be compared directly with the existing genus-five/common-lift model.


## 29. Corrected product-triple gcd, including the 5-adic branch

The universal product identity gives the Pythagorean triple

\[
A=671H^2,\qquad B=3600ab,\qquad C=MN.
\]

Its primitive-leg gcd is

\[
g=\gcd(671H^2,3600ab).
\]

For a primitive Pythagorean triple, H is odd, 3 does not divide H, and gcd(H,ab)=1. Also gcd(671,3600)=1. Prime-by-prime valuation therefore gives the exact formula

\[
\boxed{
g=\gcd(671,ab)\times
\begin{cases}
25,&5\mid H,\\
1,&5\nmid H.
\end{cases}}
\]

The q=11 and q=61 parts are still exactly the corresponding factors of gcd(671,ab): v_q(g)=1 if and only if q divides ab. The additional factor can only be 25, coming from the common 5² in H² and 3600. In terms of the global gcd d=gcd(M,N) from §27, this can be written compactly as g=d²·gcd(671,ab).

There is also a local 5-adic dichotomy. If 5 does not divide ab, then a,b are units and T=(a/b)² mod 5 is either 1 or 4. T=1 makes L₃(T)=L₄(T)=3842 ≡ 2 mod 5, nonsquare; hence T=4=-1, so 5 divides H. The 5-adic square equations then force 25 | H and v₅(M)=v₅(N)=1; the valuation argument in §27 is local and applies to Q₅ roots without requiring the global integer gcd conclusion. Conversely, if 5 divides ab, primitivity gives 5 not dividing H, and M,N are 5-adic units. Thus every local solution lies in exactly one of the two branches

\[
5\mid H,\quad 25\mid H,\quad v_5(M)=v_5(N)=1,
\]
or
\[
5\mid ab,\quad 5\nmid H,\quad v_5(M)=v_5(N)=0.
\]

Consequently v₅(MN)=v₅(g) in either branch, so C=MN/g is always a 5-adic unit.

Let \(d=\gcd(M,N)\), \(g_0=\gcd(671,ab)\), \(h=H/d\), \(m=M/d\), and \(n=N/d\). The formula above is \(g=d^2g_0\), so the primitive product triple can be written uniformly as

\[
A_0=\frac{671h^2}{g_0},\qquad
B_0=\frac{3600}{d^2}\frac{ab}{g_0},\qquad
C_0=\frac{mn}{g_0}.
\]

Thus the two branches are:
- d=1: \((A_0,B_0,C_0)=(671H^2/g_0,\ 3600ab/g_0,\ MN/g_0)\).
- d=5: writing \(H=5h,M=5m,N=5n\), one has \((A_0,B_0,C_0)=(671h^2/g_0,\ 144ab/g_0,\ mn/g_0)\).

The product-Euclid parameters make the two cases more explicit. Write the primitive product triple as
\[
A/g=u^2-v^2,\qquad B/g=2uv,\qquad C/g=u^2+v^2,
\quad \gcd(u,v)=1.
\]
- If 5 | H, then v₅(g)=2, v₅(A/g)≥2, and B/g is a 5-adic unit. Hence u,v are units and u ≡ ±v mod 25.
- If 5 | ab, then v₅(g)=0, A/g is a unit, and v₅(B/g)=2+v₅(ab)≥3. Hence exactly one of u,v is divisible by 5, to valuation 2+v₅(ab).

This corrects the earlier coordinator shorthand g=gcd(671,ab), which is valid only in the branch 5 not dividing H. The explicit example in §23 is unaffected: H=12,930,961 is a 5-adic unit, so g=671 exactly. The q=11 and q=61 incidence lemmas in §§4 and 24 remain valid because the extra factor 25 is a unit at those primes.


## 30. Additional small-prime allocation between H and ab

The finite local analysis below 409 gives a further necessary allocation condition, distinct from the support theorem in §26. For

\[
p\in\{5,13,17,29,37,53\},
\]

a local solution with p not dividing ab must have p dividing H. Since gcd(H,ab)=1, each such prime is allocated to exactly one of H or ab. At p=5 the stronger conclusion is 25 | H whenever 5 does not divide ab.

For p in {5,13,29,37,53}, the only nonzero square T for which all four Lᵢ(T) are quadratic residues (zero allowed) is T=-1. The lifts are explicit: T=624=-1+5⁴ at p=5, and T=p²-1 for p in {13,29,37,53}. In each case T is a p-adic square, 1+T is a square, and the two remaining forms are p-adic squares; at p=5 their valuations are exactly 2 with square unit parts.

At p=17, the residue-compatible T values are 1 and -1. The T=-1 branch lifts via T=17²-1 and forces 17 | H. The T=1 branch does not lift: write T=1+17k. Since L₃(1)=L₄(1)=3842=17·226, square-lifting would require both valuations to be at least 2, hence

\[
5+15k\equiv0\pmod{17},\qquad
5+2k\equiv0\pmod{17}.
\]

The first requires k=11 mod 17 and the second k=6 mod 17, impossible. Thus every locally soluble p=17 unit branch has T=-1 and 17 | H.

Consequently any global solution must satisfy

\[
\boxed{
5\cdot13\cdot17\cdot29\cdot37\cdot53\mid H\,ab,
}
\]

with the sharper alternative 5 | ab or 25 | H at p=5. This does not force any of these primes individually into ab; it records a finite allocation constraint between the primitive hypotenuse and the two primitive legs. The checker verifies the residue lists and the p=17 lift incompatibility.


## 31. Explicit Kummer map from the D_H quotient to E_H

Let D_H be the genus-one quotient obtained by omitting H:

\[
M^2=3721a^2+121b^2,\qquad
N^2=121a^2+3721b^2.
\]

The rational point (a:b:M:N)=(0:1:11:61) identifies D_H with its Jacobian. On the chart ab≠0, put

\[
u=\frac{M-11b}{a},\qquad
v=\frac{22N(M-11b)}{a^2}.
\]

Using the first equation to eliminate a/b and the second to eliminate N gives the quartic model

\[
v^2=3721u^4-27633118u^2+3721^3.
\]

Set

\[
s=61^3=226981,\qquad
X=\frac{v+s}{u^2},\qquad
Z=u(X^2-3721).
\]

A direct substitution gives

\[
Z^2=(X^2-3721)(453962X-27633118).
\]

Now put x_c=453962X and y_c=453962Z, followed by

\[
x_c=4x_E+27633118,\qquad y_c=8y_E.
\]

The resulting Weierstrass equation is exactly

\[
E_H:\quad y_E^2=x_E(x_E-14641)(x_E+13831200),
\]

the model used by the exact Selmer computation in research/scripts/11_61_eh_exact_selmer_local.py.

The x-coordinate simplifies substantially. From
\[
(M-11b)(M+11b)=3721a^2
\]
one obtains

\[
\boxed{
x_E=
11\,\frac{1331M+226981N+13831200b}{M-11b}.
}
\]

For a positive nontrivial solution, a,b>0 and M>11b, so this chart and denominator are valid. Since the 2-isogeny Kummer map on E_H with kernel (0,0) sends a point P with x_E≠0 to the squareclass [x_E], the corresponding class is

\[
\boxed{
\alpha(P)=
[\,11(M-11b)(1331M+226981N+13831200b)\,]
\quad\text{in }\mathbb Q^\times/\mathbb Q^{\times2}.
}
\]

This is an explicit algebraic bridge from the D_H point to the E_H Kummer classes represented by 5, 22, and 110 in the exact Selmer computation. In the branch 5|H, one can already prove v₅(x_E)=1: write M=5m,N=5n; then m²+n²=3842(H/5)²≡0 mod25, so m+n is a 5-adic unit and v₅(M+N)=1. Since 1331≡226981≡6 and 13831200≡0 mod25, the numerator Q=1331M+226981N+13831200b satisfies Q≡6(M+N) mod25, while M−11b is a unit. The 5|ab branch parity remains open. No one of the three classes is selected or excluded here; independent algebraic review is requested before using the formula for a Selmer elimination.


## 32. Any positive global solution gives a non-torsion point on E_H

The E_H point in §31 has a particularly strong real inequality. For a,b,M,N>0,

\[
x_E=11\frac{1331M+226981N+13831200b}{M-11b}>14641,
\]

because M>11b and the numerator is strictly greater than 1331M.

The rational torsion subgroup of E_H is exactly \(\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z\). Indeed, the discriminant
\[
\Delta=16B^2(A^2-4B),\quad
A=13816559,\quad B=-202502599200,
\]
is nonzero modulo 7 and 13, and direct counting gives
\[
\#E_H(\mathbb F_7)=8,\qquad \#E_H(\mathbb F_{13})=16.
\]
The prime-to-p parts of reduction at these two good primes bound the full rational torsion order by 8. On the other hand, E_H has full rational 2-torsion, and
\[
Q=(464882,1729825922)\in E_H(\mathbb Q),\qquad
2Q=(14641,0).
\]
Thus it has at least 8 torsion points, proving the claim.

The torsion x-coordinates are
\[
0,\quad14641,\quad-13831200,\quad464882,\quad-435600.
\]
The positive global point has x_E>14641, so the only possible torsion x-coordinate is 464882. Under the inverse map of §31, x_E=464882 and y_E=±1729825922 give
\[
X=3963/61,\quad Z=\pm1859528/61,\quad u=\pm61,
\]
hence \(3721-u^2=0\), which is the boundary b=0 in the conic parametrization. The point x_E=14641 gives u=0 and a=0. All other torsion x-coordinates are nonpositive or below the strict lower bound. Therefore a positive solution with a,b>0 cannot map to a torsion point.

Consequently, any positive global solution gives a non-torsion E_H(Q) point with x_E>14641. The research journal already proves the rank interval 1≤rank(E_H/Q)≤3 (Entry 9); thus the implication rank≥1 is not a new lower bound. The new information is the explicit positive x-region and the exclusion of every torsion point from that region. The remaining elliptic task is to determine the exact rank and a saturated Mordell–Weil basis, then test the additional lift condition H²=a²+b² on the corresponding points. This is a necessary reduction, not a contradiction.


## 33. The branch 5 | H forces the E_H rank to be at least two

The exact E_H descent data in research/FIXED_RATIO_11_61_RESEARCH_JOURNAL.md Entry 10 give the known eight-element subgroup

\[
G_0=\{1,-1,3842,-3842,187,-187,2486,-2486\}
\subseteq\alpha_{E_H}(E_H(\mathbb Q)).
\]

The three generators are the classes of the explicit rational points
\[
(0,0),\quad (464882,1729825922),\quad
(-116875,459131750).
\]
Every class in G₀ has 5-adic valuation zero. The dual descent image is exactly trivial, as certified by the singleton dual survivor set in research/scripts/11_61_eh_exact_selmer_local.py.

The 2-isogeny rank formula is therefore
\[
|\alpha_{E_H}(E_H(\mathbb Q))|=2^{r(E_H)+2}.
\]
If r(E_H)=1, the image has size 8 and must equal G₀. But in the branch 5 | H, §31 proves v₅(x_E)=1, so the global point's Kummer class [x_E] is not in G₀. Hence this branch is impossible at rank one:

\[
\boxed{5\mid H\quad\Longrightarrow\quad r(E_H)\ge2.}
\]

Equivalently, in the exact 32-element first Selmer group, the Kummer class of a positive global lift in this branch must lie in one of the two nontrivial cosets represented by 5 or 110, not in G₀ or the coset represented by 22. This is a conditional rank restriction, not a contradiction: the existing interval is 1≤r(E_H)≤3, and ranks 2 or 3 remain open.


## 34. A genus-five fiber-product model in the Kummer parameter u

The extra lift condition H²=a²+b² has a simple expression in the same parameter u. Put
\[
t=\frac ab=\frac{22u}{3721-u^2},\qquad
m=\frac Mb=\frac{11(3721+u^2)}{3721-u^2},\qquad
n=\frac Nb=\frac{v}{3721-u^2}.
\]
If h=H/b and
\[
w=h(3721-u^2),
\]
then the condition h²=t²+1 is exactly
\[
w^2=(3721-u^2)^2+484u^2
=u^4-6958u^2+3721^2.
\]

Consequently the full common-lift curve is birational, on the positive chart, to the fiber product

\[
\mathcal C_{\rm K}:\quad
\begin{cases}
v^2=3721u^4-27633118u^2+3721^3,\\
w^2=u^4-6958u^2+3721^2.
\end{cases}
\]

Conversely, from a rational point (u,v,w) with 3721−u²≠0, the displayed formulas recover t,m,n,h and hence the normalized common-lift system. The two quartics are squarefree and have no common root (their polynomial gcd is 1), so this is a smooth biquadratic cover of the u-line with eight distinct branch points. Riemann–Hurwitz gives genus 5.

The positivity condition is especially simple:
\[
a,b,H,M,N>0\quad\Longrightarrow\quad 0<u<61,\quad v>0,\quad w>0.
\]
Indeed u=(M−11b)/a>0, and t=22u/(3721−u²)>0 forces u<61. Thus the original positive integer problem is equivalent to finding a rational point on \(\mathcal C_{\rm K}\) in this explicit real region, followed by clearing denominators.

The V₄ involutions give three explicit quotient curves. Flipping w gives the first quartic v²=f₁(u), whose Jacobian is E_H. Flipping v gives the second quartic w²=f₂(u), whose Jacobian has the model
\[
E_L:\quad y^2=(x^2-7442^2)(x-6958),
\]
via X=(w+3721)/u², Z=u(X²−1), x=7442X, y=7442Z. This E_L is Q-isomorphic to the already-known E_{MN}: y²=z(z−121)(z+3600), by z=(x−6958)/4 and y=8y_{MN}. Thus J(𝒞_K)∼E_H×E_{MN}×J(C₃). Flipping both signs gives the genus-three quotient
\[
C_3:\quad z^2=f_1(u)f_2(u),
\]
where f₁ and f₂ are the two quartics above. The standard V₄ quotient decomposition therefore gives a Q-isogeny
\[
J(\mathcal C_{\rm K})\sim E_H\times E_L\times J(C_3),
\]
with dimensions 1+1+3=5. The exact quartic-to-cubic substitutions for both genus-one quotients, the E_L\cong E_{MN} coordinate change, and the branch-locus checks are included in [the algebra audit](scripts/11_61_dh_eh_kummer_map_check.py).

This is an alternate genus-five model built directly from the D_H-to-E_H map. **A birational crosswalk to the Stoll/GJ model is now explicit**; see Section 13 of [the literature-route note](FIXED_RATIO_11_61_GENUS5_COVERING_LITERATURE_ROUTE.md). The two models are birational over Q to the same original diagonal curve, so their smooth projective models and Jacobians are Q-isomorphic. This removes the need for a separate isogeny/finite-index comparison. It does not itself compute the covering Selmer images or rational points.


## 35. A coupled mod-13 condition from the product-Euclid system

The product-Euclid equations from §34 give a nontrivial cross-prime restriction at \(p=13\). Recall
\[
d\in\{1,5\},\quad g_0\in\{1,11,61,671\},\quad
h=H/d,
\]
and the primitive Pythagorean parameters
\[
a=2rs,\qquad b=r^2-s^2,\qquad H=r^2+s^2.
\]
The coupled equations are
\[
\\begin{aligned}
u^2-v^2&=671h^2/g_0,\\
2uv&=3600ab/(d^2g_0),\\
u^2+v^2&=mn/g_0,\\
m^2+n^2&=3842h^2,\\
m^2-n^2&=(3600/d^2)(a^2-b^2).
\end{aligned}
\]
All denominators are units modulo 13 for the allowed \(d,g_0\). Reducing these equations modulo 13, with \(r,s\) not both zero, gives the exact dichotomy
\[
\boxed{
\begin{array}{ll}
g_0\in\{1,61\},\quad \left(\frac{g_0}{13}\right)=+1
&\Longrightarrow\quad 13\mid H,\quad 13\nmid ab,\\[2mm]
g_0\in\{11,671\},\quad \left(\frac{g_0}{13}\right)=-1
&\Longrightarrow\quad 13\mid ab,\quad 13\nmid H.
\end{array}}
\]
In the second line exactly one of \(a,b\) is zero modulo 13. The dichotomy is independent of whether \(d=1\) or \(d=5\).

The result is an exhaustive finite-field calculation, not a heuristic search: for each of the eight \((d,g_0)\) branches, the checker enumerates every
\((r,s,m,n,u,v)\in\mathbb F_{13}^6\) with \((r,s)\ne(0,0)\), retaining precisely those satisfying all five displayed equations. The exact survivor-pattern counts are:

| \(d\) | \(g_0\) | solution tuples | forced pattern |
|---:|---:|---:|---|
| 1 | 1 | 192 | \(13\mid H,\ 13\nmid ab\) |
| 1 | 11 | 384 | \(13\mid ab,\ 13\nmid H\) |
| 1 | 61 | 192 | \(13\mid H,\ 13\nmid ab\) |
| 1 | 671 | 384 | \(13\mid ab,\ 13\nmid H\) |
| 5 | 1 | 192 | \(13\mid H,\ 13\nmid ab\) |
| 5 | 11 | 384 | \(13\mid ab,\ 13\nmid H\) |
| 5 | 61 | 192 | \(13\mid H,\ 13\nmid ab\) |
| 5 | 671 | 384 | \(13\mid ab,\ 13\nmid H\) |

The exact standard-library checker is `scripts/11_61_product_euclid_mod13.py` (blob `13a51e3224ac1bc163341862b0618aa294910db5`). It checks all eight branches and verifies the displayed pattern counts. It does not impose the global coprimality/opposite-parity restrictions on \(u,v\), so it enumerates a superset of the reductions of genuine global solutions; the forced divisibility conclusions therefore remain necessary.

### 35.1 Symbolic Legendre-symbol proof of the dichotomy

The finite-field table admits a short hand proof. In \(\mathbb F_{13}\),
\[
3842=7,\quad 671=8,\quad 3600=-1,\quad -1\text{ is a square}.
\]
For \(d=1\), \(d^2=1\) and \(c:=3600/d^2=-1\). For \(d=5\), \(d^2=12=-1\) (also a square) and \(c=1\). In both cases \(c\) and \(d^2\) are squares, and \(h^2=(a^2+b^2)/d^2\).

**Case A: \(a,b\ne0\).** Normalize \(a=1\) and put \(t=b/a\in\mathbb F_{13}^{\times}\). The individual equations give
\[
(m^2,n^2)=
\begin{cases}
(3+4t^2,\ 4+3t^2),&d=1,\\
(-3-4t^2,\ -4-3t^2),&d=5.
\end{cases}
\]
Since \(-1\) is a square, the square tests are the same for both \(d\). The complete 12-value table is
\[
\begin{array}{c|c|c|c}
t&h^2&(m^2)_{d=1}&(n^2)_{d=1}\\\hline
1&2&7&7\\
2&5&6&3\\
3&10&0&5\\
4&4&2&0\\
5&0&12&1\\
6&11&4&8\\
7&11&4&8\\
8&0&12&1\\
9&4&2&0\\
10&10&0&5\\
11&5&6&3\\
12&2&7&7
\end{array}
\]
The nonzero squares are \(1,3,4,9,10,12\). Thus the only \(t\) for which \(h^2,m^2,n^2\) are all squares are \(t=5,8\), and then \(h=0\), so \(13\mid H\). At these \(t\),  \(m^2=12\), \(n^2=1\), hence \(mn\in\{\pm5,\pm8\}\), both nonsquares modulo 13. The product-Euclid equations give \(u^2=v^2=mn/(2g_0)\). Since \(\chi_{13}(5)=\chi_{13}(2)=-1\),
\[
\chi_{13}\!\left(\frac{mn}{2g_0}\right)=\chi_{13}(g_0).
\]
Therefore a solution with \(a,b\ne0\) exists only if \(g_0\) is a square modulo 13.

**Case B: \(a=0\) or \(b=0\).** Both cannot vanish because \((r,s)\ne(0,0)\). Suppose \(a=0,b\ne0\); then \(h^2=b^2/d^2\ne0\). The individual equations give
\[
(m^2,n^2)=
\begin{cases}
(4b^2,3b^2),&d=1,\\
(9b^2,10b^2),&d=5.
\end{cases}
\]
The product equation has \(2uv=0\), while \(u^2-v^2=8h^2/g_0\ne0\), so exactly one of \(u,v\) is zero and \(mn=\pm8h^2\). The nonzero one of \(u,v\) is a square root of \(\pm8h^2/g_0\); since \(-1\) and \(h^2\) are squares, this requires \(\chi_{13}(8/g_0)=1\). But \(\chi_{13}(8)=-1\), so \(g_0\) must be a nonsquare. The case b=0 is symmetric.

Thus square \(g_0\) forces Case A and h=0; nonsquare \(g_0\) forces Case B and exactly one of a,b zero. This proves the boxed dichotomy without relying on the exhaustive enumeration; the checker remains an independent exact audit of all eight branches.

**Application to the maximal-gcd survivor.** For \((r,s)=(2856,2185)\), \(g_0=671\), while
\[
(a,b,H)\equiv(5,2,4)\pmod{13}.
\]
The \(g_0=671\) branch requires \(13\mid ab\), so this candidate is excluded by the coupled mod-13 system. This gives a structural explanation for its earlier good-prime failure at 13.

**Boundary.** This does not eliminate the \(g_0=671\) branch: it forces \(13\mid ab\) there. Likewise, the other \(g_0\)-branches can satisfy \(13\mid H\). The result is a genuine cross-prime compatibility restriction linking the 11-part of \(g_0\) to the 13-adic allocation, but it is not a global contradiction or a proof of nonexistence.
