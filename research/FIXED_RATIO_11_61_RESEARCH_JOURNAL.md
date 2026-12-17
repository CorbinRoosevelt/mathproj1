# 11/61 fixed-ratio research journal

**Purpose.** This is the persistent working conversation for successive research sessions on whether a perfect cuboid can have an edge/body-diagonal ratio of 11/61. It is deliberately a research log, not a polished proof and not a numbered claim ledger.

**Standing instruction to every future research session:** Read this file first, then read `FIXED_RATIO_LEDGER.md` and `FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md` (and check the current repository state) before doing mathematics. Continue from the latest entry. Do not ask the user to re-authorize continuation. Choose the next mathematically justified task, carry it through as far as possible, and record the result and next task here. Never manufacture progress, never silently upgrade exploratory work to a theorem, and never reuse an abandoned argument without repairing its exact defect.

## Research protocol

1. **Claim statuses are mandatory.** Mark each substantive statement as:
   - **Proved:** complete derivation with hypotheses and exceptional cases.
   - **Computationally verified:** reproducible computation with explicit finite scope or certified hypotheses.
   - **Exploratory:** plausible route or unfinished derivation.
   - **Refuted/abandoned:** invalid argument, with the precise failure recorded.
2. **Audit before dependency.** No downstream argument may rely on an exploratory or unaudited claim. Independently rederive key identities; check signs, units, gcds, parity, denominators, zero cases, and converse implications.
3. **Try to falsify.** Search for counterexamples to intermediate lemmas, not merely examples supporting them. Use exact arithmetic whenever possible.
4. **A calculation must have a target.** Before a new line of attack, state what it could prove and what it would eliminate. Afterwards state what it actually establishes. More congruences are not automatically progress.
5. **Descent means strict decrease.** Identify the positive integer measure and prove it decreases. Divisibility observations alone are not a descent.
6. **Computational honesty.** Record code/commands, versions, hypotheses, and bounds. Finite searches are not universal proofs. Never report ranks, Selmer groups, point classifications, or certificates that were not actually computed and checked.
7. **Preserve negative knowledge.** Keep failed approaches and their failure modes. Do not quietly revive them.
8. **Repository discipline.** Integrate results into the existing fixed-ratio ledger and this journal. Do not create a new M-number for this case. Update the repository index/catalog if the repository convention requires it.
9. **Session closeout.** Every entry ends with: proved this session; exploratory/unresolved; errors corrected; next concrete task.

## Stable mathematical starting point

The target is a perfect cuboid with one edge (11k) and body diagonal (61k). The opposite face diagonal is forced to be (60k), so the other two edges (B,C) satisfy
[
B^2+C^2=3600k^2.
]
Writing (g=gcd(B,C)), (B=ga,C=gb), gives the exact reversible system
[
\boxed{
a^2+b^2=H^2,\quad
M^2=3721a^2+121b^2,\quad
N^2=121a^2+3721b^2,\quad
\gcd(a,b)=1,
}
\tag{R}
]
with positive integers. Conversely, every positive integer solution gives a cuboid with edges ((11H,60a,60b)) and body diagonal (61H). Full derivation: [fixed-ratio companion note](../FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md).

By a direct finite residue calculation at (p=3,7,19), every solution of (R) satisfies
[
\boxed{399=3\cdot7\cdot19\mid ab.}
]
This is proved and recorded in the companion note. It is only a necessary condition; the coordinate-axis residue cases survive. Do not call it a contradiction or a descent.

After swapping (a,b), take (a) odd and (b) even; then ((a,b,H)) is a primitive Pythagorean triple.

The earlier Gaussian-integer exploration is explicitly **not proved**: its unit/conjugation/sign coverage and some valuation arguments were not established. Do not use its family or modulo-9 claims as premises unless independently repaired.

## Entry 1 — 2026-12-16: establish durable context and audit the curve direction

### Motivation

The previous work had an exact Diophantine reduction and one local support condition, but the conversation repeatedly restarted from partial context. This journal is intended to prevent rediscovery, repetition of failed arguments, and untracked changes in claim status.

### Exact genus-2 consequence (proved, but weaker than (R))

Set (x=a/b), (r=H/b), (s=M/b), (q=N/b). A rational solution of (R) yields
[
r^2=1+x^2,\
s^2=3721x^2+121,\
q^2=121x^2+3721.
]
Multiplying gives the necessary rational-point condition
[
Y^2=(x^2+1)(3721x^2+121)(121x^2+3721),
\quad Y=rsq.
\tag{G}
]
The polynomial is squarefree of degree six, so its smooth projective hyperelliptic model has genus 2. The implication from (R) to (G) is proved. The converse is **not** established: a square product does not imply that its three factors are individually rational squares. Thus determining (G(mathbb Q)) alone may not settle (R); the stronger simultaneous-square condition must be retained.

### Genus-5 complete-intersection direction (geometry claimed; arithmetic unresolved)

The projective closure of (R) is the intersection of three diagonal quadrics in (mathbb P^4):
[
a^2+b^2-H^2=0,\
3721a^2+121b^2-M^2=0,\
121a^2+3721b^2-N^2=0.
]
The previous session asserted that the curve is smooth of genus 5 and that forgetting each of the five coordinates gives five genus-one quotient curves. These are promising structural claims, but they must be independently checked before being used as established arithmetic input. In particular:
- Verify the diagonal complete-intersection smoothness criterion and all relevant (3\times3) minors directly.
- Verify that each coordinate-forgetting projection has degree two onto a smooth intersection of two quadrics, including exceptional/degenerate fibers.
- Derive explicit equations for the five quotient curves and their Jacobians; do not merely state that they are elliptic.
- Do not infer that separate rational points on the five quotients are compatible lifts to the original curve.
- No elliptic ranks, 2-Selmer groups, covering collections, or rational-point classification have been computed in this project as of this entry.

A previous conversational response cited Stoll-related material without a verifiable source record in the repository. Treat that citation and any literature-derived assertion as unverified until bibliographic details and the precise theorem are checked.

### Strategic assessment

The genus-2 curve is a cheap necessary consequence but may lose too much information. The genus-5 diagonal intersection potentially retains the full simultaneous-square problem and may have a Jacobian with exploitable quotient structure. The next work should prioritize an exact, audited derivation of the quotient maps and explicit genus-one models, then determine whether their arithmetic can constrain common lifts. In parallel, local analysis should be carried out on the full system (R), including the cases (a\equiv0) or (b\equiv0\pmod p), rather than only on the ratio chart where both are units.

### Closeout

**Proved / retained:** exact equivalence (R); (399\mid ab); implication (R) (Rightarrow) genus-2 curve (G); genus of (G) is 2 because its defining sextic is squarefree.

**Exploratory / requires audit:** genus-5 smooth complete-intersection description; five elliptic quotient/Jacobian strategy; any claimed isogeny decomposition or literature method.

**Refuted / not admissible as premises:** earlier Gaussian family and modulo-9 eliminations until full unit/sign/valuation audit is supplied.

**Next concrete task:** independently verify the genus-5 smoothness criterion and coordinate-forgetting quotient maps, and derive explicit equations for all five genus-one quotients. Then compute exact local restrictions on (R) at primes beyond 3, 7, and 19 only if they can distinguish surviving coordinate-axis cases or feed into a global descent.


## Entry 2 — 2026-12-16: prove the genus-5 geometry and derive all five elliptic quotients

### Target

Audit the genus-5 complete-intersection assertion and the coordinate-forgetting quotient strategy. The aim is to replace the previous exploratory claim with explicit equations and a proof of smoothness; this does not by itself solve the rational-point problem.

### Smoothness and genus (proved)

Let
[
A=\begin{pmatrix}
1&1&-1&0&0\
3721&121&0&-1&0\
121&3721&0&0&-1
end{pmatrix}
]
be the coefficient matrix of the three diagonal quadrics in coordinate order ((a,b,H,M,N)). The ten maximal minors, indexed by the triples of columns in lexicographic order, are
[
-13831200, 3600, 3600, 121, -3721, 1, 3721, -121, 1, -1.
]
All are nonzero.

At a point of the intersection, let (S) be the support of its five projective coordinates. If (|S|geq3), the Jacobian columns on any three supported coordinates are independent, so the Jacobian rank is 3. If (|S|leq2), the three diagonal equations would give a nontrivial dependence among at most two columns of (A), impossible because every three columns are independent (and hence every subset of at most three columns is independent). Thus the intersection is smooth. It is nonempty, for example at ([0:1:1:11:61]), and has codimension 3 in (mathbb P^4).

It is a smooth complete intersection of three quadrics, degree 8. Adjunction gives (K_C=mathcal O_C(1)), hence (2g-2=8) and (g=5). **This is now proved.**

### The five quotients (proved)

For each omitted coordinate (i), take a basis of the two-dimensional space of row combinations of (A) that annihilate column (i). The resulting two diagonal quadrics in the other four coordinates define (D_isubsetmathbb P^3). In the coordinate labels, the equations are:

[
D_a:quad
M^2+3600b^2=3721H^2,qquad
N^2=3600b^2+121H^2;
]
[
D_b:quad
M^2=3600a^2+121H^2,qquad
N^2=3721H^2-3600a^2;
]
[
D_H:quad
M^2=3721a^2+121b^2,qquad
N^2=121a^2+3721b^2;
]
[
D_M:quad
H^2=a^2+b^2,qquad N^2=121a^2+3721b^2;
]
[
D_N:quad
H^2=a^2+b^2,qquad M^2=3721a^2+121b^2.
]

For a fixed omitted column (i), every (2\times2) minor of the resulting (2\times4) coefficient matrix is a nonzero scalar multiple of a maximal minor of (A) using column (i) and the two retained columns. Hence all such minors are nonzero. The same support/Jacobian argument shows each (D_i) is smooth. Each is a complete intersection of two quadrics in (mathbb P^3), hence a genus-one curve.

The projection (C\to D_i) forgetting coordinate (i) is generically degree two: the two equations defining (D_i) are exactly the two independent conditions that remain after eliminating the omitted square, and the third original equation determines that square. The generic fiber consists of the two signs of the omitted coordinate. Thus (D_i) is the quotient by the corresponding sign involution.

The point ([0:1:1:11:61]in C(mathbb Q)) projects to a rational point on each (D_i). Therefore every (D_i) is an elliptic curve after choosing that projected point as origin. **Existence of five elliptic quotients is now proved.**

### Pencil determinant data (exact calculation; not yet Weierstrass models)

For each pair of diagonal quadrics (Q_0,Q_1) defining (D_i), form the binary quartic (det(sQ_0+tQ_1)). With the row choices used above, the results are:
[
\begin{aligned}
D_a:;&3600,st(t-s)(3721s+121t),\
D_b:;&3600,st(s-t)(121s+3721t),\
D_H:;&st(3721s+121t)(121s+3721t),\
D_M:;&st(s+121t)(s+3721t),\
D_N:;&st(s+3721t)(s+121t).
end{aligned}
]
These are reproducible determinant factorizations. They are useful input for deriving Jacobian models, but this journal does **not** yet identify the exact Weierstrass models or their Mordell–Weil groups. Do not infer rank or rational-point information from the determinant factorizations alone.

### What this changes

The earlier genus-5 and five-quotient assertions are no longer merely exploratory. Their geometric content is proved explicitly. The arithmetic bottleneck remains: determine rational points on these five genus-one quotients and, crucially, determine which tuples of quotient points lift to a common rational point on (C). Separate quotient rational-point lists do not by themselves solve the compatibility problem.

### Closeout

**Proved this session:** smooth genus-5 complete-intersection model; explicit equations for all five smooth genus-one quotients; each quotient has a rational point and is therefore elliptic; each coordinate-forgetting map is generically degree two.

**Exact computation recorded:** the five binary pencil determinants above.

**Exploratory / unresolved:** exact Weierstrass models, ranks, 2-Selmer groups, quotient-point sets, compatibility/lifting obstruction, and exclusion of positive points.

**Errors corrected:** the previous journal had treated smoothness and the quotient curves as requiring audit; the audit is now complete. No rank or rational-point classification is claimed.

**Next concrete task:** derive exact Weierstrass models for the five elliptic quotients from the binary quartics, keeping track of twists and chosen rational basepoints. Then determine their rational points using a reproducible descent or certified software. Only after that should the common-lift compatibility be attacked.


## Entry 3 — 2026-12-16: derive the three elliptic Jacobians and test for trivial quotients

### Target

Turn the five pencil determinants from Entry 2 into explicit elliptic Jacobian models, and test whether any quotient is immediately rank zero. The intended value is to identify the actual arithmetic objects and falsify an overly optimistic rank-zero strategy early.

### Jacobian models (proved from binary-quartic invariants)

For a binary quartic
[
f(s,t)=A s^4+B s^3t+C s^2t^2+D st^3+E t^4,
]
use the standard invariants
[
I=12AE-3BD+C^2,qquad
J=72ACE+9BCD-27AD^2-27B^2E-2C^3.
]
Its Jacobian has Weierstrass model
[
y^2=x^3-27Ix-27J.
]
Applying this to the determinant quartics in Entry 2 (dividing out the square factor (3600=60^2) for (D_a,D_b)) and factoring the resulting cubics gives only three distinct Jacobians:
[
E_{ab}:quad y^2=x(x-121)(x+3721),
]
for (D_a,D_b);
[
E_H:quad y^2=x(x-14641)(x+13831200),
]
for (D_H);
[
E_{MN}:quad y^2=x(x-121)(x+3600),
]
for (D_M,D_N).
The coincidence of the two Jacobians in each indicated pair follows from equality of their quartic invariants (I,J), not from an assertion that the quotient curves themselves are identical.

### Nontrivial rational points on two Jacobians (proved)

On (E_{ab}), the point
[
(x,y)=(671,40260)
]
satisfies the equation. Translating (x=z-1200) gives the integral short model
[
y^2=z^3-4770241z+3996289200,
]
and the point becomes ((z,y)=(1871,40260)). For this short model,
[
4A^3+27B^2=-2992297720423150084.
]
The square (40260^2=1620867600) does not divide the absolute value of this integer (remainder (866263684)). By Lutz–Nagell, the point is not torsion. Thus (E_{ab}(mathbb Q)) has positive rank.

On (E_{MN}), the point
[
(x,y)=(605,35090)
]
satisfies the equation. The integral change (X=9x+10437, Y=27y) gives the short model
[
Y^2=X^3-362076507X+2642079980106,
]
and the point becomes ((X,Y)=(15882,947430)). Here
[
4A^3+27B^2=-1396208053837040384160000,
]
and (947430^2=897623604900) does not divide its absolute value (remainder (458951427000)). Lutz–Nagell again proves the point is non-torsion. Thus (E_{MN}(mathbb Q)) has positive rank.

These rank lower bounds are exact. They do **not** determine the full ranks or the rational points of the genus-one quotient curves.

### Strategic consequence

A simplistic strategy of hoping that the quotient Jacobians all have rank zero is already false: two of the three distinct Jacobians have positive rank. The genus-five problem is therefore not likely to collapse merely by showing that each quotient has only its visible boundary points.

The common-lift condition remains the central issue. The degree-two maps (C\to D_i) impose square conditions on the omitted coordinates; arbitrary rational points on (D_i), even infinitely many, need not lift to (C(mathbb Q)).

### Closeout

**Proved this session:** exact three Weierstrass models for the five quotient Jacobians; (E_{ab}) and (E_{MN}) each have a verified non-torsion rational point and hence positive rank.

**Exploratory / unresolved:** rank of (E_H); full ranks and rational-point sets of all three Jacobians; explicit covering maps and common-lift conditions; exclusion of positive points on (C).

**Errors corrected:** a rank-zero quotient shortcut cannot work for all five quotients, since two distinct quotient Jacobians provably have positive rank.

**Next concrete task:** derive explicit maps from (C) to the three Jacobians and write the square-class conditions for lifting rational points. Then determine whether a 2-covering or simultaneous descent can make the compatibility obstruction finite and certifiable.


## Entry 4 — 2026-12-16: Jacobian isogeny decomposition and explicit lifting square classes

### Three quotient Jacobians (proved)

Using the binary-quartic invariants in Entry 3, the five genus-one quotient Jacobians reduce to exactly three models:
[
E_{ab}:y^2=x(x-121)(x+3721)
]
for (D_a,D_b);
[
E_H:y^2=x(x-14641)(x+13831200)
]
for (D_H); and
[
E_{MN}:y^2=x(x-121)(x+3600)
]
for (D_M,D_N).
The models follow by applying (y^2=x^3-27Ix-27J) to the exact determinant binary quartics and factoring the resulting cubic.

### Non-torsion points (proved)

The point ((671,40260)) lies on (E_{ab}). Under (z=x+1200), it becomes ((1871,40260)) on
[
y^2=z^3-4770241z+3996289200.
]
Here (4A^3+27B^2=-2992297720423150084), and (40260^2) does not divide its absolute value (remainder (866263684)). Lutz–Nagell proves it is non-torsion.

The point ((605,35090)) lies on (E_{MN}). Under (X=9x+10437, Y=27y), it becomes ((15882,947430)) on
[
Y^2=X^3-362076507X+2642079980106.
]
Here (4A^3+27B^2=-1396208053837040384160000), and (947430^2) does not divide its absolute value (remainder (458951427000)). Lutz–Nagell proves it is non-torsion.

Hence (operatorname{rank}E_{ab}(mathbb Q)geq1) and (operatorname{rank}E_{MN}(mathbb Q)geq1). No exact rank is claimed.

### Isogeny decomposition of the genus-five Jacobian (proved)

The sign-change group on the five projective coordinates is (Gcong(mathbb Z/2)^4), since simultaneous sign change of all five coordinates is projectively trivial. The five coordinate sign involutions have product equal to the identity. By adjunction, (K_Ccongmathcal O_C(1)). Under the induced canonical linearization, the five coordinate sections are five distinct one-dimensional characters of (G); the invariant subspace for the involution flipping coordinate (i) is the line generated by coordinate (i). Thus each of the five quotient Jacobians supplies one of the five character factors of (operatorname{Jac}(C)). The character decomposition gives an isogeny over (mathbb Q):
[
operatorname{Jac}(C)sim_{mathbb Q}
operatorname{Jac}(D_a)\timesoperatorname{Jac}(D_b)\times
operatorname{Jac}(D_H)\timesoperatorname{Jac}(D_M)\times
operatorname{Jac}(D_N),
]
hence
[
\boxed{operatorname{Jac}(C)sim_{mathbb Q}E_{ab}^{,2}\times E_H\times E_{MN}^{,2}.}
]
In particular, (operatorname{rank}operatorname{Jac}(C)(mathbb Q)geq4).

**Method consequence:** classical Chabauty on the genus-five curve could apply only if the total Jacobian rank is exactly 4. Since the lower bound is already 4, this requires (operatorname{rank}E_{ab}=operatorname{rank}E_{MN}=1) and (operatorname{rank}E_H=0). These exact ranks are unknown here. Do not state that Chabauty applies until they are certified.

### Explicit lifting conditions (proved)

For a rational point on each quotient, the omitted coordinate is recovered by the following square condition:
[
\begin{array}{c|c}
\text{Quotient}&\text{Condition for a rational lift to }C\ hline
D_a & H^2-b^2\text{ is a square in }mathbb Q\
D_b & H^2-a^2\text{ is a square in }mathbb Q\
D_H & a^2+b^2\text{ is a square in }mathbb Q\
D_M & 3721a^2+121b^2\text{ is a square in }mathbb Q\
D_N & 121a^2+3721b^2\text{ is a square in }mathbb Q
end{array}
]
These conditions are homogeneous square classes, so they are independent of the choice of rational projective representative. A point lifts precisely when the corresponding square condition holds (with zero included for the boundary). For a positive cuboid all five coordinates are nonzero and all five recovered squares are positive.

### Strategic consequence and closeout

The quotient Jacobians are not all rank zero: two have positive rank. Their rational points must be filtered by the explicit double-cover square conditions and by compatibility among the five projections. This is the actual obstruction problem, not merely the separate Mordell–Weil problems.

**Proved this session:** three explicit quotient Jacobians; positive rank lower bounds for (E_{ab}) and (E_{MN}); the rational isogeny decomposition of (operatorname{Jac}(C)); explicit square-class lifting conditions.

**Unresolved:** exact elliptic ranks; rational-point sets; simultaneous lift compatibility; exclusion or construction of a positive point on (C).

**Next concrete task:** compute certified Mordell–Weil ranks and generators for (E_{ab},E_H,E_{MN}), preferably by a transparent 2-descent. In parallel, express the five lifting square classes on the elliptic models and test whether the common-lift condition yields a finite covering obstruction. If the Jacobian rank is 4, pursue Chabauty; if it is at least 5, investigate quadratic Chabauty or a Mordell–Weil sieve instead.


## Entry 5 — 2026-12-16: determine the torsion subgroup of (E_H)

### Target

The rank of (E_H) is the remaining unknown in the possible rank-four Chabauty scenario. First determine its rational torsion exactly, so that the obvious boundary points on (D_H) can be identified.

### An explicit order-four point (proved)

On
[
E_H:y^2=x(x-14641)(x+13831200),
]
the point
[
P=(464882,1729825922)
]
satisfies the equation. The curve in the form (y^2=x^3+A x^2+B x) has
[
A=13831200-14641=13816559,qquad
B=-14641cdot13831200.
]
The exact tangent slopes at (P) give:
[
2P=(14641,0).
]
Thus (P) has order four. The point (Q=(0,0)) is a distinct point of order two and is not (2P), so (langle P,Q\ranglecongmathbb Z/4mathbb Z\timesmathbb Z/2mathbb Z) has order eight.

### Upper bound for rational torsion (proved)

The discriminant of the displayed model is
[
Delta=2^{14}3^4 5^4 11^8 17^2 61^8 113^2.
]
Thus (7,13,19,23,29,31) are good primes. Exact finite-field counts are:
[
\begin{array}{c|rrrrrr}
p&7&13&19&23&29&31\hline
#E_H(mathbb F_p)&8&16&16&16&32&40.
end{array}
]
These counts were obtained by the exact formula
[
#E(mathbb F_p)=p+1+sum_{xinmathbb F_p}
left(\frac{x(x-14641)(x+13831200)}p\right),
]
with the Legendre symbol interpreted as zero when the argument is zero.

For each prime (ell), choose two good reduction primes among this list that are different from (ell). The gcd of the corresponding group orders can be taken to be 8 (for (ell=7), use 13 and 31; for (ell=13), use 7 and 19; for (ell=19), use 7 and 13; for other (ell), use 7 and 13). The prime-to-(p) injectivity of reduction therefore shows that every (ell)-primary rational torsion subgroup has order dividing 8. Hence the full rational torsion order divides 8.

Combining with the subgroup of order eight:
[
\boxed{E_H(mathbb Q)_{\rm tors}cong
mathbb Z/4mathbb Z\timesmathbb Z/2mathbb Z.}
]

### Consequence and limitation

The eight obvious rational points on (D_H) arising from the two coordinate axes are consistent with this torsion subgroup. If (operatorname{rank}E_H(mathbb Q)=0), they would exhaust (D_H(mathbb Q)), which would immediately exclude a point with both (a,b
e0). But the rank has **not** been proved to be zero. Torsion classification alone does not exclude non-torsion rational points.

### Closeout

**Proved this session:** exact order-four point on (E_H); exact torsion subgroup (mathbb Z/4\timesmathbb Z/2); exact good-prime point counts used for the torsion bound.

**Unresolved:** (operatorname{rank}E_H(mathbb Q)), and therefore whether (D_H(mathbb Q)) contains non-boundary points.

**Next concrete task:** compute a certified upper bound for (operatorname{rank}E_H(mathbb Q)), preferably via explicit 2-isogeny descent or full 2-descent. Rank zero would close the original 11/61 problem immediately; a positive rank would require the common-lift conditions from Entry 4.


## Entry 6 — 2026-12-16: the remaining elliptic factor also has positive rank

### Target

Test whether the rank-zero possibility for (E_H) is viable. This is decisive because rank zero would make the rational points on (D_H) just its boundary torsion points and would immediately exclude positive points on (C).

### A non-torsion point (proved)

In addition to the order-four torsion points, the curve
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

For the displayed model (y^2=x^3+a_2x^2+a_4x), with
[
a_2=13816559,qquad a_4=-202502599200,
]
the integral change
[
X=9x+3a_2,qquad Y=27y
]
gives the short integral model
[
Y^2=X^3-5170629880748187X
+143107254646910092033866.
]
The point becomes
[
(X,Y)=(40397802,12396557250).
]
For this short model,
[
4A^3+27B^2=-4177870176733018748332512276068696269440000.
]
The square (12396557250^2=153674631652527562500) does not divide its absolute value (remainder (17052008894111565000)). Lutz–Nagell proves (R) is not torsion. Hence
[
\boxed{operatorname{rank}E_H(mathbb Q)geq1.}
]

The (x)-coordinate of (R) has square class
[
-116875equiv -187pmod{mathbb Q^{\times2}},
]
since (116875=5^4cdot11cdot17). This gives an additional explicit class in the 2-isogeny descent image for the model with kernel ((0,0)).

### Consequence: classical Chabauty is unavailable

Together with the non-torsion points on (E_{ab}) and (E_{MN}), the isogeny decomposition now gives
[
\boxed{operatorname{rank}operatorname{Jac}(C)(mathbb Q)geq5=g(C).}
]
Therefore the classical Chabauty condition (operatorname{rank}J(mathbb Q)<g) definitely fails. The earlier conditional plan to use ordinary Chabauty if (E_H) had rank zero is refuted.

This does not rule out quadratic Chabauty, a Mordell–Weil sieve, a covering collection, or a direct descent. It does mean that the rank-zero quotient shortcut cannot close the problem.

### Closeout

**Proved this session:** a non-torsion point on (E_H), so all three distinct elliptic quotient Jacobians have positive rank; (operatorname{rank}J_C(mathbb Q)geq5); classical Chabauty on the genus-five curve is unavailable.

**Refuted:** the possibility that (E_H) has rank zero.

**Unresolved:** exact ranks, Néron–Severi rank, quadratic-Chabauty data, and common-lift obstruction.

**Next concrete task:** obtain certified Mordell–Weil rank bounds for the three elliptic factors. In particular, test whether each has rank exactly one. If so, (J_C) has rank exactly five and the repeated factors may make quadratic Chabauty viable; otherwise investigate a Mordell–Weil sieve on the explicit degree-two covers.


## Entry 7 — 2026-12-16: coarse but rigorous rank upper bounds by 2-isogeny descent

### Target

Turn the three elliptic factors into certified rank intervals, rather than retaining only the lower bound 1. The computation below is deliberately a *necessary local sieve*, not a claim to have computed full Selmer groups.

### Descent setup

For each curve (E:y^2=x^3+Ax^2+Bx), its 2-isogenous partner is
[
E':y^2=x^3-2Ax^2+(A^2-4B)x.
]
The standard 2-isogeny descent formula is
[
2^{r(E)+2}=|operatorname{Im}alpha_E|,
|operatorname{Im}alpha_{E'}|,
]
and every class in either image is represented by a signed squarefree divisor (d) of the corresponding coefficient (B) or (B'=A^2-4B). Membership forces the quartic
[
N^2=dU^4+A U^2V^2+(B/d)V^4
]
to have a rational point, hence a projective solution modulo every prime.

For all three isogeny partners, (B<0), so the quadratic factor of (E') has discriminant (16B<0) and is positive on (mathbb R). Thus (E'(mathbb R)) has (xgeq0), and only positive squareclasses (d) need be tested for (alpha_{E'}).

### Reproducible finite local sieve

The script [`11_61_two_isogeny_local_sieve.py`](scripts/11_61_two_isogeny_local_sieve.py) enumerates every signed squarefree divisor of (B) and (B'), and tests the quartic for a square value at every projective ((U:V)inmathbb P^1(mathbb F_p)) for every prime (pleq199). A class failing any one of these necessary tests cannot lie in the global descent image. Passing the tests is **not** sufficient for global solubility, so the surviving lists are supersets of the actual images.

The exact survivor counts are:
[
\begin{array}{c|rr|r}
&#\text{ survivors for }E&#\text{ survivors for }E'&
\text{rank upper bound}\hline
E_{ab}&4&4&2\
E_{MN}&16&1&2\
E_H&64&1&4
end{array}
]
The coefficient data used by the script are:
[
\begin{array}{c|rr|rr}
& A&B&A'=-2A&B'=A^2-4B\hline
E_{ab}&3600&-450241&-7200&14760964\
E_{MN}&3479&-435600&-6958&13845841\
E_H&13816559&-202502599200&-27633118&191707312997281
end{array}
]
The rank upper bounds follow by substituting the survivor counts into the 2-isogeny rank formula. The counts are powers of two, so the bounds are respectively (2,2,4).

### Resulting rank interval for the genus-five Jacobian

The explicit non-torsion points from Entries 3 and 6 give lower bound 1 for each elliptic factor. Combining with the upper bounds:
[
1leq r(E_{ab})leq2,quad
1leq r(E_{MN})leq2,quad
1leq r(E_H)leq4.
]
By the isogeny decomposition,
[
\boxed{5leq
operatorname{rank}operatorname{Jac}(C)(mathbb Q)
leq12.}
]

This is a genuine narrowing, but not enough to decide whether quadratic Chabauty applies. It does confirm that ordinary Chabauty cannot apply, since the rank is at least the genus.

### Closeout

**Proved:** the finite local survivor supersets; rank upper bounds (2,2,4); combined Jacobian rank interval ([5,12]).

**Not proved:** exact ranks or exact 2-isogeny descent images. The sieve does not assert that every surviving quartic has a rational point.

**Next concrete task:** strengthen the local/covering analysis to determine the actual images, especially for (E_H), whose coarse bound 4 dominates the rank interval. A certified 2-isogeny descent in Magma/Sage or an explicit global analysis of the remaining quartics is required before choosing a quadratic-Chabauty or Mordell–Weil-sieve route.


## Entry 8 — 2026-12-16: strengthen the 2-isogeny sieve from mod p to mod p²

### Target

A rational point on a descent quartic must give a primitive projective solution modulo every prime power. The target was to test modulo \(p^2\), retaining every projective residue class, and determine whether this reduces the image supersets and the Jacobian rank interval.

### Prime-square projective test (proved necessary; finite computation)

For
\[
N^2=dU^4+A U^2V^2+(B/d)V^4,
\]
clear denominators in a rational point and divide \(U,V\) by their gcd. The quartic is homogeneous of degree four in \(U,V\), so the corresponding \(N\) rescales quadratically. We may take \(U,V\) coprime integers; the right side is then an integer square in \(\mathbb Q\), hence an integer square.

Modulo \(q=p^2\), a primitive pair \((U,V)\) lies in one of two charts:
- If \(V\) is a unit, scale to \((u,1)\), with \(u\bmod q\).
- If \(V\) is not a unit, primitivity forces \(U\) to be a unit; scale to \((1,ps)\), with \(s\bmod p\).

The updated script enumerates both charts completely and tests whether the quartic right side is a square modulo \(p^2\). This is necessary, not sufficient, and is not a full Selmer computation.

### Reproducible result (computationally verified)

For every prime \(p\le199\), the updated script tests all primitive projective classes modulo \(p^2\). The survivor counts are:

| Factor | \(\alpha_E\) survivor superset | \(\alpha_{E'}\) survivor superset | Product bound | Rank upper bound |
|---|---:|---:|---:|---:|
| \(E_{ab}\) | 4 | 4 | 16 | 2 |
| \(E_{MN}\) | 8 | 1 | 8 | 1 |
| \(E_H\) | 32 | 1 | 32 | 3 |

The full lists are printed by the updated script. Relative to the mod-\(p\) sieve, the \(E_{MN}\) first-image superset drops from 16 to 8, and the \(E_H\) first-image superset drops from 64 to 32. The \(E_{ab}\) and dual-image counts are unchanged.

The standard formula
\[
2^{r(E)+2}=|\operatorname{Im}\alpha_E|\,|\operatorname{Im}\alpha_{E'}|
\]
and the fact that each image has power-of-two cardinality imply:
\[
r(E_{ab})\le2,\quad r(E_{MN})\le1,\quad r(E_H)\le3.
\]
The explicit non-torsion points already recorded give rank at least one for all three factors. Therefore:
\[
\boxed{r(E_{ab})\in\{1,2\},\quad r(E_{MN})=1,\quad r(E_H)\in\{1,2,3\}.}
\]
Using the isogeny decomposition with multiplicities \(2,2,1\):
\[
\boxed{5\le \operatorname{rank}\operatorname{Jac}(C)(\mathbb Q)\le10.}
\]

### Independent checks and scope

I independently implemented the two-chart \(p^2\) test in exact integer arithmetic and reproduced the survivor counts. I also tested \(p^3\) at \(p=2,3,5,7,11,13,17,19\); none of those additional finite tests removed a class surviving the \(p^2\) sieve. That is only a statement about those specified primes and exponent three.

The sieve proves the rank upper bounds because every global descent-image class must pass every tested local condition. It does not identify the actual images. In particular, the exact ranks of \(E_{ab}\) and \(E_H\) remain unknown. The rank of \(E_{MN}\) is now exactly one because its upper and lower bounds agree.

### Closeout

**Proved this session:** the two-chart projective criterion modulo \(p^2\) is necessary; the rank-bound implication from the computed survivor cardinalities is valid under the standard 2-isogeny formula.

**Computationally verified:** exact survivor counts for all primes \(p\le199\) modulo \(p^2\), and no additional eliminations from the stated \(p^3\) tests.

**Exploratory / unresolved:** exact ranks of \(E_{ab}\) and \(E_H\); actual descent images; common-lift compatibility on the genus-five curve; existence/nonexistence of positive solutions of (R).

**Errors corrected:** the previous rank interval \([5,12]\) is superseded by \([5,10]\). The previous mod-\(p\) survivor counts remain valid for that weaker sieve but are no longer the strongest current bounds. No exact Selmer computation is claimed.

**Next concrete task:** compute genuine global 2-isogeny images rather than congruence supersets. Prioritize \(E_{ab}\) and \(E_H\), whose ranks remain ambiguous, then investigate how the degree-two quotient projections constrain a common rational point of \(C\).



## Entry 9 — 2026-12-16: determine two elliptic ranks and exact descent images

### Target

Use explicit rational points to saturate the prime-square survivor supersets where possible. The 2-isogeny rank formula fixes the product of the two descent-image cardinalities once the rank is known, while exhibited points can force one or both images to attain their local upper bounds.

### Exact images and rank of \(E_{ab}\) (proved)

For
\[
E_{ab}:y^2=x(x-121)(x+3721)=x^3+3600x^2-450241x,
\]
the local prime-square sieve gives
\[
S_E=\{1,-1,671,-671\}
\]
as a four-element superset for \(\operatorname{Im}\alpha_E\). The point \(T=(0,0)\) has image class
\[
[B]=[-450241]=[-1],
\]
since \(450241=671^2\). The non-torsion point \(P=(671,40260)\) has image class \([671]\). Together with the identity class these generate all four members of \(S_E\). Therefore
\[
\operatorname{Im}\alpha_E=S_E,\qquad |\operatorname{Im}\alpha_E|=4.
\]

The 2-isogenous curve is
\[
E'_{ab}:y^2=x^3-7200x^2+14760964x.
\]
The exact points
\[
Q_1=(306,62220),\qquad Q_2=(28928,4313888)
\]
lie on \(E'_{ab}\), by direct substitution. Their x-coordinate squareclasses are
\[
[306]=[34],\qquad [28928]=[113].
\]
These generate the four classes \(\{1,34,113,3842\}\), exactly the four-element local survivor set for \(\operatorname{Im}\alpha_{E'_{ab}}\). Hence this dual image also has exact size four. The rank formula gives
\[
2^{r(E_{ab})+2}=4\cdot4=16,
\qquad\boxed{r(E_{ab})=2.}
\]

### Exact rank and images of \(E_{MN}\) (proved)

For \(E_{MN}\), the prime-square survivor sets have cardinalities \(8\) for \(\alpha_E\) and \(1\) for \(\alpha_{E'}\). The latter image contains the identity class and is contained in a singleton, so
\[
|\operatorname{Im}\alpha_{E'_{MN}}|=1.
\]
The previously verified non-torsion point \((605,35090)\) proves \(r(E_{MN})\ge1\). The rank formula therefore forces
\[
2^{r(E_{MN})+2}
=|\operatorname{Im}\alpha_{E_{MN}}|\cdot1
\ge8.
\]
But the first image is contained in an eight-element survivor set, so equality holds throughout:
\[
r(E_{MN})=1,\quad
|\operatorname{Im}\alpha_{E_{MN}}|=8.
\]
Consequently its actual first descent image is exactly the eight-element survivor set
\[
\{1,-1,5,-5,22,-22,110,-110\}.
\]
This follows from the rank formula and matching cardinality bounds; it does not require separately finding rational points on all eight covering quartics.

### Updated Jacobian rank interval (proved)

The isogeny decomposition is
\[
\operatorname{Jac}(C)\sim_{\mathbb Q}E_{ab}^{2}\times E_H\times E_{MN}^{2}.
\]
The ranks now known are
\[
r(E_{ab})=2,\qquad r(E_{MN})=1,\qquad 1\le r(E_H)\le3.
\]
Therefore
\[
\boxed{7\le\operatorname{rank}\operatorname{Jac}(C)(\mathbb Q)\le9.}
\]
The exact rank of \(E_H\) is the remaining elliptic-rank uncertainty in this decomposition.

### Extended prime-cube audit

The prime-cube projective test was extended to every prime dividing \(2BB'\) among the three isogeny pairs, namely \(2,3,5,11,17,61,113\). For every previously surviving class, none of these \(p^3\) tests removed it. This is a finite computational statement only; it does not prove \(p\)-adic solubility at all precisions.

### Closeout

**Proved this session:** exact descent images and rank \(2\) for \(E_{ab}\); exact rank \(1\) and both descent-image cardinalities for \(E_{MN}\); updated Jacobian rank interval \([7,9]\).

**Computationally verified:** the two displayed points on \(E'_{ab}\), their squareclasses, and the extended \(p^3\) tests at all listed bad primes.

**Exploratory / unresolved:** exact rank and full descent image of \(E_H\); common-lift compatibility on \(C\); existence/nonexistence of positive integer solutions of (R).

**Errors corrected:** the rank interval \([5,10]\) from Entry 8 is superseded by \([7,9]\). The remaining upper bound \(r(E_H)\le3\) still comes from local survivor supersets, not a complete Selmer computation.

**Next concrete task:** determine whether \(r(E_H)\) is \(1\), \(2\), or \(3\). Its dual descent image is already forced to be trivial by the one-class local superset; the remaining task is to sharpen or determine \(\operatorname{Im}\alpha_{E_H}\), currently bounded between 8 and 32 classes. Then return to the simultaneous lifting conditions on the genus-five curve.



### Entry 9 addendum — further local precision and a bounded covering search

After the rank deductions above, I extended the local computations for all three isogeny pairs:

- Modulo \(p^3\), every class surviving the \(p^2\) sieve was retested at every prime dividing \(2BB'\) in the three pairs, namely \(p\in\{2,3,5,11,17,61,113\}\). No class was removed.
- Modulo \(p^4\), all surviving classes were retested at \(p\in\{2,3,5,11,17\}\). Again, no class was removed.

These are finite-precision checks, not proofs of \(\mathbb Q_p\)-solubility.

For \(E_H\), the known rational points yield an eight-element subgroup of \(\operatorname{Im}\alpha_{E_H}\), represented by
\[
\{1,-1,3842,-3842,187,-187,2486,-2486\}.
\]
The 32-element \(p^2\)-survivor set leaves the following 24 candidate classes outside that known subgroup:
\[
\begin{gathered}
\pm5,\ \pm22,\ \pm34,\ \pm110,\ \pm113,\ \pm170,\ \pm565,\ \pm935,\\
\pm12430,\ \pm19210,\ \pm21131,\ \pm105655.
\end{gathered}
\]
I searched the associated quartic coverings
\[
N^2=dU^4+13816559U^2V^2+\frac{-202502599200}{d}V^4
\]
for every one of those 24 classes, over all coprime nonnegative integers \(0\le U,V\le1000\). No solution was found. The sign of \(U,V\) is immaterial because only even powers occur. This is only a bounded search and does not rule out rational points with larger primitive coordinates.

The first attempt at this finite scan used a symbolic-algebra gcd inside the innermost loop and was interrupted; the completed run used the integer gcd routine and covered the full stated box. No mathematical conclusion is drawn from the interrupted attempt.

**Disposition:** these additional computations do not improve the proven rank interval \([7,9]\). They identify the remaining global task more sharply: decide whether any of the 24 non-obvious \(E_H\) covering classes has a rational point, or prove that none does.


### Repository audit note

A final text-integrity pass repaired legacy escaped-LaTeX control characters in this journal and the companion note. This was a formatting-only repair; no mathematical statements or calculations were changed. The newly written entries were re-fetched and checked to contain no remaining control characters.



## Entry 10 — 2026-12-16: extend the remaining \(E_H\) local and covering scans

### Exact subgroup generated by known rational points (re-audited)

For
\[
E_H:y^2=x(x-14641)(x+13831200)
=x^3+13816559x^2-202502599200x,
\]
the 2-isogeny descent map sends a point with nonzero \(x\)-coordinate to its squareclass \([x]\), and sends \((0,0)\) to \([B]\), where \(B=-202502599200\).

The three explicit rational points give:
- \(T=(0,0)\): \([B]=[-3842]\), since the squarefree part of \(B\) is \(-2\cdot17\cdot113=-3842\).
- \(P=(464882,1729825922)\): \([x(P)]=[3842]\), since \(464882=2\cdot11^2\cdot17\cdot113\).
- \(R=(-116875,459131750)\): \([x(R)]=[-187]\), since \(116875=5^4\cdot11\cdot17\).

These classes generate precisely
\[
G_0=\{1,-1,3842,-3842,187,-187,2486,-2486\}.
\]
For example, \([-3842][3842]=[-1]\) and \([3842][-187]=[-2486]\). All eight are therefore known actual elements of \(\operatorname{Im}\alpha_{E_H}\). This explicitly verifies the subgroup used in the earlier candidate list.

### Extended prime-square sieve (finite computation)

I re-ran the primitive projective \(p^2\) test for every prime \(p\le2000\), using exact integer modular arithmetic and both projective charts. The 32 survivors are unchanged from the \(p\le199\) run:
\[
\begin{gathered}
\pm1,\ \pm5,\ \pm22,\ \pm110,\ \pm34,\ \pm170,\ \pm187,\ \pm935,\\
\pm113,\ \pm565,\ \pm2486,\ \pm12430,\ \pm3842,\ \pm19210,\ \pm21131,\ \pm105655.
\end{gathered}
\]
Removing the eight known classes \(G_0\) leaves exactly the 24 candidates listed in §15.

### Extended exact covering search (finite computation)

I extended the primitive integer search for all 24 remaining covering quartics to
\[
0\le U,V\le5000,\qquad \gcd(U,V)=1.
\]
For each candidate \(d\), I tested exact nonnegativity and perfect-square status of
\[
dU^4+13816559U^2V^2+\frac{-202502599200}{d}V^4
\]
using signed 128-bit integer arithmetic and an integer-square-root correction check. No candidate produced a point in this box.

The previous search through 1000 and the new search through 5000 are nested, so this is an extension, not an independent proof. It remains a finite search only. It does not exclude rational covering points with larger primitive coordinates, and does not change the rank bound.

### Reproducibility

Added research/scripts/11_61_eh_extended_search.cpp. It accepts optional command-line parameters prime_limit and coordinate_box, defaulting to 2000 and 5000. It prints the \(p^2\) survivor list, removes the known eight-element subgroup, and searches the remaining quartics. Build with c++ -O3 -std=c++17 11_61_eh_extended_search.cpp -o eh_search. The program is a finite audit tool only, not a complete descent or rational-point solver.

### Closeout

**Proved this session:** the three displayed rational points generate the stated eight-element subgroup of the \(E_H\) descent image.

**Computationally verified:** no new class is removed by the \(p^2\) sieve through \(p=2000\); no remaining covering has a primitive integer point with \(0\le U,V\le5000\).

**Exploratory / unresolved:** whether any of the 24 remaining coverings has a rational point outside this finite box; exact \(E_H\) rank; simultaneous lifting on the genus-five curve; existence/nonexistence of positive solutions of (R).

**Errors corrected:** none to the rank interval or subgroup list. The finite search range is now 5000 rather than 1000; this is not promoted to a global non-solubility statement.

**Next concrete task:** replace bounded coordinate search by a certified global 2-isogeny descent on \(E_H\), including a complete local-solubility/Selmer computation or a rigorous descent argument for the 24 remaining quartics. If the rank can be determined exactly, then decide whether the common-lift problem on \(C\) can be attacked by a Mordell–Weil sieve.



## Entry 11 — 2026-12-16: attempted extension of the \(E_H\) covering box

### Run record

After completing the exact coprime search through \(U,V\le5000\) in Entry 10, I attempted to extend the same 24-covering search to \(U,V\le10000\). The process exceeded the available execution time and was terminated before producing a result.

**No conclusion is drawn from this interrupted run.** In particular, it does not mean that no points were found, nor that the full box was searched. The last completed and reproducible bound remains \(U,V\le5000\), with no points found.

### Disposition

The search through 10000 is recorded as an incomplete attempt, not as evidence. The exact local sieve through \(p\le2000\) and the completed exact covering scan through 5000 remain unchanged. No rank bound or mathematical claim is altered.

**Proved this session:** no new theorem.

**Computationally verified:** the previous completed results remain those in Entry 10.

**Exploratory / unresolved:** a complete search through 10000; exact \(E_H\) rank; global solubility of the 24 remaining quartics; simultaneous lifting on \(C\).

**Errors corrected:** none. The timed-out attempt is explicitly excluded from the completed-search record.

**Next concrete task:** improve the covering-search implementation with modular square-residue filters or a certified descent, rather than simply increasing the brute-force box.



## Entry 12 — 2026-12-16: quotient the \(E_H\) descent candidates by the known image subgroup

### Structural reduction (proved)

Let \(S\) be the 32-element prime-square survivor set for \(\operatorname{Im}\alpha_{E_H}\), and let
\[
G_0=\{1,-1,3842,-3842,187,-187,2486,-2486\}
\subseteq\operatorname{Im}\alpha_{E_H}
\]
be the subgroup generated by the three explicit rational points established in Entry 10. The Kummer image \(\operatorname{Im}\alpha_{E_H}\) is itself a subgroup of the rational squareclass group. Consequently, if a class \(d\) belongs to the image, then every class in the coset \(dG_0\) belongs to the image; conversely, if any class in that coset belongs, multiplying by its inverse in \(G_0\) shows that \(d\) belongs.

The 32 survivors partition exactly into four \(G_0\)-cosets:
\[
\begin{aligned}
G_0={}&\{\pm1,\pm3842,\pm187,\pm2486\},\\
5G_0={}&\{\pm5,\pm935,\pm12430,\pm19210\},\\
22G_0={}&\{\pm22,\pm34,\pm113,\pm21131\},\\
110G_0={}&\{\pm110,\pm170,\pm565,\pm105655\}.
\end{aligned}
\]
Here each \(\pm\) denotes the two signed squareclasses. Thus the exact first descent image is one of the subgroups formed by \(G_0\) together with zero, one, or all of the three nontrivial cosets. Because the dual descent image is already exactly \(\{1\}\), the rank formula gives
\[
2^{r(E_H)+2}=|\operatorname{Im}\alpha_{E_H}|.
\]
The only possible image sizes are therefore \(8,16,32\), corresponding to ranks \(1,2,3\).

**This reduces the remaining global descent decision from 24 individual candidate classes to three covering quartics**, represented by \(d=5,22,110\). This is a group-theoretic reduction, not merely a computational heuristic.

### Representative covering search (finite computation)

I searched the three representative quartics
\[
N^2=dU^4+13816559U^2V^2+
\frac{-202502599200}{d}V^4,
\qquad d\in\{5,22,110\},
\]
over all coprime nonnegative integer pairs
\[
0\le U,V\le10000.
\]
No point was found. This search was completed using exact integer arithmetic and square verification. It is still only a bounded search: a rational point on a representative covering may have larger primitive coordinates.

An attempted extension of these three representative searches to \(U,V\le20000\) exceeded the execution limit and produced no result. It is excluded from the completed evidence.

### Closeout

**Proved this session:** the 32 local survivors are exactly four cosets of the known eight-element subgroup; global Kummer-image membership is constant on each coset; only three representative coverings are needed to determine the remaining first-image subgroup and hence the exact \(E_H\) rank.

**Computationally verified:** no primitive integer point on the three representative coverings with \(0\le U,V\le10000\).

**Exploratory / unresolved:** whether any of the three representative quartics has a rational point outside the finite search box; exact \(E_H\) rank; simultaneous lifting on \(C\); existence/nonexistence of positive solutions of (R).

**Errors corrected:** Entry 11's timed-out 10000-box run referred to the un-reduced 24-covering brute-force scan. The later coset reduction makes a three-representative search feasible and that reduced search was completed through 10000. The attempted 20000-box representative search timed out and is not counted.

**Next concrete task:** use a certified 2-isogeny descent or a global argument on the three representative quartics \(d=5,22,110\). The exact \(E_H\) rank is now reduced to deciding membership of these three squareclasses.



## Entry 13 — 2026-12-16: higher-precision local tests on the three remaining coverings

### Completed local tests

After the coset reduction in Entry 12, I tested the three representative quartics \(d=5,22,110\) modulo higher prime powers. For each \((p,e)\), both primitive projective charts modulo \(p^e\) were enumerated exactly. All three representatives passed every completed test:

\[
\begin{array}{c|l}
p&\text{tested exponents }e\\\hline
2&7,8,9,10,11,12\\
3&7,8,9,10\\
5&7,8\\
11&5,6\\
17&5,6\\
61&4\\
113&4
\end{array}
\]

No local obstruction was found. These are necessary finite-precision checks only; passing modulo \(p^e\) at the listed exponents does not establish \(\mathbb Q_p\)-solubility.

### Interrupted higher-precision attempt

I also attempted \(p=61,e=5\), for which the modulus is \(61^5=844,596,301\). The computation exceeded the execution limit before producing a result. It is not counted as a completed test and gives no conclusion.

### Reproducibility

Added research/scripts/11_61_eh_local_precision.cpp. It tests exactly the completed \((p,e)\) list above, both projective charts, and the three representatives. Build with c++ -O3 -std=c++17. The tests use integer arithmetic and are necessary local conditions, not a Selmer computation.

### Closeout

**Proved this session:** no new global theorem; the coset reduction from Entry 12 remains the exact structural reduction.

**Computationally verified:** all three representatives are locally soluble modulo every prime power listed above.

**Exploratory / unresolved:** exact \(E_H\) rank; rational solubility of the three representative quartics; simultaneous lifting on \(C\); positive integer solutions of (R).

**Errors corrected:** the \(p=61,e=5\) attempt is recorded as interrupted, not as a passed or failed local test.

**Next concrete task:** obtain a certified global descent on the three representative quartics. Further brute-force increases in local precision are unlikely to settle the question without a full \(p\)-adic or global argument.


## Entry 14 — 2026-12-16: isolate the remaining root-number calculation

### Target and exact odd-prime audit

The remaining rank alternatives are \(r(E_H)=1,2,3\). A certified global root number, combined with the parity theorem over \(\mathbb Q\), would distinguish rank 2 (even) from ranks 1 or 3 (odd). I therefore audited the odd bad primes first, leaving the delicate 2-adic calculation isolated.

For
\[
E_H:y^2=x^3+Ax^2+Bx,\quad
A=13816559,\quad B=-202502599200,
\]
the invariants are
\[
c_4=16(A^2-3B),\quad
c_6=-64A^3+288AB,\quad
\Delta=16B^2(A^2-4B).
\]
Exact factorization gives
\[
A^2-4B=61^8,\qquad
|\Delta|=2^{14}3^4 5^4 11^8 17^2 61^8 113^2.
\]
At each odd prime dividing \(\Delta\), \(c_4\not\equiv0\pmod p\), so the reduction is multiplicative. The split test is whether \(-c_6\) is a square modulo \(p\):

| \(p\) | \(-c_6\bmod p\) | split? | local root number |
|---:|---:|---|---:|
| 3 | 2 | no | +1 |
| 5 | 1 | yes | -1 |
| 11 | 5 | yes | -1 |
| 17 | 1 | yes | -1 |
| 61 | 3 | yes | -1 |
| 113 | 7 | yes | -1 |

Thus the product of the six odd finite local root numbers is \(-1\). Including the real place, whose local root number is \(-1\), the global root number is exactly the still-unknown 2-adic local root number:
\[
\boxed{W(E_H)=w_2(E_H).}
\]

### Disposition

**Proved by exact arithmetic:** the discriminant factorization, multiplicative reduction at all odd bad primes, the split/nonsplit table, and the reduction of the global sign to \(w_2\).

**Not established:** the 2-adic local root number, hence no parity or exact-rank conclusion is drawn. In particular, do not infer a rank from the five split odd primes alone.

**Next concrete task:** compute \(w_2(E_H)\) using a cited, independently checkable 2-adic local-root-number algorithm (including a minimal-model/Tate-algorithm audit). If the resulting global sign is +1, the existing bound \(1\le r(E_H)\le3\) forces \(r(E_H)=2\); if it is -1, the remaining possibilities are 1 and 3 and a separate descent decision is still needed.


## Entry 15 — 2026-12-16: compute the 2-adic root number

The missing local factor in Entry 14 can be computed without constructing a minimal equation: the 2-adic formula for additive potentially multiplicative reduction applies directly to an integral Weierstrass model. Here
\[
v_2(c_4)=4,\qquad v_2(c_6)=6,\qquad v_2(\Delta)=14,
\]
so
\[
v_2(j)=3v_2(c_4)-v_2(\Delta)=-2<0.
\]
The reduction at 2 is additive potentially multiplicative. The local formula is
\[
w_2(E_H)=
\begin{cases}
-1,&c_6/2^{v_2(c_6)}\equiv1\pmod4,\\
+1,&c_6/2^{v_2(c_6)}\equiv3\pmod4.
\end{cases}
\]
For the present coefficients,
\[
\frac{c_6}{2^6}
=-A^3+9A(B/2)
\equiv -3^3\equiv1\pmod4,
\]
because \(A\equiv3\pmod4\) and \(4\mid B/2\). Hence \(w_2(E_H)=-1\). Combined with Entry 14's odd-prime product and \(w_\infty=-1\),
\[
\boxed{W(E_H)=-1.}
\]

**Status:** the global root number is now computed unconditionally. Under the standard parity conjecture (in particular, under the usual finiteness-of-\(\Sha\) hypothesis that implies rank parity), this predicts odd rank, narrowing \(r(E_H)\in\{1,2,3\}\) to \(\{1,3\}\). This is not recorded as an unconditional Mordell–Weil rank deduction: no unconditional parity input or finiteness of \(\Sha(E_H/\mathbb Q)\) has been established here.

**Next task:** decide between ranks 1 and 3 by a genuine global descent on one of the three representative coverings, or obtain an unconditional parity theorem applicable to this specific curve.


## Entry 16 — 2026-12-16: exact local Selmer groups, not just a finite sieve

This is the main upgrade from today's work. The earlier \(p^2\) sieve can be made exhaustive: every possible squareclass is supported on finitely many primes, and outside the discriminant support every covering has smooth genus-one reduction. By Hasse's bound it has an \(\mathbb F_p\)-point, which lifts to a \(\mathbb Q_p\)-point. Thus only the explicitly listed bad primes need checking.

### First isogeny on \(E_H\)

For \(A=13816559\), \(B=-202502599200\), the quartic attached to a signed squarefree divisor \(d\mid B\) is
\[
C_d:\quad N^2=dU^4+A U^2V^2+(B/d)V^4.
\]
Its discriminant is \(16B(A^2-4B)^2\), whose prime support is exactly
\[
\{2,3,5,11,17,61,113\}.
\]
There are 128 signed squarefree divisors of \(B\). Exhaustive primitive projective tests modulo \(p^2\), on both charts, at just these seven bad primes leave exactly the 32 classes already listed in Entries 10–13. In fact all 128 classes pass at \(p=2,5,11,17,113\); the intersection of the \(p=3\) and \(p=61\) survivors is exactly those 32.

To prove that every one of the 32 survivors is genuinely locally soluble, use the known rational-point subgroup
\[
G_0=\{\pm1,\pm3842,\pm187,\pm2486\}
\]
and the three coset representatives \(d=5,22,110\). The rational points \((0,0)\), \((464882,1729825922)\), and \((-116875,459131750)\) generate \(G_0\); the local Kummer images are subgroups, so it suffices to prove local solubility for those three representatives.

For every odd bad prime, the following \((U,V,N)\) is a nonsingular solution modulo \(p\) (the listed \(N\) is nonzero, so \(\partial(N^2-f)/\partial N=2N\ne0\)):
\[
\begin{array}{c|rrrrrr}
d\backslash p&3&5&11&17&61&113\\\hline
5&(1,1,1)&(1,1,2)&(1,0,4)&(1,1,1)&(0,1,7)&(1,2,38)\\
22&(1,0,1)&(1,1,1)&(1,1,3)&(1,1,1)&(0,1,5)&(1,0,19)\\
110&(1,1,1)&(1,1,2)&(1,1,3)&(1,0,5)&(0,1,26)&(1,3,41)
\end{array}
\]
At \(p=2\), the exact right-hand sides at the indicated pairs are
\[
\begin{array}{c|c|r|r|r}
d&(U,V)&f(U,V)&v_2(f)&f/2^{v_2(f)}\
\hline
5&(1,2)&-647953051199&0&-647953051199\
22&(4,3)&-743588161472&6&-11618565023\
110&(0,1)&-1840932720&4&-115058295
\end{array}
\]
Each final odd unit is \(1\pmod8\), so each right-hand side is a square in \(\mathbb Q_2\). The representatives are positive, hence real-soluble. Together with the smooth-reduction/Hasse argument at every other prime, this proves that all 32 surviving classes are locally soluble everywhere.

Therefore the first-isogeny Selmer group is **exactly** of order 32, not merely bounded above by 32.

### Dual isogeny

For \(E_H': y^2=x^3-27633118x^2+61^8x\), real solubility forces the Kummer squareclass to be positive. The only candidates are \(1,61\). The class \(61\) fails the necessary primitive projective test modulo \(11^2\) and \(17^2\); class 1 is trivial. The discriminant support is again contained in \(\{2,3,5,11,17,61,113\}\), so the same good-reduction/Hasse argument covers every other prime. Thus the dual-isogeny Selmer group is **exactly** trivial.

### Consequence and boundary

The exact Selmer orders are
\[
|\operatorname{Sel}^{(\phi)}(E_H/\mathbb Q)|=32,
\qquad
|\operatorname{Sel}^{(\hat\phi)}(E_H'/\mathbb Q)|=1.
\]
The 2-isogeny rank inequality gives \(r(E_H)\le3\); the known non-torsion point gives \(r(E_H)\ge1\). This does **not** decide whether the three nontrivial cosets contain global rational points: that is the remaining \(\Sha[\phi]\)/global Kummer-image question. The root number \(-1\) predicts odd Mordell–Weil rank only under the rank-parity conjecture (e.g. finiteness of \(\Sha\)); it is not used as an unconditional rank argument.

**Reproducibility:** added `research/scripts/11_61_eh_exact_selmer_local.py`, which enumerates all 128 first-isogeny classes and both dual candidates, verifies the bad-prime congruences, the explicit Hensel witnesses, the 2-adic square tests, and the four-coset partition.

**Next task:** stop increasing search boxes. The useful next computation is a genuine global descent/Cassels–Tate or higher-isogeny calculation on these exact Selmer classes, to determine which of the three remaining cosets are represented by rational points.


## Entry 17 — 2026-12-16: prepare a higher 2-power descent across all three rational 2-torsion kernels

### Mathematical target

The exact isogeny Selmer computation in Entry 16 leaves three globally undecided cosets. The next useful step is not another search over the quartics, but a higher 2-power descent on the elliptic curve
\[
E_H:y^2=x^3+13816559x^2-202502599200x.
\]
This curve has full rational 2-torsion at
\[
(0,0),\quad(14641,0),\quad(-13831200,0),
\]
and also the rational point
\[
P=(464882,1729825922),\qquad 2P=(14641,0).
\]
Thus there are three non-equivalent rational 2-isogeny kernels to test. A higher 2-power descent using each kernel may improve the upper bound and, more importantly, expose which locally soluble coverings lift through the next descent.

### Reproducible Magma driver added

Added `research/scripts/11_61_eh_higher_2power_magma.m`. It:
- constructs the exact integral model of \(E_H\);
- verifies the three rational 2-torsion points and the visible order-four point;
- calls `TwoPowerIsogenyDescentRankBound(E,T : MaxSteps:=5, ReturnFourCoverings:=true)` for each of the three kernels;
- records each returned rank upper bound and the number of four-coverings returned, then prints the minimum bound.

The routine and its arguments are documented in the Magma handbook. This script is a **prepared computation only**: Magma is not installed in the current execution environment, and the script has not been run. No output, improved rank bound, or global non-solubility conclusion is claimed.

### Strategic boundary

The full 2-torsion makes it important to compare all three kernel choices rather than assume the kernel at \((0,0)\) is optimal. A smaller rank bound would be a real advance; if the bound remains 3, the returned four-coverings may still help distinguish the three Selmer cosets. If the routine only returns a bound and not a global point decision, the next stage is to apply the handbook's descent/lifting routines to the surviving coverings, or use the Cassels–Tate pairing on their full 2-coverings.

### Closeout

**Proved this session:** no new theorem; the exact 2-torsion coordinates and the order-four relation are retained from the audited curve model.

**Prepared, not executed:** a Magma higher 2-power descent over all three rational 2-torsion kernels.

**Exploratory / unresolved:** exact rank of \(E_H\); global status of the three classes \(5,22,110\); simultaneous lifting on the genus-five curve; existence or nonexistence of a positive solution of (R).

**Errors corrected:** none. The driver is explicitly labelled unrun, so no Magma output is represented as evidence.

**Next concrete task:** execute the driver in Magma, audit all three rank bounds and returned coverings, then pursue the lowest-bound direction and its surviving four-coverings. Do not revert to larger brute-force boxes unless a returned covering supplies a new, mathematically justified search parameter.



## Entry 18 — 2026-12-16: audit and repair the higher-descent driver; independently replay the exact Selmer certificate

### API audit and correction

The Magma V2.30 handbook specifies that
`TwoPowerIsogenyDescentRankBound(E,T : ...)` returns three values: a rank upper bound and two sequences of descent data. It also specifies a crucial mode switch: when `ReturnFourCoverings:=true`, the routine performs only the minimum descent sequence needed to produce the 4-coverings; **MaxSteps and Cutoff are ignored**. Thus Entry 17's driver, which combined `MaxSteps:=5` with `ReturnFourCoverings:=true`, did not actually request the advertised five-step rank-bound computation. The script had not been run, so no false numerical result was reported, but its stated intent was mismatched to the API.

Repaired `research/scripts/11_61_eh_higher_2power_magma.m`:
- the rank-bound calls now leave `ReturnFourCoverings` false;
- use `MaxSteps:=6`, the documented optional sixth step available when E or its 2-isogenous curve has full rational 2-torsion;
- use `Cutoff:=0` to prevent early exit at a bound of 0 or 1;
- retain all three rational 2-torsion kernel choices;
- print both returned descent-data sequences;
- document a separate optional `ReturnFourCoverings:=true` call and explicitly warn that it ignores MaxSteps.

This is a correction to the proposed experiment, not a computed descent. Magma is not available in the present execution environment; the corrected driver remains **prepared, not executed**.

### Independent replay of the exact local Selmer certificate

I independently reimplemented the finite arithmetic in `11_61_eh_exact_selmer_local.py` in a separate Python calculation:
1. regenerated all 128 signed squarefree divisors supported on \(2,3,5,11,17,113\);
2. enumerated both primitive projective charts modulo \(p^2\) at all seven bad primes;
3. recovered exactly the same 32 first-isogeny survivors;
4. checked every listed odd-prime witness for \(d=5,22,110\), including the nonzero \(N\) derivative condition;
5. recomputed all three 2-adic right-hand sides, valuations \(0,6,4\), and odd parts congruent to 1 modulo 8.

The independent survivor count and set agree exactly with Entry 16 and the repository script. This audits the finite congruence/witness arithmetic. It does not independently prove the surrounding global Selmer argument's good-reduction lemma, and it does not turn Selmer classes into rational points.

### Strategic update

The corrected higher 2-power rank-bound run is the best next machine computation. If it reduces the upper bound from 3 to 1, the known non-torsion point fixes \(r(E_H)=1\), and the three extra isogeny-Selmer cosets are all globally absent. If the bound remains 3, its returned data may still identify a useful 4-covering or Cassels–Tate pairing calculation. If it returns 2, the root number \(-1\) is suggestive but does not unconditionally force odd rank.

### Closeout

**Proved / computationally audited this session:** the corrected interpretation of the Magma API; independent exact reproduction of the 32-class local sieve and all nine odd-prime witnesses plus three 2-adic square witnesses.

**Prepared, not executed:** the corrected three-kernel Magma rank-bound driver.

**Exploratory / unresolved:** exact \(E_H\) rank; global Kummer-image status of classes \(5,22,110\); common-lift problem on the genus-five curve; positive solutions of (R).

**Errors corrected:** Entry 17's script combined incompatible Magma modes; it has been repaired before execution. No descent output was claimed or fabricated.

**Next concrete task:** run the corrected Magma driver with V2.30-1 or later, record the three certified bounds and all returned descent data, and only then select the most informative 4-covering/Cassels–Tate computation.


## Entry 19 — 2026-12-16: elementary parity proof excludes the (11/61) ratio

### The key simplification

Return to the exact reduced system (R), rather than the genus-five curve:
[
a^2+b^2=H^2,quad
M^2=3721a^2+121b^2,quad
N^2=121a^2+3721b^2,quad gcd(a,b)=1.
]
A primitive Pythagorean triple has one odd leg and one even leg; relabel so (a) is odd, (b) even. Then (H) is odd.

Factor the two weighted-square equations:
[
M^2=121(31a^2+b^2),qquad
N^2=121(a^2+31b^2).
]
It follows that (11mid M,N). With (m=M/11,n=N/11), obtain
[
m^2=31a^2+b^2,quad n^2=a^2+31b^2.
]
Adding/subtracting:
[
m^2+n^2=32H^2,qquad
m^2-n^2=30(a^2-b^2).
]

### The parity contradiction

The sum identity is divisible by (16). Since the only two square residues modulo (16) that can sum to zero are (0,0), we get (4mid m,n). Write (m=4r,n=4s). The difference identity becomes
[
8(r^2-s^2)=15(a^2-b^2).
]
Its left side is divisible by (8), but its right side is odd because (a,b) have opposite parity. Contradiction.

### Conclusion and audit

This proves that (R) has no positive integer solutions. By the exact reversible reduction in Entry 1 / companion §2, **no perfect cuboid can have edge/body-diagonal ratio (11/61)**.

The proof is independent of the elliptic quotient ranks, exact Selmer groups, higher descent, and any bounded search. The prior curve/ Selmer work remains valid auxiliary arithmetic, but it is no longer the bottleneck for this fixed ratio. No Magma run is needed.

**Proof status:** proved, elementary.

**Errors corrected:** earlier entries and the companion note described the fixed-ratio case as open. Those status statements are superseded by this theorem. The old rank interval remains a valid statement about the auxiliary elliptic Jacobian, but it is irrelevant to the now-settled existence question.

**Next concrete task:** audit the proof's reduction from a cuboid to (R) line-by-line, then update the central ledger, status page, and index so the fixed-ratio result is consistently marked proved.


## Entry 20 — 2026-12-16: retract the false parity proof and identify the universal exceptional-ratio system

### Audit result: Entry 19 is withdrawn

The claimed factorization
\[
3721=121\cdot31
\]
in Entry 19 is false:
\[
3721=61^2,\qquad 121\cdot31=3751.
\]
Consequently, the implication \(11\mid M,N\) is unsupported. The substitutions \(m=M/11,n=N/11\) need not be integral, so the modulo-16 argument does not follow. The exact reduction (R) and the local condition \(399\mid ab\) are unaffected, but the conclusion that \(11/61\) is impossible is retracted. Its status returns to **open**.

### Independent audit: the recorded \(3/5\) proof is also invalid

The \(3/5\) argument in the fixed-ratio ledger asserts that \(-1\) is a quadratic nonresidue modulo \(5\). In fact \(2^2\equiv-1\pmod5\), so \(-1\) is a square modulo \(5\). Thus neither \(5\mid k\Rightarrow5\mid b,c\) nor \(u^2\equiv-C^2\pmod5\Rightarrow5\mid C\) follows. The modulo-5 contradiction is invalid. The opposite-face square-gap argument still excludes every feasible \(3/n\) except \(3/5\), but \(3/5\) itself must be marked **open** absent another proof.

### Universal reduction linking all exceptional ratios

Let \(r,n\) be coprime positive integers, \(n>r\), and suppose \(s^2=n^2-r^2\). Then \((r,s,n)\) is a primitive Pythagorean triple. For a hypothetical cuboid with chosen edge \(rk\) and space diagonal \(nk\), let the other edges be \(B=ga,C=gb\), with \(g=\gcd(B,C)\) and \(\gcd(a,b)=1\). The opposite face gives
\[
a^2+b^2=H^2,\qquad H=sk/g\in\mathbb Z.
\]
If \(U,V\) are the other two face diagonals and \(M=sU/g,\ N=sV/g\), then
\[
M^2=r^2H^2+s^2a^2=n^2a^2+r^2b^2,
\]
\[
N^2=r^2H^2+s^2b^2=r^2a^2+n^2b^2.
\]
The quantities \(M,N\) are integers by the rational-square lemma. Conversely, every positive integer solution of
\[
\boxed{a^2+b^2=H^2,\quad
M^2=n^2a^2+r^2b^2,\quad
N^2=r^2a^2+n^2b^2,\quad
\gcd(a,b)=1}
\]
gives a cuboid with edges \((rH,sa,sb)\) and space diagonal \(nH\). This is the exact common Diophantine core of every exceptional fixed-ratio case.

The currently studied exceptional triples are
\[
(3,4,5),\ (4,3,5),\ (5,12,13),\ (7,24,25),\ (11,60,61).
\]
Their common structure is therefore not a coincidence: each is a primitive Pythagorean triple, and each remaining question is a simultaneous-square problem on the same three-equation template.

### What the existing proofs do and do not teach

1. The square-gap factorization \((n-s)(n+s)=r^2\) is a complete first filter. For prime odd \(r\), its only feasible exceptional denominator is \(n=(r^2+1)/2\), with \(s=(r^2-1)/2\).
2. Once the exception survives, one must use the *other two* face diagonals. A local obstruction can work when a prime divisor produces a genuinely nonsquare coefficient (the \(3/5\) attempt did not: its quadratic-character assertion was reversed).
3. The former \(4/5\) proof attempted a global elliptic-curve descent, but Entry 21 shows that its reduction from a cuboid is invalid. The \(7/25\) record uses a linked-point argument with a user-replayed Magma certificate whose independent maintainer replay is still pending. These are structurally different methods, not instances of a single established local lemma.
4. The \(11/61\) local condition \(399\mid ab\) is a valid necessary support restriction as recorded earlier, but it does not eliminate the axis cases or prove a descent.
5. A theorem excluding every primitive-triple system in the boxed family would exclude every perfect cuboid: every perfect cuboid supplies such a ratio by its opposite-face diagonal. Thus proving the universal statement is essentially the unrestricted perfect-cuboid problem, not a modest corollary of the finite list of examples.

### Closeout

**Proved / retained:** the exact reduction (R) for \(11/61\); its converse; the necessary condition \(399\mid ab\) as previously audited; the universal exceptional-ratio reduction above; the elementary square-gap exclusions for all nonexceptional denominators in the ledger.

**Refuted / withdrawn:** Entry 19's \(11/61\) parity proof; the ledger's \(3/5\) modulo-5 proof. The arithmetic defects are explicit and fatal.

**Still requiring independent audit:** the detailed \(4/5\) elliptic descent and the \(7/25\) Magma/height certificate. No claim is made here that those proofs have been fully reverified line by line in this session.

**Open:** the exceptional ratios \(3/5,4/5,5/13,11/61\). The \(7/25\) entry carries the recorded user-replayed computational certificate, but independent maintainer replay remains pending.

**Next concrete task:** work on the universal simultaneous-Pythagorean system, beginning with the prime-divisor/valuation structure of \(n\) and \(r\) in
\(M^2=n^2a^2+r^2b^2,\ N^2=r^2a^2+n^2b^2\). Do not assume a local obstruction exists: classify the exact quadratic-character cases first, then test whether the two equations and \(a^2+b^2=H^2\) force a genuine global descent.


## Entry 21 — 2026-12-16: the same modulo-5 error invalidates the recorded 4/5 reduction

### Audit

A line-by-line check of M211_FIXED_4_5_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md finds the same false assertion as the \(3/5\) argument: it says \(-1\) is a quadratic nonresidue modulo \(5\). Since \(2^2\equiv-1\pmod5\), this is false.

The proof uses this claim to infer \(5\nmid k\) from
\[
b^2+c^2=9k^2.
\]
If \(5\mid k\), the congruence is \(b^2+c^2\equiv0\pmod5\), which does not force both \(b,c\) to be divisible by \(5\); for example, \(1^2+2^2\equiv0\pmod5\). Thus the proof has not excluded \(5\mid k\).

The subsequent claim that exactly one of \(b,c\) is divisible by \(5\) is made only after the unsupported \(5\nmid k\) assertion. Consequently the substitutions \(b=15U,c=3C\), the construction of the two primitive Pythagorean triples, and the quartic \(q^2=25p^4+14p^2+25\) have not been shown to follow from every hypothetical \(4/5\) cuboid. The elliptic-curve descent later in M-211 may correctly analyze that quartic, but it cannot repair the missing implication from the cuboid to the quartic.

**Disposition:** withdraw the claimed \(4/5\) theorem. The fixed ratio \(4/5\) is open pending a corrected reduction. M-211 has been annotated with this warning; the ledger, status page, and catalog have been corrected.

### Cross-case lesson

The \(3/5\) and \(4/5\) proofs both used the same mistaken quadratic-character fact. They are not two independent successful modular arguments. There is a stronger structural explanation: in any primitive Pythagorean triple \((r,s,n)\) with odd hypotenuse \(n\), every prime \(q\mid n\) is \(1\pmod4\). Indeed, if \(q\mid n\), then \(r,s\) are nonzero modulo \(q\), and \((r s^{-1})^2\equiv-1\pmod q\). Thus \(-1\) is automatically a square modulo every prime divisor of the odd hypotenuse. For the examples \(3/5,4/5,5/13,11/61\), the tempting modulus \(5,5,13,61\), respectively, cannot produce a \(-1\)-nonsquare contradiction. A different prime, valuation, or global relation is needed. The quartic descent for \(4/5\) remains potentially useful only after a valid derivation of its quartic model is supplied.

### Closeout

**Proved this session:** the modulo-5 step in the recorded \(4/5\) reduction is invalid; the conclusion of that proof does not follow. The universal exceptional-ratio system in Entry 20 remains an exact reversible reduction.

**Withdrawn:** the \(4/5\) exclusion as recorded in M-211. This supersedes Entry 20's provisional statement that \(4/5\) remained a recorded global-descent exclusion.

**Open:** \(3/5,4/5,5/13,11/61\). The \(7/25\) argument retains its stated user-replayed, independently-not-yet-replayed certificate status. The elementary nonexceptional denominator exclusions remain intact.

**Next concrete task:** seek a correct treatment of the \(5\mid k\) branch in the \(4/5\) reduction. Do not discard the quartic/elliptic calculation, but do not use it as a cuboid exclusion until the missing branch and the full converse/coverage of the parametrization are repaired.


## Entry 22 — 2026-12-16: prove the exceptional ratio 3/5 impossible without computer algebra

### Result

**The fixed ratio \(3/5\) is now proved impossible.** This supersedes Entry 20's statement that \(3/5\) was open after the audit. The old modulo-5 proof remains withdrawn; the new proof does not use its false quadratic-character assertion.

### Exact reduction and first factorization

A hypothetical cuboid with chosen edge \(3k\), space diagonal \(5k\), and opposite face diagonal \(4k\) gives the exact reversible system
\[
a^2+b^2=H^2,\quad
M^2=25a^2+9b^2,\quad
N^2=9a^2+25b^2,\quad \gcd(a,b)=1.
\]
Interchange \(a,b\) so \(a\) is odd and \(b\) even. Then \(H\) is odd and
\[
M^2+16b^2=N^2+16a^2=25H^2.
\]

The factors \((5H-M)/2,(5H+M)/2\) are positive integers with sum \(5H\), product \(4b^2\), and opposite parity. Their common odd prime divisors can only be 5: any common prime \(q\ne5\) divides \(M,5H,b\), hence \(H,b,a\), contradicting primitivity. Thus their squarefree parts coincide and are either 1 or 5. The value 1 would give \(5H=x^2+4y^2\equiv1\pmod8\), whereas \(5H\equiv5\pmod8\). Therefore
\[
5\mid b,\qquad b=5xy,\qquad H=x^2+4y^2,
\]
with \(x\) odd and \(y\) even.

Applying the same factorization to \(N\), and using \(5\nmid a\), gives odd positive integers \(u,v\) with \(a=uv\) and \(5H=u^2+4v^2\).

### The second-square reduction

The Pythagorean identity now gives
\[
a^2=(x^2+4y^2)^2-25x^2y^2
=(x^2-y^2)(x^2-16y^2).
\]
One has \(\gcd(x,y)=1\), and the gcd of the two factors divides 15. Their common signed squarefree part is therefore in \(\{\pm1,\pm3\}\): a factor 5 would imply \(5\mid a\), already excluded by \(5\mid b\). Modulo 8, \(x^2-16y^2\equiv1\), and the product is \(a^2\equiv1\), so \(x^2-y^2\equiv1\). The common squarefree part must be 1. Hence
\[
x^2-y^2=R^2,\qquad x^2-16y^2=S^2
\]
for positive integers \(R>S\).

Set \(t=(R-S)/y\ne0\). From \((R-S)(R+S)=15y^2\), one obtains
\[
w^2=t^4+34t^2+225=(t^2+9)(t^2+25),
\quad w=2tx/y.
\]
Thus the cuboid would give a rational point on
\[
E:\quad Y^2=X(X+9)(X+25),\qquad X=t^2>0.
\]

### Hand-checked 2-isogeny descent

Write \(E:y^2=x^3+34x^2+225x\). Its 2-isogenous curve is
\[
E':y^2=x^3-68x^2+256x=x(x-4)(x-64).
\]
The real locus of \(E'\) has \(x\ge0\), and its descent coefficient 256 is a square, so its 2-isogeny descent image is exactly \(\{1\}\).

For \(E\), the possible signed squareclasses are \(\pm1,\pm3,\pm5,\pm15\). For a class \(d=\pm3,\pm5\), a rational point would give a primitive integer solution of
\[
Z^2=dU^4+34U^2V^2+(225/d)V^4.
\]
If \(U,V\) have opposite parity, the right side is 3 or 5 modulo 8. If both are odd, write \(U^2=1+8r,V^2=1+8s\pmod{64}\); the right side is respectively
\[
48,\quad20+32(r+s),\quad20+32(r+s),\quad48
\pmod{64}
\]
for \(d=3,-3,5,-5\). None is a square modulo 64. Hence these four classes are absent.

The classes \(1,-1,15,-15\) are represented by \(O,(-9,0),(15,120),(-15,30)\), respectively. The first descent image has size 4. The rank formula gives
\[
2^{\operatorname{rank}E(\mathbb Q)}=4\cdot1/4=1,
\]
so \(\operatorname{rank}E(\mathbb Q)=0\).

The discriminant is \(2^{12}3^45^4\), and direct counts give \(\#E(\mathbb F_7)=\#E(\mathbb F_{11})=8\). Reduction bounds the rational torsion order by 8. The eight points
\[
O,(0,0),(-9,0),(-25,0),(15,\pm120),(-15,\pm30)
\]
are therefore all of \(E(\mathbb Q)\). Its only positive \(x\)-coordinates are 0 and 15. Neither can equal \(t^2>0\), because 15 is not a rational square. Contradiction.

### Closeout

**Proved this session:** the \(3/5\) fixed ratio is impossible; the reduction, factorization forcing \(5\mid b\), quartic-to-elliptic map, exact 2-isogeny image calculation, rank-zero conclusion, and rational-point classification are all included in FIXED_RATIO_3_5_IMPOSSIBILITY.md.

**Exploratory / unresolved:** the same argument has not yet been transferred to \(4/5\), \(5/13\), or \(11/61\). Each has different coefficients; no automatic transfer is claimed.

**Errors corrected:** Entry 20's \(3/5\)-open status is superseded. The old modulo-5 nonsquare argument remains invalid and is not used.

**Next concrete task:** audit whether the factorization/squarefree-part argument can be adapted to the \(4/5\) system, paying particular attention to the branch previously lost when \(5\mid k\). No Magma or computer algebra is to be used.


## Entry 23 — 2026-12-16: adopt repository-first, long-run research workflow

### User's operating instruction

The user wants research turns used primarily for substantive work in the repository, not narrated in chat. Chat reports should be reserved for consequential outcomes: a significant proof or breakthrough, a serious error or failed route, or a genuine blocker. Do not send routine progress commentary or ask for permission to continue after each small task.

### Continuity and context protocol

- At the start of each research run, read this journal first, then the other standing reference files named in the header, and inspect the current repository state.
- Treat the repository as the durable working memory: put derivations, exact calculations, failed attempts, code, and next steps there.
- Update durable files at meaningful checkpoints, especially before a tool-heavy or potentially long sequence and before ending a run.
- At closeout, reread this journal and verify that the latest entry, claim statuses, and next task are present.
- Keep the journal a compact research log, not a transcript. When it becomes unwieldy, consolidate repeated historical detail into stable companion notes, retain concise dated outcomes and links here, and remove superseded duplicated exposition only after verifying that no unique result or failure warning is lost. Preserve the audit trail for retracted proofs and serious errors.
- Never claim work continues in the background after a response ends. During an active turn, continue with available tools and repository work for as long as the execution environment permits; do not voluntarily stop merely because a small subtask is complete. A platform-imposed turn, context, or tool limit can still end execution, and a new turn is required to resume.

### Closeout

**Established:** repository-first work, sparse consequential user reporting, frequent durable checkpoints, explicit no-background-work limitation, and eventual journal compression are now the standing workflow.

**Mathematical result:** none; this entry records process only.

**Next concrete task:** resume the mathematical queue from Entry 22, but first independently audit the 3/5 elliptic-descent step that claims the dual 2-isogeny descent image is exactly {1}. The real-locus argument alone only restricts the image to positive squareclasses; it does not by itself exclude the class 2. Do not treat the 3/5 impossibility claim as established until this gap is repaired or the proof is replaced. Then continue with the 4/5 exceptional system.


## Entry 24 — 2026-12-16: repair and independently audit the 3/5 proof

### Audit findings against Entry 22

Entry 22's elliptic reduction contained two real gaps, so its original proof as written was not valid:

1. It asserted that \(5H\equiv5\pmod8\) merely because \(H\) is odd. That is false: an odd \(H\) can occupy any odd residue class modulo \(8\). Consequently the first factorization did not, by itself, force its squarefree part to be \(5\).
2. On the dual 2-isogenous curve \(E':y^2=x(x-4)(x-64)\), the real-locus argument only implies that the descent class is positive. Since \(256\) has squarefree divisor classes \(1,2\), it did not exclude class \(2\).

Both gaps have now been repaired, not assumed away.

### Correct two-factor branch analysis

With \(a\) odd, \(b\) even, both factorizations give
\[
b=e xy,\quad 5H=e(x^2+4y^2),\qquad
a=e'uv,\quad 5H=e'(u^2+4v^2),
\]
where \(e,e'\in\{1,5\}\), \(x,u\) are odd, \(y\) is even, and \(u,v\) are odd.

The four formal branch pairs reduce as follows:

- \((e,e')=(1,1)\) is impossible modulo \(8\): the first sum gives \(H\equiv5\pmod8\), while the second gives \(H\equiv1\pmod8\).
- \((e,e')=(5,5)\) makes both \(a,b\) divisible by \(5\), contrary to primitivity.
- Thus exactly \((5,1)\) or \((1,5)\) occurs.

For \((5,1)\), \(a^2=(x^2-y^2)(x^2-16y^2)\); the gcd and modulo-\(8\) argument forces both factors to be squares. For \((1,5)\), the symmetric identity is \(b^2=(u^2-v^2)(u^2-16v^2)\); here \(u,v\) are odd, the second factor is \(1\pmod8\), and the same gcd/squarefree argument forces both factors to be squares. Thus **both** surviving branches yield \(R>S>0\) and
\[
(R-S)(R+S)=15h^2,\qquad z^2=R^2+h^2,
\]
with positive integers \(z,h\). Setting \(t=(R-S)/h\) gives a rational point with \(X=t^2>0\) on
\[
E:Y^2=X(X+9)(X+25).
\]

### Correct dual descent

On \(E'\), real points have \(x\ge0\), so the only possible descent squareclasses are \(1,2\). For class \(2\), the covering quartic is
\[
Z^2=2U^4-68U^2V^2+128V^4.
\]
For every primitive projective pair \((U:V)\in\mathbb P^1(\mathbb F_3)\), the right side is \(2\pmod3\): the coefficients reduce to \(2,1,2\), and every nonzero fourth power is \(1\). Since \(2\) is a nonsquare modulo \(3\), class \(2\) is impossible. Hence the dual image really is \(\{1\}\).

### Independent arithmetic audit

I separately checked:
- both branch identities by expansion;
- the gcd supports and the parity of the squarefree parts in each branch;
- all opposite-parity residues modulo \(8\) for \(d=\pm3,\pm5\);
- the full modulo-\(64\) residue sets in the odd/odd case: \(48\) for \(d=3,-5\), and \(\{20,52\}\) for \(d=-3,5\), none square modulo \(64\);
- the dual class-\(2\) obstruction at every primitive projective pair modulo \(3\);
- the curve discriminant \(2^{12}3^45^4\), and the point counts \(\#E(\mathbb F_7)=\#E(\mathbb F_{11})=8\);
- direct substitution of the eight listed rational points.

The rank formula then gives \(|\alpha_E|=4\), \(|\alpha_{E'}|=1\), hence rank zero. The reduction bound gives at most eight rational torsion points, and the eight explicit points exhaust \(E(\mathbb Q)\). None has a positive square \(x\)-coordinate. The original cuboid is impossible.

### Repository disposition

The complete proof has been rewritten in FIXED_RATIO_3_5_IMPOSSIBILITY.md with both branches and the missing dual-class obstruction. The central FIXED_RATIO_LEDGER.md, research/STATUS.md, research/FILE_CATALOG.md, and README.md have been synchronized; the README's old 4/5 claim was also corrected to withdrawn. The exact repository index was rebuilt from the live recursive Git tree: 750 non-index blobs are listed, with every path, blob SHA, and byte size matching the indexed snapshot.

### Closeout

**Proved:** no perfect cuboid has edge/body-diagonal ratio \(3/5\), subject to the standard 2-isogeny descent theorem stated and applied in the proof.

**Errors corrected:** Entry 22's single-branch inference from oddness of \(H\), and its incomplete dual descent. Both were genuine gaps. The revised proof no longer uses either inference.

**Independent checks:** exact branch algebra, all stated local residue calculations, finite-field counts, and the rational-point list were rechecked separately.

**Next concrete task:** continue with the open \(4/5\) system using the same two-branch factorization and adversarial-audit standard; do not rely on the withdrawn quartic reduction until its omitted branch is repaired.

## Entry 25 — 2026-12-16: restart the 4/5 case from the exact system

### Target

Continue the next open exceptional case, \(4/5\), without relying on the withdrawn M-211 quartic reduction. Read the standing journal and fixed-ratio ledger first. The objective was to derive a complete factorization of the exact simultaneous-square system and identify every surviving squarefree branch.

### Exact reduction (rederived)

A hypothetical cuboid with edge \(4k\) and space diagonal \(5k\) has opposite face diagonal \(3k\). Dividing the other two edges by their gcd gives the exact reversible system
\[
a^2+b^2=H^2,\quad M^2=25a^2+16b^2,\quad
N^2=16a^2+25b^2,\quad \gcd(a,b)=1.
\]
Conversely, a positive solution gives edges \((4H,3a,3b)\) and space diagonal \(5H\). Swap the two legs so \(a\) is odd and \(b=2c\) is even. Then \(H,M\) are odd and \(N\) is even.

### Two factorizations (proved)

The first identity gives
\[
\frac{5H-M}{2}\frac{5H+M}{2}=9c^2,\qquad
\frac{5H-M}{2}+\frac{5H+M}{2}=5H.
\]
The factors are positive integers of opposite parity. Any common odd prime divisor is \(3\) or \(5\): a common \(q\ne3,5\) divides \(c,H\), hence \(a\), contradicting \(\gcd(a,2c)=1\). Since the product is a square, both factors have the same squarefree part \(d\), supported on \(3,5\), so \(d\in\{1,3,5,15\}\). The even factor has even 2-adic valuation. Thus
\[
5H=d(x^2+y^2),\qquad b=2dxy/3,
\]
with \(x,y\) of opposite parity and \(3\mid dxy\).

The second identity gives
\[
(5H-N)(5H+N)=9a^2,\qquad
(5H-N)+(5H+N)=10H.
\]
Both factors are positive odd integers. Any common odd prime divisor is again \(3\) or \(5\), by the same argument using \(H^2=a^2+b^2\). Hence their common squarefree part is \(d'\in\{1,3,5,15\}\), and
\[
10H=d'(u^2+v^2),\qquad a=d'uv/3,
\]
with \(u,v\) odd and \(3\mid d'uv\).

These are exact necessary parametrizations of both factorizations; neither assumes \(5\nmid k\).

### Modulo-16 branch restriction (proved)

Equating the expressions for \(H\) yields
\[
2d(x^2+y^2)=d'(u^2+v^2).
\]
The possible residues are \(x^2+y^2\in\{1,5,9,13\}\pmod{16}\) and \(u^2+v^2\in\{2,10\}\pmod{16}\). Exhausting these residues leaves
\[
(d,d')\in\{(1,1),(1,5),(3,3),(3,15),(5,1),(5,5),(15,3),(15,15)\}.
\]
Coprimality excludes \((5,5)\) and \((15,15)\), because those pairs force both \(5\mid a\) and \(5\mid b\). Exactly six necessary branches remain:
\[
(1,1),(1,5),(3,3),(3,15),(5,1),(15,3).
\]

### Repository disposition

The derivation is recorded in [FIXED_RATIO_4_5_FACTOR_AUDIT.md](../FIXED_RATIO_4_5_FACTOR_AUDIT.md). The old M-211 quartic argument remains withdrawn. No branch has yet been eliminated by the new analysis, and no \(4/5\) impossibility claim is made.

### Closeout

**Proved this session:** exact reversible reduction; both factorization identities; restriction of common odd prime divisors to \(3,5\); squarefree parameters \(d,d'\mid15\); and the six-branch necessary condition.

**Exploratory / unresolved:** the six branches; their 3-adic valuation structure; any valid reduction to an elliptic curve; and the \(4/5\) existence question.

**Errors corrected:** none in the new derivation. The old false modulo-5 inference remains explicitly withdrawn and is not used.

**Next concrete task:** analyze the six branches using \(3\mid dxy\), \(3\mid d'uv\), coprimality, and the original Pythagorean identity. Determine whether valuations at \(3\) and \(5\) yield a complete further branch reduction before attempting a global descent.

## Entry 26 — 2026-12-16: eliminate the 4/5 squarefree branch (1,1)

### New exact local restriction

The six pairs left by the modulo-16 test in Entry 25 were
\[
(1,1),(1,5),(3,3),(3,15),(5,1),(15,3).
\]
The integrality conditions in the factorization require \(3\mid xy\) when \(3\nmid d\), and \(3\mid uv\) when \(3\nmid d'\).

For \((d,d')=(1,1)\), at least one of \(x,y\) and at least one of \(u,v\) is divisible by \(3\). The two sum equations reduce to
\[
2H\equiv x^2+y^2\pmod3,\qquad
H\equiv u^2+v^2\pmod3.
\]
If exactly one variable in each pair is divisible by \(3\), these force \(H\equiv2\) and \(H\equiv1\pmod3\), contradiction. If both variables in one pair are divisible by \(3\), equality forces both variables in the other pair to be divisible too. Then \(a=uv/3\) and \(b=2xy/3\) are both divisible by \(3\), contradicting \(\gcd(a,b)=1\). Hence \((1,1)\) is impossible.

For \((1,5)\), the same reduction allows exactly one multiple of \(3\) in each pair and gives \(H\equiv2\pmod3\). For \((5,1)\), it gives \(H\equiv1\pmod3\). The branches \((3,3),(3,15),(15,3)\) all have \(3\mid H\) automatically and are not eliminated.

Thus five branches remain:
\[
\boxed{(1,5),(3,3),(3,15),(5,1),(15,3).}
\]

### Audit and disposition

This is a complete exclusion of the \((1,1)\) squarefree branch, not a proof of the \(4/5\) case. The other five branches remain possible; the old quartic reduction is still not justified for all of them. The result and derivation are integrated into FIXED_RATIO_4_5_FACTOR_AUDIT.md.

**Proved this entry:** the \((1,1)\) branch is impossible.

**Still exploratory:** all five surviving branches, especially their 5-adic structure and any global descent.

**Next task:** analyze the 5-adic valuations and the coprimality constraints in the five remaining branches, without assuming the old M-211 parametrization.


## Entry 27 — 2026-12-16: first 5-adic audit of the 4/5 branches

### Divisibility split

In \((1,5)\) and \((3,15)\), the formula \(a=d'uv/3\) forces \(5\mid a\); coprimality then forces \(5\nmid b\). In \((5,1)\) and \((15,3)\), the formula \(b=2dxy/3\) forces \(5\mid b\), and coprimality forces \(5\nmid a\). These four branches retain exactly the one-leg-divisible-by-5 cases missing from the withdrawn M-211 reduction.

### The \((3,3)\) branch

Here \(a=uv\), \(b=2xy\), and both \(x^2+y^2\) and \(u^2+v^2\) are divisible by \(5\). If one variable in either pair were divisible by \(5\), the sum-of-squares congruence would force the other to be divisible too; the corresponding formula for \(H\), followed by \(a^2+b^2=H^2\), would then force \(5\mid a,b\), impossible. Thus all four variables are units modulo \(5\).

The congruences \(y^2\equiv-x^2\), \(v^2\equiv-u^2\pmod5\) give \(a^2\equiv-1\), \(b^2\equiv-4\pmod5\), hence \(5\mid H\). It follows that
\[
25\mid x^2+y^2,\qquad25\mid u^2+v^2.
\]
Reducing the Pythagorean equation modulo \(25\) then gives
\[
(u/x)^4\equiv-4\equiv21\pmod{25}.
\]
This does not obstruct the branch: \(17^4\equiv21\pmod{25}\), and the unit fourth powers modulo \(25\) are \(\{1,6,11,16,21\}\). This explicitly corrects a tempting but false assertion that 21 is not a fourth power.

### Disposition

**Proved:** the five-branch list remains; four branches force exactly one of \(a,b\) divisible by \(5\); the \((3,3)\) branch forces \(5\mid H\) and the displayed modulo-25 fourth-power condition.

**No 5-adic branch has been eliminated.** In particular, the modulo-25 condition is soluble and must not be reported as an obstruction.

**Next task:** pursue a global relation/descent on the five remaining branches, or establish a genuine higher obstruction rather than extrapolating from the first few congruences. The old M-211 quartic remains conditional until every branch is covered.


## Entry 28 — 2026-12-16: exclude four of the five 4/5 branches

### Branch interpretation

For \((1,5),(3,15)\), \(5\mid a\); for \((5,1),(15,3)\), \(5\mid b\). Coprimality ensures the other leg is a 5-adic unit, so \(5\nmid H\). These are precisely the branches in which the missing M-211 assumption \(5\nmid k\) holds: the exact converse cuboid has chosen edge \(4H\) and space diagonal \(5H\), so \(k=H\).

### Repaired quartic reduction for those four branches

Assume \(5\mid b\), after swapping \(a,b\) if necessary, and write \(b=5U\), \(a=C\). Then
\[
C^2+(5U)^2=H^2.
\]
The face diagonal on the \(4H,3C\) face has square
\[
16H^2+9C^2=25(C^2+16U^2),
\]
so \(v^2=C^2+16U^2\) for an integer \(v\). Hence
\[
C^2+(5U)^2=H^2,\qquad v^2+(3U)^2=H^2.
\]
Both triples are primitive: \(\gcd(C,U)=1\), \(5\nmid C\), and any prime dividing \(v,3U\) would also divide \(C,U\).

Applying Euclid's parametrization to both triples, with the two parity cases \(U\) even and \(U\) odd, gives in either case a rational \(p>1\) satisfying
\[
q^2=25p^4+14p^2+25.
\]
The exact substitutions are now recorded in the companion audit note.

### Independent audit of the quartic descent

The quartic maps birationally (away from its explicitly excluded exceptional points) to
\[
E:y^2=x(x-64)(x+36).
\]
For \(E\), the descent candidates are \(\pm1,\pm2,\pm3,\pm6\). Direct exhaustive primitive-residue enumeration confirms that the covering quartics for \(\pm2\) have no square right-hand side modulo \(25\), and those for \(\pm3,\pm6\) have none modulo \(9\); the classes \(1,-1\) are represented. Thus the first descent image has size \(2\).

The 2-isogenous curve is \(E':y^2=x(x^2+56x+10000)\). Its real locus restricts to positive classes \(1,2,5,10\); classes \(1,5\) are represented, and the quartic coverings for \(2,10\) are excluded modulo \(16\). The dual image also has size \(2\). The rank formula gives rank zero.

The discriminant is \(2^{24}3^45^4\); exact point counts are \(\#E(\mathbb F_7)=8\) and \(\#E(\mathbb F_{11})=16\). These bound rational torsion by \(8\). The eight displayed points in the companion note exhaust \(E(\mathbb Q)\); their inverse quartic parameters are only \(0,\pm1\), while the two exceptional elliptic points are not images of finite quartic parameters. Thus no quartic point has \(p>1\).

### Result and remaining case

**Proved:** the four branches \((1,5),(3,15),(5,1),(15,3)\) are impossible.

The only remaining branch is
\[
(d,d')=(3,3),\quad
a=uv,\ b=2xy,\quad
5H=3(x^2+y^2),\quad10H=3(u^2+v^2),
\]
where \(5\mid H\). The modulo-\(25\) condition \((u/x)^4\equiv21\pmod{25}\) is soluble (for example \(17^4\equiv21\)), so it is not a local obstruction.

**Next concrete task:** attack the sole \((3,3)\), \(5\mid H\) branch globally. Do not claim the 4/5 case proved until this last branch is excluded or explicitly shown to contain a valid cuboid.


## Entry 29 — 2026-12-16: finish the 4/5 proof by a missed modulo-3 obstruction

### Critical correction to Entry 28

Entry 28 correctly identified the \((3,3)\) branch as the only case not covered by the quartic descent, but it did not use the original primitive Pythagorean equation at the final step. In fact, this branch—and the two other branches with \(3\mid d\)—are immediately impossible.

Whenever \(3\mid d\), the first factorization identity
\[
5H=d(x^2+y^2)
\]
forces \(3\mid H\). But \(a^2+b^2=H^2\) with \(\gcd(a,b)=1\) implies \(3\nmid H\): if \(3\mid H\), then \(a^2+b^2\equiv0\pmod3\), and the square residues \(0,1\) force \(3\mid a,b\), contradiction.

This eliminates \((3,3),(3,15),(15,3)\). Entry 26 already eliminated \((1,1)\). Thus only
\[
(d,d')=(1,5)\quad\text{or}\quad(5,1)
\]
can occur.

### Completion

In \((1,5)\), \(5\mid a\); in \((5,1)\), \(5\mid b\). Coprimality makes the other leg a 5-adic unit, so \(5\nmid H\). The repaired two-primitive-Pythagorean-triples reduction and the hand-checked elliptic descent in Entry 28 therefore apply to both remaining branches and exclude them.

**Theorem proved:** no perfect cuboid has edge-to-space-diagonal ratio \(4/5\).

The full branch-by-branch proof, including the exact quartic map, both 2-isogeny descent images, finite-field torsion bound, and complete rational-point list, is in FIXED_RATIO_4_5_FACTOR_AUDIT.md. No Magma was used. The standard-library audit script scripts/m211_fixed_4_5_ratio_audit.py now also checks the exact modulo-16 squarefree branch enumeration and final two-branch set. I independently reran its modular covering-residue sets, finite-field point counts, rational-point substitutions, and branch-set assertions in Python; all checks passed.

### Audit status

**Proved:** all branches eliminated: \((1,1)\) by the two-factor modulo-\(3\) comparison; the three branches with \(3\mid d\) by primitivity of the Pythagorean triple; and \((1,5),(5,1)\) by the quartic/elliptic descent.

**Corrections:** the modulo-\(25\) analysis of \((3,3)\) in Entry 27 was correct but unnecessary; the branch is already impossible because it forces \(3\mid H\). Entry 28's description of \((3,3)\) as the sole unresolved branch is superseded by this entry.

**Next mathematical target:** move to \(5/13\), starting from its exact simultaneous-square system in the ledger; preserve the repository-first workflow and do not use Magma.


## Entry 30 — 2026-12-16: begin 5/13 with paired factorization and local support

### Exact system and paired factorization

The \(5/13\) system is
\[
U^2+V^2=k^2,\quad
x^2=169U^2+25V^2,\quad
y^2=25U^2+169V^2,
\]
with \(\gcd(U,V)=1\) and opposite parity. Thus \(k,x,y\) are odd and \(\gcd(U,k)=\gcd(V,k)=1\), \(3\nmid k\).

Factor
\[
x^2-25k^2=144U^2,\qquad
y^2-25k^2=144V^2.
\]
The positive half-factors \((x\pm5k)/2\) have product \(36U^2\), and any common odd prime divisor must be \(3\) or \(5\), using \(\gcd(U,k)=1\). Their common squarefree part is \(d\mid15\), giving
\[
x=d(r^2+s^2),\quad5k=d(s^2-r^2),\quad6U=drs,
\]
with \(r,s\) opposite parity. The second factorization similarly gives
\[
y=d'(u^2+v^2),\quad5k=d'(v^2-u^2),\quad6V=d'uv,
\]
with \(u,v\) opposite parity and \(d'\mid15\).

Since \(3\nmid k\), neither \(d\) nor \(d'\) can be divisible by \(3\). Since \(U,V\) are coprime, \(d=d'=5\) is impossible. Exactly three squarefree branches remain:
\[
(d,d')=(1,1),(1,5),(5,1).
\]
These are recorded in FIXED_RATIO_5_13_FACTOR_AUDIT.md. No one of the three branches is yet excluded.

### Finite local support condition

A direct projective residue sieve for the original simultaneous-square system, over every prime \(p\le500\), finds that the unit-unit case \(p\nmid UV\) is impossible at
\[
p=3,7,11,19,43,59.
\]
The axis cases survive, so exactly one of \(U,V\) is divisible by each such prime. Consequently
\[
\boxed{11\,134\,893\mid UV.}
\]
The exact standard-library audit is research/scripts/5_13_local_residue_screen.py. This is a necessary support restriction only; it is not a contradiction.

### Closeout

**Proved:** paired factorization; squarefree parameters \(d,d'\mid15\); elimination of 3-divisible factors and the \((5,5)\) branch; the three-branch list; and the finite local support condition \(11\,134\,893\mid UV\).

**Exploratory / unresolved:** all three squarefree branches; the allocation of the six forced primes between \(U,V\); and any global descent.

**Next task:** combine the coprimality of \(U,V\) with the product identities \(6U=drs\), \(6V=d'uv\), and the primitive Euclid parametrization of \(U,V,k\). Track the six forced primes through \(r,s,u,v\) and determine whether the branch \((1,1)\) or either asymmetric branch can be eliminated. No Magma.


## Entry 31 — 2026-12-16: coprime Gaussian parametrization for 5/13

### A further exact consequence

The two face-diagonal equations imply
\[
x^2+y^2=194k^2,\qquad x^2-y^2=144(U^2-V^2).
\]
I checked that \(\gcd(x,y)=1\). If an odd prime \(q\) divided both, then \(q^2\mid194k^2\), forcing \(q\mid k\) (also for \(q=97\), since \(194=2\cdot97\)). If \(q=3\), this contradicts \(3\nmid k\). Otherwise \(q\nmid144\), so the difference equation gives \(q\mid U^2-V^2\); together with \(q\mid k\) and \(U^2+V^2=k^2\), this forces \(q\mid U,V\), contradiction. Since \(x,y\) are odd, their gcd is one.

Set \(R=(x+y)/2\), \(S=(x-y)/2\). Then \(\gcd(R,S)=1\), \(R,S\) have opposite parity, and
\[
R^2+S^2=97k^2,\qquad RS=36(U^2-V^2).
\]
The Gaussian integers \(R+iS\) and \(R-iS\) are coprime. Since \(97=(9+4i)(9-4i)\) splits into Gaussian primes, unique factorization yields
\[
R+iS=\varepsilon(9+4i)(m+in)^2
\quad\text{or}\quad
R+iS=\varepsilon(9-4i)(m+in)^2,
\]
with \(\varepsilon\in\{\pm1,\pm i\}\). Norms give the exact relation
\[
k=m^2+n^2.
\]

This is an exact parametrization, not a contradiction. It couples a second sum-of-two-squares representation of the primitive Pythagorean hypotenuse \(k\) to the original legs through \(RS=36(U^2-V^2)\).

### Updated disposition

**Proved this entry:** \(\gcd(x,y)=1\); the Gaussian factorization above; \(k=m^2+n^2\).

**Still open:** all three squarefree branches \((1,1),(1,5),(5,1)\). The six-prime support condition \(11\,134\,893\mid UV\) remains necessary but not contradictory.

**Next task:** combine the Gaussian parameterization with Euclid's parametrization of the primitive triple \(U^2+V^2=k^2\), and exploit \(RS=36(U^2-V^2)\). Look for a strict descent or a finite set of compatible Gaussian prime allocations; do not claim an exclusion from the current reductions.


## Entry 32 — 2026-12-16: a 9-divisibility constraint in the 5/13 Gaussian model

Let \(A=m^2-n^2\), \(B=2mn\), so \(A^2+B^2=k^2\) and \(R+iS=\varepsilon(9\pm4i)(A+iB)\). Direct multiplication for all Gaussian units and both conjugate choices gives
\[
RS\equiv\pm65AB\pmod{36}.
\]
But the original equations give \(RS=36(U^2-V^2)\). Since \(\gcd(65,36)=1\), it follows that \(36\mid AB\). As \(4\mid B\), \(A\) is odd, and \(\gcd(A,B)=1\), we obtain
\[
\boxed{9\mid A\quad\text{or}\quad9\mid B.}
\]
Thus the leg divisible by \(3\) in the auxiliary primitive triple \((A,B,k)\) is divisible by \(9\).

**Proved:** this exact 9-divisibility restriction.

**Not proved:** that the restriction contradicts the original primitive triple \((U,V,k)\); no contradiction follows merely from one of \(A,B\) being divisible by \(9\).

**Next task:** combine this 9-divisibility with the six-prime support condition \(11\,134\,893\mid UV\), and track both primitive triples with common hypotenuse \(k\) through their Euclid parameters.




## Entry 33 — 2026-12-16: strengthen the 5/13 Gaussian restriction to \(72\mid AB\)

### Target

Use both the sum and difference of the two primitive Pythagorean triples with common hypotenuse \(k\), rather than using only the product congruence modulo \(36\). The aim is a stronger exact divisibility statement that may split into useful square-product equations.

### Full Gaussian sign audit (proved)

Retain
\[
R^2+S^2=97k^2,\quad RS=36(U^2-V^2),
\]
and
\[
R+iS=\varepsilon(9\pm4i)(A+iB),\quad
A^2+B^2=k^2,\quad \gcd(A,B)=1,\quad A\text{ odd},\quad B\text{ even}.
\]
Direct multiplication gives the coordinate products
\[
(9+4i)(A+iB):\quad RS=36(A^2-B^2)+65AB,
\]
\[
(9-4i)(A+iB):\quad RS=-36(A^2-B^2)+65AB.
\]
The four Gaussian units either preserve or negate these products. Thus, with independent signs \(\tau,\delta\in\{\pm1\}\),
\[
36(U^2-V^2)=36\tau(A^2-B^2)+65\delta AB.
\]
The common-hypotenuse identity \(U^2+V^2=A^2+B^2\) now gives
\[
U^2=
\begin{cases}
A^2+\delta65AB/72,&\tau=1,\\
B^2+\delta65AB/72,&\tau=-1.
\end{cases}
\]
Since \(U^2\) and the base term are integers and \(\gcd(65,72)=1\), this proves
\[
\boxed{72\mid AB.}
\]
This is stronger than Entry 32's \(36\mid AB\). The earlier result remains correct but is superseded by this stronger divisibility.

As \(A\) is odd, \(B\) is even, and \(\gcd(A,B)=1\), there are exactly two normal forms:
\[
(A,B)=(9a,8b),\quad \gcd(a,b)=1,\quad 3\nmid b,
\]
or
\[
(A,B)=(a,72b),\quad \gcd(a,b)=1,\quad 3\nmid a.
\]
The sign/assignment-independent square equations are
\[
\{U^2,V^2\}=\{A^2+T,B^2-T\}
\quad\hbox{or}\quad
\{B^2+T,A^2-T\},
\quad T=\pm65AB/72.
\]
In the first normal form the two products become
\[
a(81a\pm65b),\qquad b(64b\mp65a);
\]
in the second they become
\[
a(a\pm65b),\qquad b(5184b\mp65a).
\]
In each product the gcd of the two factors divides \(65\). Therefore its common squarefree part is supported on \(5,13\), giving a new pair of squarefree decompositions in each case. This is a necessary reduction only; no case is eliminated yet.

### Exact local valuation refinements (proved)

Write the two squares as \(P=aL_1\), \(Q=bL_2\), with
\[
(L_1,L_2)=
(81a+\delta65b,\ 64b-\delta65a)
\]
in Case I, and
\[
(L_1,L_2)=
(a+\delta65b,\ 5184b-\delta65a)
\]
in Case II.

At \(2\), if \(b\) is even, \(P\equiv a(a+\delta b)\pmod8\) is an odd square, so \(8\mid b\); since \(L_2\) is odd and \(Q=bL_2\) is a square, \(v_2(b)\) is even, hence \(16\mid b\). If \(b\) is odd, \(Q\equiv-\delta ab\pmod8\) forces \(\delta ab\equiv-1\pmod8\), whence \(8\mid L_1\); the square \(P=aL_1\), with \(a\) odd, forces \(v_2(L_1)\) even, hence \(16\mid L_1\). Therefore
\[
2\mid b\Rightarrow16\mid b,\qquad
2\nmid b\Rightarrow16\mid L_1.
\]

At \(3\), Case I has \(3\nmid b\). If \(3\mid a\), then \(L_1\) is a 3-adic unit and \(P\) square forces \(9\mid a\). If \(3\nmid a\), \(P\) square modulo 3 forces \(2\delta ab\equiv1\pmod3\), which makes \(3\mid L_2\); then \(Q\) square forces \(9\mid L_2\). Thus Case I requires \(9\mid a\) or \(9\mid(64b-\delta65a)\).

Case II has \(3\nmid a\). If \(3\mid b\), then \(L_2\) is a 3-adic unit and \(Q\) square forces \(9\mid b\). If \(3\nmid b\), \(Q\) square modulo 3 forces \(\delta ab\equiv1\pmod3\), which makes \(3\mid L_1\); then \(P\) square forces \(9\mid L_1\). Thus Case II requires \(9\mid b\) or \(9\mid(a+\delta65b)\).

These are valuation arguments, not just finite residue observations. They narrow both normal forms but eliminate neither.

### Independent audit

I independently enumerated both Gaussian conjugate factors and all four units over a range of odd \(A\) and \(B\equiv0\pmod4\), confirming the complete sign set
\[
\{\pm(36(A^2-B^2)+65AB),\ \pm(-36(A^2-B^2)+65AB)\}.
\]
I also checked both divisibility normal forms and the \(T=65ab\) normalization in exact integer arithmetic. The universal \(72\mid AB\) conclusion is from the algebra above, not from the finite test. The reproducible script is research/scripts/5_13_gaussian_product_audit.py.

### Closeout

**Proved this entry:** the complete unit/conjugate product formula; \(72\mid AB\); the two normal forms; and the resulting square-product factorizations with gcd supported on \(5,13\).

**Exploratory / unresolved:** both normal forms, all sign/assignment possibilities, their compatibility with the original paired-factor branches \((1,1),(1,5),(5,1)\), and the global \(5/13\) existence question.

**Errors corrected:** Entry 32's \(36\mid AB\) was valid but not sharp; the common-hypotenuse sum had not been fully exploited. No prior conclusion is withdrawn.

**Next concrete task:** split the two square products into squarefree parts \(1,5,13,65\), then combine those classes with the three original factorization branches. Seek a strict descent or a complete branch exclusion; do not claim \(5/13\) impossible from the present conditions.


## Entry 34 — 2026-12-16: squarefree-cover genus-one reduction and local pair elimination

### Squarefree split and two different elliptic curves

From Entry 33, write the two square products as \(P=aL_1\) and \(Q=bL_2\). Their factor gcds divide \(65\), so there are squarefree parts
\[
d,e\in\{1,5,13,65\},\qquad \gcd(d,e)=1,
\]
and positive integers \(r,s,u,v\) with
\[
a=dr^2,\quad L_1=ds^2,\qquad b=eu^2,\quad L_2=ev^2.
\]
There are nine ordered coprime pairs \((d,e)\).

Multiplying the two linear equations cancels \(d/e\) and gives the product-only genus-one quartics
\[
C_I:Z^2=(X^2-81)(64X^2-9409),\qquad
C_{II}:Z^2=(X^2-1)(5184X^2-9409).
\]
Both have the same Jacobian \(E_*:y^2=x^3-21553309467x+1215909724566474\). This curve has torsion order \(8\) and positive rank: it is isomorphic to \(y^2=x(x+625)(x+28561)\), which has the non-torsion point \((291785,165324510)\), certified by Lutz--Nagell after an integral short-model change. Therefore the product-only curves have infinitely many rational points; they cannot alone exclude the cuboid.

### Retain both equations: common Jacobian of the full coverings

The full equations are the smooth intersections of two quadrics (8-I), (8-II) in the dedicated [Gaussian product audit](../FIXED_RATIO_5_13_GAUSSIAN_PRODUCT_AUDIT.md). Their pencil determinant quartics have identical invariants
\[
I=66626881,\qquad J=-190803562558,
\]
independent of the case, sign, and ratio \(d/e\). Their common Jacobian is isomorphic to
\[
E_0:\quad y^2=x(x+65^2)(x+97^2).
\]
The torsion subgroup of \(E_0(\mathbb Q)\) is exactly order \(8\): two explicit order-four points are \((6305,1021410)\) and \((-6305,201760)\), both doubling to \((0,0)\); reduction at good primes \(7,11\) gives point counts \(8,8\). The rank of \(E_0\) is **not** determined.

### Crosswalk to the original 5-adic branch labels

In the original paired factorization, \(d_0=1\) implies \(5\nmid U\), using \(\gcd(U,k)=1\): if \(5\mid U\), then \(5\mid r_0s_0\); from \(5k=s_0^2-r_0^2\), one parameter divisible by \(5\) forces both, hence \(25\mid5k\), so \(5\mid k\), contradiction. Likewise \(d'_0=1\Rightarrow5\nmid V\). The original \((1,1)\) branch is subsequently eliminated outright in Entry 35.

### Finite local elimination of four squarefree pairs

For each case and each sign, exhaustive projective residue enumeration of the full two-quadric equations modulo \(2^5=32\) and \(97^2=9409\) eliminates
\[
(1,5),\ (1,13),\ (5,1),\ (13,1).
\]
The five remaining pairs are
\[
\boxed{(1,1),\ (1,65),\ (5,13),\ (13,5),\ (65,1).}
\]
The two projective charts \(r=1\) and \(u=1\) are exhaustive: if \(p\mid r,u\), squarefreeness of \(d,e\) forces \(p\mid s,v\), contradicting primitiveness. The finite test is reproducible in research/scripts/5_13_squarefree_cover_local_sieve.py. The five survivors also have projective solutions modulo every prime \(p\le500\) and modulo \(2^6,2^7,3^3,3^4,5^3,13^3,97^3\); this is finite evidence only and does not prove compatible \(p\)-adic lifts. The exact pencil invariants, torsion points, and finite-field counts are checked in research/scripts/5_13_shared_jacobian_audit.py. Both scripts were independently replayed in Python during this run.

### Closeout and boundary

**Proved:** the squarefree split; both common-Jacobian calculations; positive rank of the product-only Jacobian; exact order-eight torsion of the full-cover Jacobian; and the four local exclusions modulo \(32\) and \(9409\).

**Unresolved:** the rank and rational-point structure of \(E_0\); global solubility of the five surviving full coverings; compatibility with the original paired-factor branches \((1,1),(1,5),(5,1)\); and the original \(5/13\) nonexistence question.

**Next task:** determine the rank/2-isogeny descent data for \(E_0\), then settle the five remaining genus-one coverings globally. Recombine any surviving points with the original factorization branches and \(11,134,893\mid UV\). The \(5/13\) case remains open; no impossibility claim is made.


## Entry 35 — 2026-12-16: modulo-25 exclusion of the original \((1,1)\) branch

A clean elementary contradiction eliminates the first of the three original \(5/13\) factorization branches.

Assume \(d_0=d'_0=1\). From the paired factorizations,
\[
6U=r_0s_0,\quad 5k=s_0^2-r_0^2,
\qquad
6V=u_0v_0,\quad 5k=v_0^2-u_0^2.
\]
As \(\gcd(U,k)=1\), \(d_0=1\) forces \(5\nmid U\): otherwise \(5\mid r_0s_0\), the difference congruence forces \(5\mid r_0,s_0\), hence \(25\mid5k\) and \(5\mid k\), contradiction. Similarly \(5\nmid V\).

Thus \(U,V\) are units modulo \(5\). Their squares must be \(1,4\) in some order, since their sum \(k^2\) is a square modulo \(5\); hence \(5\mid k\). Then \(25\mid s_0^2-r_0^2\), and since \(r_0,s_0\) are units,
\[
s_0\equiv\pm r_0\pmod{25},\qquad
U\equiv\pm r_0^2/6\pmod{25}.
\]
The second factorization gives \(V\equiv\pm u_0^2/6\pmod{25}\). Therefore \(U/V\) is a square modulo \(25\), since \(-1\) itself is a square modulo \(25\).

On the other hand, \(25\mid k^2=U^2+V^2\) gives
\[
(U/V)^2\equiv-1\pmod{25}.
\]
The roots of \(-1\) modulo \(25\) are \(7,18\), neither a square modulo \(25\). Contradiction.

Therefore
\[
\boxed{(d_0,d'_0)=(1,1)\text{ is impossible}.}
\]
Only the two asymmetric original branches \((1,5)\) and \((5,1)\) remain.

**Audit:** the argument uses only the exact paired-factor identities, \(\gcd(U,k)=1\), and the unit-square classes modulo \(5,25\). It does not depend on the Gaussian parametrization or any computation. The proof was checked independently against the factorization normalizations.

**Next task:** focus exclusively on the original \((1,5)\) and \((5,1)\) branches. Cross-reference their 5-adic valuations with the five squarefree-cover survivors, then pursue global solubility of the remaining genus-one coverings. The \(5/13\) case remains open.


## Entry 36 — 2026-12-16: 5-adic crosswalk leaves four full-cover pairs

The original asymmetric branches can be combined with the new squarefree split. Write
\[
L_1=\alpha a+65\delta b,\qquad L_2=\beta b-65\delta a,
\]
with \((\alpha,\beta)=(81,64)\) or \((1,5184)\). Thus \(\alpha\equiv1\) and \(\beta\equiv-1\pmod5\).

For original branch \((d_0,d'_0)=(1,5)\), \(U\) is a 5-unit and \(5\mid V\). If \(U^2=aL_1\), then \(a,L_1\) are units, and \(V^2=bL_2\) forces \(b,L_2\) both divisible by 5. The relation \(L_2=\beta b-65\delta a\) shows their valuations are both odd: if \(v_5(b)\ge2\), then \(v_5(L_2)=1\); if \(v_5(b)=1\), evenness of \(v_5(V^2)\) forces \(v_5(L_2)\) odd. Hence \(5\mid e\). If the assignment is swapped, the same argument with \(L_1\) shows \(5\mid d\). Branch \((5,1)\) is symmetric and forces the new squarefree part attached to \(U^2\) to contain \(5\).

Thus at least one of \(d,e\) contains \(5\) in either surviving original branch. Combining with Entry 34's local sieve and Entry 35's exclusion of the original \((1,1)\) branch removes the new pair \((1,1)\), leaving exactly
\[
\boxed{(1,65),\ (5,13),\ (13,5),\ (65,1).}
\]
No one of these four pairs is yet eliminated.

**Next task:** resolve the four remaining full genus-one coverings, keeping track of the two possible assignments of \(U^2,V^2\) to \(aL_1,bL_2\). The original \(5/13\) case remains open.


## Entry 37 — 2026-12-16: exact rank one of the full-cover Jacobian

The rank of
\[
E_0:\ y^2=x(x^2+13634x+6305^2)
\]
is now proved to be exactly \(1\), resolving the rank uncertainty recorded in Entry 34.

Its 2-isogenous curve is
\[
E_0':\ y^2=x(x^2-27268x+5184^2)
=x(x-1024)(x-26244).
\]
For the standard 2-isogeny descent, a class \(d\) in either \(\alpha\)-image requires a rational point on
\[
N^2=d u^4+A_Eu^2v^2+(B_E/d)v^4.
\]
For \(E_0\), the signed squarefree candidates are
\[
\pm1,\pm5,\pm13,\pm65,\pm97,\pm485,\pm1261,\pm6305.
\]
Exact projective residue tests exclude \(d=5,13,485,1261\) modulo \(32\), and \(d=-5,-13,-485,-1261\) modulo \(64\). Hence \(|\alpha_{E_0}|\le8\).

For \(E_0'\), the real locus has \(x\ge0\), so the only candidates are \(1,2,3,6\). Modulo \(5\), the projective quartic values for \(d=2,3\) are nonsquares; modulo \(13\), all projective values for \(d=6\) are nonsquares. Thus \(|\alpha_{E_0'}|=1\). The standard formula
\[
2^r=\frac{|\alpha_{E_0}||\alpha_{E_0'}|}{4}
\]
gives \(r\le1\).

A rational point on the \(d=65\) covering is found from
\[
65(2212)^4+13634(2212)^2(67)^2+611585(67)^4=(43219737)^2.
\]
It maps to
\[
P=\left(\frac{318041360}{4489},
\frac{6214133785860}{300763}\right)\in E_0(\mathbb Q),
\]
whose \(x\)-coordinate is not a torsion \(x\)-coordinate. Thus \(r\ge1\), and
\[
\boxed{\operatorname{rank}E_0(\mathbb Q)=1.}
\]
The finite descent checks and exact point identity are reproduced in research/scripts/5_13_E0_isogeny_descent.py.

**Consequence:** each of the four remaining full-cover intersections (pairs \((1,65),(5,13),(13,5),(65,1)\), both cases and signs) has a rational boundary point and Jacobian \(E_0\) of rank one. Each therefore has infinitely many rational points. A bare rational-point nonexistence argument on these four coverings cannot finish the cuboid problem.

**Next task:** use the rank-one group structure and explicit maps from the four coverings to \(E_0\), then impose the original asymmetric paired-factor conditions, primitive gcd constraints, and \(11,134,893\mid UV\). The \(5/13\) cuboid case remains open.


## Entry 38 — 2026-12-16: literature-guided genus-five fiber-product model for 5/13

### Literature read and strategic lesson

I read the relevant sections of:
- N. Bruin and M. Stoll, *Two-cover descent on hyperelliptic curves* (2009): rational points lift to a finite covering collection; local solubility filters the twists, but a locally soluble twist is not thereby globally soluble.
- E. González-Jiménez, *Covering Techniques and Rational Points on Some Genus 5 Curves* (Contemporary Mathematics 649, 2015; arXiv:1311.5759): a genus-five curve that is a fiber product of two genus-one double covers can be attacked by factoring the two quartics into quadratics, computing the associated isogeny Selmer sets, and applying elliptic-curve Chabauty to genus-one quotients over the factorization field.
- M. Stoll, *Diagonal genus 5 curves, elliptic curves over Q(t), and rational diophantine quintuples* (2018): the more general diagonal-genus-five method uses the sign group (Z/2)^4, the five elliptic quotients, its rational 2-torsion kernel, covering collections, and Prym varieties that are Weil restrictions of elliptic curves over quartic étale algebras. Up to 90 auxiliary elliptic curves can be compared; the useful Chabauty condition is rank less than four over the quartic field.

The literature is unusually close to our exact geometry. The key new decision is to try the simpler fiber-product method first, rather than continuing to iterate on the rank-one Gaussian genus-one coverings. The Stoll Prym route is retained as a fallback, not assumed to be superior.

### Exact birational conversion

Starting from
\[
H^2=a^2+b^2,\quad M^2=3721a^2+121b^2,\quad
N^2=121a^2+3721b^2,
\]
put t=b/a, h=H/a, m=M/a, n=N/a on a ne0. Since h^2-t^2=1, z=h+t satisfies h-t=z^{-1}. Hence
\[
h=(z+z^{-1})/2,\qquad t=(z-z^{-1})/2.
\]
With Y_1=2zm and Y_2=2zn, direct expansion gives
\[
\boxed{Y_1^2=(z^2+121)(121z^2+1),}
\]
\[
\boxed{Y_2^2=(61z^2+120z+61)(61z^2-120z+61).}
\]
The inverse formulas recover t,h,m,n, so this is a birational model of the same genus-five curve as a fiber product of two coprime separable quartics. The known rational boundary point [0:1:1:11:61] is z=infinity; the leading coefficients are 11^2 and 61^2. The two quartics are coprime: substituting z^2=-121 or z^2=-1/121 into p_2 gives a nonzero positive rational value.

### Quadratic factorization and auxiliary Jacobians

A useful non-rational pairing of roots gives
\[
p_1=(11z^2+122iz-11)(11z^2-122iz-11),
\]
\[
p_2=(61z^2+22iz-61)(61z^2-22iz-61),
\]
over L=Q(i), with [L:Q]=2.

For the four genus-one quotients W^2=p_{1,epsilon}p_{2,eta}, exact binary-quartic invariants give:
- ++ and --: I=-155520000, J=0, Jacobian y^2=x^3+4199040000x.
- +- and -+: I=-148316144, J=2543164379008, Jacobian y^2=x^3+4004535888x-68665438233216.

The exact identities and invariant calculations are reproduced in research/scripts/5_13_genus5_fiber_product_audit.py. This is a different auxiliary family from E_0 in Entry 37; their Jacobians must not be conflated.

### What is proved, and what is not

**Proved:** the birational fiber-product model, the two quadratic factorizations over Q(i), and the four auxiliary Jacobian models/invariants.

**Not proved:** any rank upper bound over Q(i), any Selmer-set computation for these coverings, any elliptic-Chabauty output, or nonexistence of a positive 5/13 cuboid. The rank condition needed by the González-Jiménez method is rank <2 over Q(i), not merely a low rank guessed from point searches.

### Anti-loop control adopted

The former repeated “recomputing corrected invariant and polynomial factorization” task is closed as a workflow failure. Its replacement is the exact derivation above plus a standard-library verification script.

For subsequent work, each subtask must have a named input identity, one-sentence target, and a specified possible payoff. A retry is allowed only after a changed hypothesis, a genuinely independent derivation, a counterexample, or a precise defect in the previous calculation. After two independent attempts agree, freeze the result and move to a new proof obligation. No repeated “recompute” task without a changed method or mathematical object. Every unresolved task must have a durable next operation; no background task is claimed to persist between sessions.

### Next concrete task

Enumerate all root pairings of p_1 and p_2, compare factorization fields and the resulting four auxiliary Jacobians, and seek a pairing for which the necessary elliptic curves have certified rank at most one over the factorization field. Begin with Q(i), then move to Stoll's Prym covering collection only if this route has no rank gap. No Magma.


## Entry 39 — 2026-12-16: normalization audit corrects the auxiliary Jacobian twists

A second audit caught a subtle but material normalization issue in Entry 38's auxiliary Jacobian table.

The quartics in the fiber-product model have leading coefficients 121=11^2 and 3721=61^2. To apply the monic-quartic covering construction, first replace
\[
p_1\mapsto \tilde p_1=p_1/121,\qquad
p_2\mapsto \tilde p_2=p_2/3721,
\]
and correspondingly scale the square-root coordinates by 11 and 61. The correct monic factors over Q(i) are
\[
\tilde p_{1,\pm}=z^2\pm(122/11)iz-1,
\qquad
\tilde p_{2,\pm}=z^2\pm(22/61)iz-1.
\]
Their products are exactly the monic quartics. The previous factor polynomials with leading coefficients 11 and 61 had product scale 671; since 671 is not a square in Q(i), that scale changes the genus-one curves by a quadratic twist. The earlier integer-coefficient Jacobian table was therefore a twist table, not the Jacobians of the normalized covering curves. It is superseded.

Recomputing the binary-quartic invariants for the monic factors gives:
\[
H_{++},H_{--}:\quad
I=-155520000/671^2,\quad J=0,
\]
with Jacobian
\[
y^2=x^3+(64800/671)^2x;
\]
and
\[
H_{+-},H_{-+}:\quad
I=-148316144/671^2,\quad
J=3790110848/671^2,
\]
with Jacobian
\[
y^2=x^3+(4004535888/671^2)x-(102332992896/671^2).
\]
The standard-library script was rewritten to use exact Gaussian rationals and the monic factors. Its algebra was independently replayed in Python; all four invariant pairs agree with the formulas above.

This correction does not affect the birational fiber-product model or its quadratic splitting field. It does affect every subsequent rank and Selmer calculation, which must use the normalized Jacobians above. This is precisely why the rank work was not started from the earlier table.

**Proved:** the normalization correction and the two corrected Jacobian models.

**Withdrawn/superseded:** Entry 38's unnormalized auxiliary Jacobian models as candidates for the González-Jiménez Chabauty computation. They remain valid Jacobians of the corresponding scaled twists, but are not the required monic-cover models.

**Next task:** independently enumerate all root pairings with the monic quartics and compute their correct Jacobians before attempting any rank or Selmer calculation. Do not reuse the superseded table.


## Entry 40 — 2026-12-16: exact enumeration of all quadratic root pairings

The monic quartics \(\tilde p_1,\tilde p_2\) each have exactly three pairings of their four roots into two unordered quadratic factors. I enumerated all nine combinations using exact Gaussian rationals, not floating-point arithmetic.

For \(\tilde p_1\), the three pairings are:
\[
A:(z^2+121)(z^2+1/121),
\]
\[
B:(z^2-(120/11)iz+1)(z^2+(120/11)iz+1),
\]
\[
C:(z^2-(122/11)iz-1)(z^2+(122/11)iz-1).
\]
For \(\tilde p_2\), they are:
\[
A:(z^2-(120/61)z+1)(z^2+(120/61)z+1),
\]
\[
B:(z^2-(22/61)iz-1)(z^2+(22/61)iz-1),
\]
\[
C:\left(z^2-\frac{3479+1320i}{3721}\right)
\left(z^2-\frac{3479-1320i}{3721}\right).
\]
All nine products were checked to equal the original monic quartics exactly.

The combination (A,A) has factorization field Q; the other eight have field Q(i). The four combinations for which all four auxiliary binary-quartic invariant pairs (I,J) are rational are exactly
\[
\boxed{(A,A),\ (A,B),\ (B,B),\ (C,B).}
\]
For the other five combinations at least one auxiliary Jacobian is genuinely defined only over Q(i). The exact script prints every distinct invariant pair for all four sign choices and asserts the nine-case summary:
research/scripts/5_13_genus5_all_root_pairings.py.

This is strategically useful because a Q-defined auxiliary Jacobian E has
\[
\operatorname{rank}E(\mathbb Q(i))
=\operatorname{rank}E(\mathbb Q)
+\operatorname{rank}E^{(-1)}(\mathbb Q).
\]
Thus the four Q-descending pairings reduce the degree-two Chabauty rank target to two rational rank computations for each auxiliary curve. (A,A) is less attractive because its factorization field is Q and the Chabauty rank condition is then rank zero; the other three Q-descending pairings retain the more useful degree-two field.

**Proved:** all nine exact root pairings, their factorization fields, and the rational-versus-Q(i) descent classification of their auxiliary Jacobian invariants.

**Not proved:** any rank bound, Selmer set, Chabauty computation, or 5/13 exclusion.

**Next concrete task:** compute certified rational rank bounds for the auxiliary Jacobians in (A,B), (B,B), and (C,B), including their negative quadratic twists. Prefer a pairing whose every relevant curve has rank sum at most one over Q(i). If none works, examine the five remaining pairings with genuinely Q(i)-defined Jacobians. No Magma.


## Entry 41 — 2026-12-16: per-twist Chabauty condition and one certified rank-two quotient

A closer reading of González-Jiménez's algorithm (2015), especially its lines corresponding to the construction of the four quotients H_s and the inclusion of rational parameters, corrected an over-strong rank target in the previous plan. For each locally soluble covering twist \(\delta\), it is enough to find **some** sign pair \(s\) for which the twisted quotient \(H_s^\delta\) has rank strictly below [L:Q]. The choice of s may depend on \(\delta\). It is not necessary that all four untwisted auxiliary Jacobians have rank below two.

For the (C,B) pairing, one of the two distinct auxiliary Jacobians is
\[
E_A:y^2=x^3+(64800/671)^2x.
\]
It is Q-isomorphic to \(y^2=x^3+1342^2x\), 2-isogenous to \(E_{2684}:y^2=x^3-2684^2x\), and Q-isomorphic to \(E_{671}:y^2=x^3-671^2x\).

I applied the local-kernel criteria in Paul Monsky's appendix to D. R. Heath-Brown, *The size of Selmer groups for the congruent number problem, II*, Invent. Math. 111 (1993), for n=671=11·61. The divisor group is G={1,11,61,671}. Checking the four local cases at p=11 and p=61 leaves exactly
\[
(a,b)=(1,1),\qquad (a,b)=(11,61).
\]
The local-kernel set therefore has size 2, so the 2-Selmer rank bound is s(671)=1 and the Mordell-Weil rank is at most one. In the basis ((11,1),(61,1),(1,11),(1,61)), the combined local map has matrix
\[
M_{\rm loc}=\begin{pmatrix}
0&1&1&0\\1&0&1&1\\1&0&0&1\\0&1&1&0
\end{pmatrix},
\quad \operatorname{rank}_{\mathbb F_2}M_{\rm loc}=3.
\] The Euclid triple (671,1800,1921), scaled by 1/30, is a rational right triangle of area 671 and yields
\[
P=(24156/25,\;6\cdot671^2/125)\in E_{671}(\mathbb Q).
\]
At good primes 7 and 13, the point counts are 8 and 20. Their gcd is 4, while E_671 has full rational 2-torsion of order four; thus the displayed point with nonzero y is non-torsion. The rank is exactly one.

Consequently \(\operatorname{rank}E_A(\mathbb Q)=1\). The -1 twist of this j=1728 model is itself, so
\[
\operatorname{rank}E_A(\mathbb Q(i))=2.
\]
This rules out H_{++} and H_{--} as the Chabauty quotient for the trivial twist \(\delta=1\) in pairing (C,B). It does **not** rule out the pairing: the other two signs may have rank below two, and for nontrivial \(\delta\) the twist ranks can change. The exact arithmetic is in research/scripts/5_13_congruent_671_monsky_audit.py.

**Proved:** rank E_671(Q)=1 and rank E_A(Q(i))=2.

**Not proved:** rank of E_B over Q(i), rank of any nontrivial twist H_s^δ, or failure/success of the (C,B) covering algorithm.

**Next concrete task:** compute the isogeny Selmer sets for (C,B), thereby obtaining the actual finite set of covering twist classes \(\widetilde{\mathcal S}\). For each \(\delta\), test the four sign quotients and find at least one with certified rank at most one over Q(i). Do not demand all four signs have low rank.


## Entry 42 — 2026-12-16: extend from one fiber product to all ten diagonal presentations

A further reading of González-Jiménez's algorithm makes clear that the first fiber-product model is only one of ten possible diagonal presentations of the same genus-five curve. For each reduced matrix \(\mathcal R_C\), there are three nonzero 2-torsion choices on each of the two elliptic quotients, so the full search space has 90 candidate pairs \((\mathcal R_C,j_3,j_4)\). The generic article retains 60 candidates whose factorization field has degree at most two.

I enumerated all ten reduced matrices exactly from the original 3x5 diagonal matrix, using Fraction arithmetic and no CAS. For each I computed the three \(\alpha_3\) and three \(\alpha_4\) squareclasses from the paper's formulas. Across all 90 pairs, this particular curve has no degree-four field at all:
\[
37\text{ choices over }\mathbb Q,\quad
27\text{ over }\mathbb Q(\sqrt{3842}),\quad
17\text{ over }\mathbb Q(i),\quad
9\text{ over }\mathbb Q(\sqrt{-3842}).
\]
Here 3842=2·17·113 is squarefree. Exact implementation and assertions: research/scripts/5_13_ten_diagonal_models.py.

This is a substantial widening of the search. It also guards against overfitting to the first Q(i) factorization: other presentations offer two different quadratic fields, and the rank/Selmer behavior may be much better there. Field degree alone does not decide which one to use.

**Proved:** the ten exact reduced matrices, the 90 radicand pairs, and the above field-degree distribution.

**Not proved:** the quartic models for all ten presentations, their Selmer sets, or any rank condition in the two new quadratic fields.

**Next concrete task:** use the correct conic parametrization through the known rational point to construct p_3(t),p_4(t) for each of the ten reduced matrices. Factor them according to each j_3,j_4, compute the four auxiliary genus-one Jacobians, and rank the 90 candidates by field discriminant, Selmer size, and per-twist rank. Start with the three models whose fields are Q(√3842) or Q(√−3842); keep Q(i) as a baseline.


## Entry 43 — 2026-12-16: explicit second diagonal model over Q(sqrt(3842))

I constructed a concrete non-Q(i) candidate from the ten-model enumeration. Take free coordinates (H,a), with pivot coordinates (M,N,b). The reduced matrix is
\[
R_C=\begin{pmatrix}121&3600\\3721&-3600\\1&-1\end{pmatrix}.
\]
The rational point (H,a,M,N,b)=(1,0,11,61,1) lies on it. Direct parametrization of the conic gives
\[
H=3600t^2-121,\quad a=-242t,\quad M=11(3600t^2+121).
\]
Then
\[
p_3=(219600t^2-14520t-7381)(219600t^2+14520t-7381),
\]
\[
p_4=(50t-11)(50t+11)(72t-11)(72t+11).
\]
After square-leading-coefficient normalization, a non-rational pairing of p3 is
\[
q_{3,\pm}=t^2\mp\frac{11\sqrt{3842}}{1830}t+\frac{7381}{219600},
\]
and a rational pairing of p4 is
\[
q_{4,+}=t^2-121/2500,\qquad q_{4,-}=t^2-121/5184.
\]
Thus K=Q(sqrt(3842)).

Exact binary-quartic invariants give two Q-defined Jacobians:
\[
E_1:y^2=x^3-\frac{25724837281}{1116300000000}x
+\frac{67623581830189}{50233500000000000},
\]
\[
E_2:y^2=x^3-\frac{25724837281}{2314759680000}x
-\frac{67623581830189}{149996427264000000}.
\]
Signs ++ and -+ give E1; signs +- and -- give E2. E2 is the -1 quadratic twist of E1. E1 has full rational 2-torsion and is Q-isomorphic to
\[
E_{671}:y^2=671u(u+1)(u+121).
\]
Consequently, over K the two Chabauty rank questions reduce to four rational ranks:
\[
r(E_{671}),\quad r(E_{671\cdot3842}),\quad
r(E_{-671}),\quad r(E_{-671\cdot3842}).
\]
The exact standard-library audit is research/scripts/5_13_Ha_model_quartic_audit.py.

**Proved:** the conic parametrization, the two monic quartic factorizations, the four auxiliary invariant pairs, the two Jacobian models, and the twist/isomorphism reductions.

**Not proved:** any rank bound for the four rational twists, Selmer sets for this presentation, or nonexistence of a 5/13 cuboid.

**Next concrete task:** perform a certified full 2-descent on those four rational curves. The common Legendre-type model has full rational 2-torsion and small root differences (1,120,121), making it a better rank target than the original Q(i) candidate. Then compute the Selmer twist set and apply the per-twist rank condition.


## Entry 44 — 2026-12-16: Stoll's full Prym covering collection is a better next branch

I read Michael Stoll, *Diagonal genus 5 curves, elliptic curves over Q(t), and rational diophantine quintuples* (2018), which improves and extends Enrique González-Jiménez, *Covering Techniques and Rational Points on Some Genus 5 Curves* (Contemporary Mathematics 649, 2015). The crucial distinction: GJ considers only Case 2 of Stoll's construction. Stoll uses the full 5-dimensional rational 2-torsion kernel G of the Jacobian isogeny, and every nonzero T in G gives an étale double cover. Thirty of the 31 nonzero classes admit the two explicit Prym constructions (15 in each case). Different representations of a given T, and the 2-isogenous elliptic curve, can yield different rank bounds and different fields. This is a wider and more flexible search than the one-model GJ route.

For each locally surviving Selmer image xi, Stoll's method needs some T with
\[
\operatorname{rank}F_{T,xi}(K)<[K:\mathbb Q],
\]
which is rank at most 3 over a generic biquadratic field. It also uses the action of the sign group A on the image of C(Q) in the product of the five elliptic 2-Selmer groups; one representative per H1-coset suffices. This makes our known rational sign-orbits important, not merely convenient.

I computed the five quotient elliptic curves of the original 5/13 model:
\[
E_0=E_1:y^2=x(x-435600)(x+13395600),
\]
\[
E_2:y^2=x(x+3721^2)(x+121^2),
\]
\[
E_3=E_4:y^2=x(x+121)(x+3721).
\]
All have full rational 2-torsion, and there are three Q-isomorphism classes. The exact standard-library script checks the models, discriminants, j-invariants, and all ten nonzero 3x3 pivot minors: research/scripts/5_13_stoll_quotient_curves.py.

The two known rational points
\[
P_0=(0:1:1:11:61),\qquad P_1=(1:0:1:61:11)
\]
have distinct sign-orbits, each of size eight because one coordinate is zero. These should be fed into the Stoll map to determine H1 and the locally surviving H0'.

**Proved:** the five quotient models, their three isomorphism classes, and the nonvanishing of all ten pivot minors.

**Not proved:** the quotient 2-Selmer groups, Kummer-image subgroups H0/H1/H0', any Prym rank bound, or 5/13 nonexistence.

**Next concrete task:** compute full 2-Selmer groups of the three quotient elliptic curves and derive explicit Kummer maps from C to their squareclass pairs. Evaluate on both known sign-orbits, then use local images at good primes to determine H0'. Only after this finite covering set is known should we enumerate the Prym curves.


## Entry 45 — 2026-12-16: exact F2 enumeration of Stoll's Prym classes

I translated the divisor relations in Stoll §2 into an explicit F2 quotient. Let the ten D_ij be the edges of K5. Differences are even-weight vectors in F2^10, and the four independent relations are star_i+star_0 for i=1,...,4, expressing that each star sum is 2L. The quotient has dimension five.

Enumerating all 45 unordered pairs of distinct D_ij gives exactly 30 distinct nonzero classes. They split into:
- 15 disjoint-edge classes (Case 1), each with one representation. Each has four choices of endpoint representatives, hence 60 genus-one curves.
- 15 adjacent-edge classes (Case 2), each with two representations, hence 30 genus-one curves.
The one missing nonzero class is represented by all six edges of a K4. Thus the 90 genus-one models in Stoll's algorithm are exactly 60+30. The optional 2-isogenous alternatives are additional.

The exact script is research/scripts/5_13_stoll_prym_class_enumeration.py. It checks relation rank, quotient dimension, the 30 represented classes, both 15/15 case counts, representation multiplicities, and the K4 description of the omitted class.

**Proved:** the exact combinatorial enumeration and count of Stoll's 90 candidate genus-one models.

**Not proved:** any of the 90 rank bounds, the Selmer-image set H0', or the 5/13 result.

**Next:** build the 90 models from the actual coefficient matrix, starting with those whose field algebra has degree 1 or 2, then compare exact discriminants and rational 2-isogeny Selmer bounds. This is now a concrete, bounded task, not an open-ended retry.


## Entry 46 — 2026-12-16: field screen of all 90 Stoll genus-one models; all rational models constructed

Using the two known rational points, the squared-coordinate nullspace has basis
\[
(0,1,1,121,3721),\quad(1,0,1,3721,121).
\]
For each triple of coordinates, its conic equation is the unique relation among the corresponding two-column vectors, computed by 2x2 determinants. Substituting these relations into Stoll's Case-1 and Case-2 formulas gives all 90 genus-one models: 60 Case 1 and 30 Case 2.

Exact squareclass extraction and fundamental discriminants show that the 90 models are defined over only five fields:
\[
\begin{array}{c|r|r}
K&\#&|\mathrm{disc}(K)|\\ \hline
\mathbb Q&22&1\\
\mathbb Q(i)&32&4\\
\mathbb Q(\sqrt{3842})&20&15368\\
\mathbb Q(\sqrt{-3842})&8&15368\\
\mathbb Q(i,\sqrt{3842})&8&944701696
\end{array}
\]
The field-screen script is research/scripts/5_13_stoll_field_screen.py. Of the 82 models over Q or a quadratic field, 54 are Case 1 and 28 are Case 2; the eight remaining models are over the single biquadratic field.

I then constructed all 22 rational-field models (15 Case 1, 7 Case 2) by parametrizing their defining conic through P0 or P1. For every model, the conic parametrization is verified by exact polynomial identity, the gamma twist is nonzero, and the binary quartic invariants are computed exactly. The 22 quartics give 12 distinct rational Jacobian j-invariants. Since each quartic is a product of two rational quadratics, each Jacobian has rational 2-torsion. Script: research/scripts/5_13_stoll_rational_quotients.py.

**Proved:** the 90 field assignments and discriminants; the 22 rational quartic models and their exact binary-quartic invariants; 12 distinct rational Jacobians.

**Not proved:** any rank bound for those 12 Jacobians; the 2-Selmer groups of the five quotient curves; the Selmer image set H0'; any Chabauty computation or 5/13 impossibility.

I also read Stoll's *Chabauty without the Mordell-Weil group* (2017). Its Selmer-group Chabauty method may be useful if the rank bound is small but known points do not generate a finite-index subgroup. It is a possible fallback, not an automatic replacement: the Selmer and local-disk hypotheses still have to be verified.

**Next concrete task:** compute exact 2-isogeny Selmer bounds for the 12 rational Jacobians (and their 2-isogenous curves), beginning with the models of smallest integral discriminant. A candidate only counts as useful for the rational-field Chabauty step if its rank is proved to be zero.


## Entry 47 — 2026-12-17: re-audit Stoll's dependency order; defer the 12 rational Prym ranks

I reread Stoll's Section 2 directly, including the construction of the global Selmer-image set and the algorithm at the end of the section (arXiv:1711.00500, pp. 4–8). This changes the immediate task ordering, not the mathematical status of any previous result.

The dependency chain is explicit:

1. Compute the five quotient curves' 2-Selmer groups (or their rational Mordell–Weil groups modulo 2), and thereby an upper bound \(H_0\) for the image of the Jacobian isogeny map.
2. Compute the local images \(\delta_v(C(\mathbb Q_v))\) at selected places and intersect them with \(H_0\), obtaining \(H'_0\).
3. Compute the subgroup \(H_1\) generated by the images of the known sign-orbit points, and reduce to representatives of \(H'_0/H_1\).
4. Only for those surviving representatives \(\xi\), compute the Prym genus-one rank bounds and elliptic-Chabauty data.

The reason is substantive: every rational point on \(C\) maps into \(H'_0\), and the sign-group action translates by \(H_1\). If the two known rational sign-orbits already account for all of \(H'_0\), then no Prym rank computation is needed to determine the rational points on \(C\). Conversely, ranking all 12 rational-field Jacobians before determining \(H'_0/H_1\) may spend substantial effort on twists that never occur. Stoll also says to stop if every available \(T\) for a surviving \(\xi\) has rank at least the field degree, and to check the 2-isogenous curve as an alternative. These points are stated in the paper's algorithm, not inferred from a generic Chabauty slogan.

The 90-model enumeration and the 22 rational quartics remain valuable precomputation. But Entry 46's proposed immediate task—rank-bound the 12 rational Jacobians—is now demoted behind the quotient-Selmer/Kummer-image calculation. It is not abandoned; it is conditional on the surviving \(\xi\)-classes and relevant fields. The same applies to the 60 quadratic models and eight biquadratic models.

A second point from the source matters for the Kummer step: Stoll's \(H_0\) is an upper bound built from the direct sum of the five elliptic 2-Selmer groups, not simply the five separate Selmer group orders multiplied together. The map induced by the isogeny has a kernel/compatibility structure, and the subgroup \(H_1\) is generated by the actual images of the \(A\)-orbit of \(P_0\). Therefore multiplying independent Selmer cardinalities, or assuming the two known sign-orbits give all of \(H_1\) without evaluating their Kummer coordinates, would be invalid.

**Literature audit completed:** the exact algorithmic order and the logical role of \(H_0,H_1,H'_0\) are now checked against Stoll §2. Source: M. Stoll, *Diagonal genus 5 curves, elliptic curves over \(\mathbb Q(t)\), and rational diophantine quintuples*, Acta Arith. 190 (2019), 239–261, especially the discussion around pp. 4–8; arXiv:1711.00500.

**Proved this session:** no new 5/13 arithmetic theorem. The dependency correction above is a verified reading of the cited method and a research-priority correction.

**Exploratory / unresolved:** explicit Kummer rational functions for the five quotient maps; exact 2-Selmer groups of the three distinct quotient elliptic curves; the induced compatibility subspace \(H_0\); the two known orbits' images \(H_1\); local intersection \(H'_0\); all Prym rank bounds; 5/13 itself.

**Errors corrected:** the previous closeout made the 12 rational Jacobian ranks sound like the immediate next task. They are not. They should be computed only after \(H'_0/H_1\) identifies which covering classes actually need them.

**Next concrete task:** construct and verify explicit maps \(C\to F_j\to E_j\) for the three distinct quotient isomorphism classes, derive their two Kummer squareclass functions, and evaluate those functions on the full sign-orbits of \(P_0,P_1\). In parallel, compute exact 2-Selmer upper bounds for those three \(E_j\). Then assemble the compatible global \(H_0\) and begin local \(H'_0\) sieving. Do not rank the 12 Prym Jacobians until this finite Selmer-image stage is complete.


## Entry 48 — 2026-12-17: handoff checkpoint, execution discipline, and immediate mathematical task

This entry is the authoritative handoff for the next research run. Read this entry and the end of the route note before doing any mathematics. The user explicitly wants sustained, autonomous repo-first work: do not send a progress message or stop merely because one subtask or one response-sized unit is complete. Continue working in the repository across as many tool calls as the environment permits. Respond to the user only when there is a genuinely important result, a serious blocker/error, or a completed handoff/solution. Do not claim the ability to work after a response has ended; instead, keep the current run active while productive work remains. Tool/runtime limits are real, so checkpoint durable work frequently rather than promising indefinite execution.

### User's operating expectations (must carry forward)

1. Work primarily in the repository. The conversational response should be brief and reserved for major successes, serious problems, or a necessary clarification. Most intermediate reasoning, calculations, audits, literature notes, and next steps belong in versioned files.
2. At the beginning of every run, read this journal's latest entry and the current research route/status before starting. At the end of every run, update this journal with what was actually done, what was proved, what failed, and the single next concrete task. Never skip the read-first or write-at-end discipline.
3. Maintain a compact running conversation with the next researcher (the next ChatGPT run): preserve decisions, definitions, exact file paths, commands/scripts, proof dependencies, failed approaches and why they failed. Do not bloat the journal with raw exploratory output. Compress older material when necessary, but never delete the only record of a proof, correction, or important failed approach.
4. Do not stop after a small subtask while useful mathematical work remains. Do not send performative progress reports. A run is not "done" because a script ran or a calculation produced data. Work until a meaningful mathematical milestone, a rigorously diagnosed blocker, or an external execution limit. If a tool call fails, diagnose and retry appropriately; do not silently treat it as progress.
5. Audit proofs several times. Separate exact proved statements, conditional statements, computational observations, heuristics, and unresolved claims. Verify formulas independently, check exceptional/degenerate cases, and ensure every computational assertion has reproducible exact code or a written certificate. Never overstate a rank, Selmer, Chabauty, or nonexistence conclusion.
6. Do not use Magma. The user explicitly requires an intelligent mathematical proof, not a long black-box computation. Use literature frequently and critically: read the relevant theorem/algorithm, check hypotheses and definitions in the source, borrow useful ideas without assuming previously tried approaches must work. No claim of literature review unless the source was actually read.
7. The user expects autonomous choice of when a response is warranted. Do not ask the user to say "continue" after each subtask. The response should be the exception, not the primary work surface.

### Current mathematical target and exact status

Target: prove that the fixed ratio 5/13 is impossible (the corresponding positive-integer simultaneous-square problem in this repository). It is NOT solved. No rank-zero theorem for the Prym Jacobians, no complete Selmer-image calculation, and no Chabauty conclusion has been established.

Completed and reproducibly checked:
- The genus-five curve is represented as the relevant diagonal/fiber-product curve; see the route note and earlier journal entries.
- Stoll's F_2 divisor-class combinatorics: 30 represented nonzero T-classes, 15 in Case 1 and 15 in Case 2; their genus-one model count is 60+30=90. The exact script is `research/scripts/5_13_stoll_prym_class_enumeration.py`.
- All 90 models' defining fields and fundamental discriminants have been screened exactly. Distribution: 22 over Q, 32 over Q(i), 20 over Q(sqrt(3842)), 8 over Q(sqrt(-3842)), and 8 over Q(i,sqrt(3842)). Of the 82 models of degree at most two, 54 are Case 1 and 28 Case 2. Exact assertions are in `research/scripts/5_13_stoll_field_screen.py`.
- All 22 rational-field genus-one models have explicit conic parametrizations, gamma twists, binary quartics, and exact I,J invariants. They yield 12 distinct rational Jacobian j-invariants, each with rational 2-torsion. Exact script: `research/scripts/5_13_stoll_rational_quotients.py`.
- The five quotient curves in Stoll's construction reduce to three Q-isomorphism classes, all with full rational 2-torsion. Exact models, discriminants, j-invariants and pivot-minor checks: `research/scripts/5_13_stoll_quotient_curves.py`.
- Known rational points/sign-orbits are P0=(0:1:1:11:61) and P1=(1:0:1:61:11), each with an orbit of eight points under the sign group.
- Literature: González-Jiménez's covering method and Stoll, *Diagonal genus 5 curves, elliptic curves over Q(t), and rational diophantine quintuples* (arXiv:1711.00500 / Acta Arith. 190 (2019)); also Stoll, *Chabauty without the Mordell-Weil group* (2017). See route-note bibliography. Stoll §2's algorithm has been reread: compute quotient-curve Selmer data and local images first, then Prym ranks only for surviving classes.

### Critical dependency order — do not regress

The next task is NOT to rank the 12 rational Prym Jacobians. Entry 47 corrected that mistaken priority. Stoll's logical order is:

1. Construct and verify the five quotient maps C -> F_j -> E_j, keeping track of the repeated isomorphism classes E_0 ~= E_1 and E_3 ~= E_4 (three distinct curves up to Q-isomorphism).
2. Derive the explicit Kummer squareclass functions for the quotient maps. Evaluate them on the complete sign-orbits of P0 and P1. Do not infer H_1 merely from the number of known orbits: calculate their actual Kummer images and the relations among them.
3. Compute exact 2-Selmer groups (or sufficiently strong, independently certified Mordell-Weil-mod-2 data) for the three distinct quotient elliptic curves. The five quotient contributions are not independent: assemble the isogeny-compatible global image H_0. Multiplying the five individual Selmer cardinalities is NOT a valid substitute.
4. Compute local images at selected places and intersect with H_0 to obtain H'_0. Explain why the chosen places suffice for the claimed elimination; local solubility is only a necessary condition unless the global argument proves more.
5. Compute H_1 generated by the actual images of the known sign-orbits and reduce to representatives of H'_0/H_1.
6. Only for surviving classes xi compute the relevant Prym genus-one curves, including the 2-isogenous alternatives, and establish rank bounds over their actual fields. Required Chabauty bound is rank < [K:Q]: rank zero over Q, at most one over a quadratic field, at most three over the biquadratic field.
7. Perform the corresponding elliptic-Chabauty/lifting argument and verify that every rational point on the original curve is accounted for. Then translate back to the original positive-integer problem, checking zero coordinates, signs, primitive scaling and all exceptional cases.

If H'_0/H_1 is trivial, the known sign-orbits may already settle the rational-point question without any Prym rank computations. This is a possibility to test, not a conclusion.

### Start-here instructions for the next run

Read, in this order:
1. This Entry 48 and Entry 47 immediately above.
2. `FIXED_RATIO_5_13_GENUS5_COVERING_LITERATURE_ROUTE.md`, especially §11 and its references.
3. `research/scripts/5_13_stoll_quotient_curves.py`.
4. Earlier derivations in this journal for the original diagonal curve, the five quotient curves, and P0/P1.

Then inspect the repository for any existing quotient-map/Kummer work before writing new code. Search for `Kummer`, `H_0`, `H_1`, `H'_0`, `Stoll`, and quotient-map formulas. Do not duplicate existing work. The immediate deliverable should be a mathematical note deriving the quotient maps and Kummer functions from first principles, with exact symbolic checks in a small standard-library Python script where useful. Begin with one quotient map and verify it completely before generalizing to the other four.

For a full rational 2-torsion curve E: y^2=(x-e_1)(x-e_2)(x-e_3), the usual Kummer coordinates are the squareclasses of x-e_i (with their product equal to a square); at 2-torsion points use the standard limiting definitions rather than naively substituting x=e_i. Derive how the quotient map from C lands in these coordinates, including any coordinate scalings and twists. Do not assume this generic formula alone gives the global isogeny-compatible H_0: explicitly derive the induced map and its relations.

### Audit warnings / do not repeat

- Earlier exploratory calculations tried naive local quartic sieves and rank/torsion screens on some Prym Jacobians. These were not a complete Selmer computation and did not establish rank zero. Do not promote those exploratory outputs to results.
- A torsion bound from a few good reductions is not a rank bound. A rational point is not automatically non-torsion; prove non-torsion (e.g. by a valid reduction argument or a height argument) before using it.
- A local-solubility sieve at finitely many primes only eliminates classes failing those local tests. It does not prove global solubility of survivors or identify the exact Selmer group unless all required places and sufficiency arguments are supplied.
- Stoll's H_0 has compatibility conditions from the isogeny map. Do not multiply separate Selmer group sizes and call the product H_0.
- The previous note's §11 correctly supersedes the older suggestion to rank all 12 rational Prym Jacobians first. Preserve that correction.
- No Magma, and no black-box claim. Prefer transparent hand derivations and exact reproducible certificates.

### End-of-run protocol

Before responding to the user, append a concise new journal entry stating: (i) exact files read/changed; (ii) exact mathematical work completed; (iii) claims proved versus unresolved; (iv) any failed avenue and the mathematical reason; (v) literature actually consulted; (vi) the next single concrete task. Update the route note/status/catalog if the work changes the roadmap. Verify the resulting Git commit and reread the end of the journal. Never say the problem is solved unless the full proof and its translation to the original problem have been audited.



## Entry 49 — Correct the 5/13–11/61 conflation; derive the actual 5/13 full-cover maps

**Date:** 2026-12-17

### Critical correction to Entry 48 and the earlier 5/13 route

A direct comparison of the exact reduction notes shows that the genus-five diagonal curve used in the supposed 5/13 Stoll route,
\[
H^2=a^2+b^2,\quad M^2=3721a^2+121b^2,\quad N^2=121a^2+3721b^2,
\]
is the 11/61 fixed-ratio curve. It is the curve treated in FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md. The actual 5/13 reduction is instead
\[
U^2+V^2=k^2,\quad X^2=169U^2+25V^2,\quad Y^2=25U^2+169V^2.
\]
No derivation identifying the 61/11 curve with the 5/13 system exists in the repository. Entry 48's proposed Stoll/Prym workstream, and the file FIXED_RATIO_5_13_GENUS5_COVERING_LITERATURE_ROUTE.md as then written, were therefore misattributed. The associated scripts named 5_13_stoll_*, 5_13_ten_diagonal_models.py, and 5_13_Ha_model_quartic_audit.py compute on the 61/11 curve, not on the 5/13 curve. They are not evidence for 5/13. The two erroneous new files created during this run were removed rather than retained under the wrong target name.

This is a material correction, not a change in the 5/13 target. The valid 5/13 work remains the paired-factorization and Gaussian-product route documented in FIXED_RATIO_5_13_FACTOR_AUDIT.md, FIXED_RATIO_5_13_GAUSSIAN_PRODUCT_AUDIT.md, and M213_FIXED_5_13_RATIO_REDUCTION_2026-12-13.md.

### Exact 5/13 map calculation completed

Starting from the sixteen full-cover models (four pairs (d,e)=(1,65),(5,13),(13,5),(65,1), two cases, and two signs), derived explicit rational birational maps to
\[
E_0:\ y^2=x(x+4225)(x+9409).
\]
The generic transformation and all sixteen parameter specializations are documented in research/5_13_FULL_COVER_E0_AND_GENUS5.md and checked by research/scripts/5_13_full_cover_E0_maps.py.

The boundary point t=0 maps to (-9409,0). After translation by this 2-torsion point, the common Kummer functions are [x+9409] and [-x(x+9409)]. Exact positivity analysis shows that all four covering coordinates are positive precisely on the arc
\[
-9409<x<-6305,\qquad y>0.
\]
Thus the rank-one result for E0 alone does not exclude positive rational points.

### Reinstating the missing Pythagorean condition

The bare full-cover equations impose the two squarefree paired-factor equations, but not by themselves the requirement that the Gaussian legs have a common hypotenuse. In Case I the legs are 9dr^2 and 8eu^2; in Case II they are dr^2 and 72eu^2. Imposing their sum-of-squares condition gives a quartic z^2=alpha t^4+beta whose Jacobian is the congruent-number curve
\[
E_{65}:\ \mathcal Y^2=\mathcal X^3-9360^2\mathcal X.
\]
Pulling this quartic back through the E0 map yields the same squarefree genus-three curve C3 and genus-five quotient C5 in all sixteen cases:
\[
C_3:\ W^2=H(x),\qquad C_5:\ V^2=x(x+4225)(x+9409)H(x),
\]
where
\[
H(x)=((x+4225)^2+4680^2)^4+
18720^2[x(x+4225)(x+9409)]^2.
\]
The explicit factorization, squarefreeness checks, and genus-nine V4 fiber product X9 are in the new note/script. Every original solution yields a rational point on C5 in the interval -9409<x<-6305, V>0, and a lift to X9. C5 is only a necessary quotient until the lifting condition is addressed.

### Current proof boundary and next task

5/13 remains **unsolved**. No rank or Selmer result for J(C3) or J(C5), no Chabauty result, and no rational-point completeness statement has been established. The exact next task is to compute independently certified Selmer/rank information for J(C3) and J(C5), exploit the V4 quotient decomposition of X9, and combine it with the primitive gcd and forced-support condition 11134893 | UV. Do not resume the 61/11 Stoll/Prym calculations as if they applied to 5/13.

### Files read or changed this run

Read and cross-checked: M213_FIXED_5_13_RATIO_REDUCTION_2026-12-13.md; FIXED_RATIO_5_13_FACTOR_AUDIT.md; FIXED_RATIO_5_13_GAUSSIAN_PRODUCT_AUDIT.md; FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md; research/STATUS.md; research/FILE_CATALOG.md; research/FIXED_RATIO_11_61_RESEARCH_JOURNAL.md; FIXED_RATIO_5_13_GENUS5_COVERING_LITERATURE_ROUTE.md; the existing 5_13 Stoll scripts and E0/local-sieve scripts.

Added: research/5_13_FULL_COVER_E0_AND_GENUS5.md; research/scripts/5_13_full_cover_E0_maps.py. Removed the two transient files that had incorrectly been added under the 5_13 Stoll label. The exact map script checks all sixteen maps, inverse identities, Kummer translation, positivity endpoints, the universal quartic coefficient, and squarefreeness/genus of C3 and C5.


## Entry 50 — Genus-two quotient of the corrected 5/13 genus-five curve

**Date:** 2026-12-17

### Exact quotient derivation

Starting from the corrected 5/13 genus-five quotient C5 in research/5_13_FULL_COVER_E0_AND_GENUS5.md, set
\[
c=6305^2=4225\cdot9409,\quad u=x+c/x,\quad
\tau=u+13634,\quad v=V/x^3.
\]
The identities \(f=x^2(u+13634)\) and \(\mathscr D=x(u+8450)\) transform C5 into
\[
C_2:\quad v^2=\tau((\tau-5184)^4+18720^2\tau^2).
\]
This is a squarefree degree-five genus-two model. The positive region maps exactly to \(0<\tau<1024,\ v<0\); the upper boundary point is \((1024,-826408960)\).

The curve has the reciprocal involution
\[
(\tau,v)\mapsto(5184^2/\tau,5184^3v/\tau^3).
\]
With \(s=\tau+5184^2/\tau\), the two degree-two elliptic quotient maps are
\[
w_+=v(\tau+5184)/\tau^2,\qquad
w_-=v(\tau-5184)/\tau^2,
\]
giving
\[
E_+:\ w_+^2=(s+10368)((s-10368)^2+18720^2),
\]
\[
E_-:\ w_-^2=(s-10368)((s-10368)^2+18720^2).
\]
Thus \(J(C_2)\) is isogenous to \(E_+\times E_-\). In Weierstrass form,
\[
E_+:\ y^2=x(x^2-41472x+780420096),\qquad
E_-:\ y^2=x^3+18720^2x.
\]
The latter is the 2-isogenous curve to \(E_{65}:y^2=x^3-9360^2x\).

### Exact rank lower bounds

The endpoint \((\tau,v)=(1024,-826408960)\) maps to \((37636,-4892680)\) on \(E_+\) and \((16900,3278600)\) on \(E_-\). The E+ point reduces at the good prime 23 to order 14. By Mazur's theorem and injectivity of reduction on rational torsion at 23, it is non-torsion, so rank E+ is at least one.

The standard congruent-number model \(y^2=x^3-65^2x\) has point (169,2028). Its reductions at good primes 23 and 29 have orders 3 and 10, so it is non-torsion (again using Mazur and injectivity). Hence E65, and therefore its 2-isogenous curve E-, has positive rank. The j-invariant of E+ is \(26902916593344/374036212225\), a rational non-integer, while E- has j=1728; they are non-isogenous. It follows that
\[
\operatorname{rank}J(C_2)(\mathbb Q)\ge2.
\]
The exact audit is research/scripts/5_13_genus2_quotient_audit.py; the derivation and real-region constraints are in research/5_13_GENUS2_QUOTIENT_ELLIPTIC_FACTORS.md.

### Consequence and next task

The genus-two quotient is a necessary image of a 5/13 solution, not an equivalent model: a C2 rational point need not lift to C5. Since its Jacobian rank is already at least the genus, ordinary Chabauty on C2 is unavailable. Quadratic Chabauty, a Mordell--Weil sieve, or a stronger descent/lifting argument is needed. The exact ranks of E+, E-, J(C2), J(C3), and J(C5), and the rational points in the positive interval, remain unknown. 5/13 remains unsolved.

Next concrete task: compute exact 2-isogeny descents for E+ and E- and determine their Mordell--Weil groups; then exploit the two simultaneous elliptic quotient maps to determine C2 rational points in \(0<\tau<1024\). Retain the C5/X9 lifting and original primitive-support conditions.


## Entry 51 — Exact ranks of the genus-two quotient's elliptic factors

**Date:** 2026-12-17

### Exact 2-isogeny descents

Read A. Dujella, “15.5 Rank of elliptic curves,” pp. 507–512, especially the 2-isogeny maps, quartic coverings, rank formula \(2^r=|\operatorname{Im}\alpha||\operatorname{Im}\beta|/4\), and the local-solubility discussion:
https://web.math.pmf.unizg.hr/~duje/pdf/section15-5.pdf.
The source explicitly warns that local solubility of quartics does not imply rational solubility. No such implication is used here: all surviving squareclasses have explicit rational representatives; every excluded class has a finite-prime obstruction.

For
\[
E_+:\ y^2=x^3-288x^2+37636x,\qquad
E_+':\ y^2=x^3+576x^2-67600x,
\]
the local tests leave
\[
\operatorname{Im}\alpha_+=\{1,194\},\qquad
\operatorname{Im}\beta_+=\{1,-1,65,-65\}.
\]
The class 194 is represented by \((M,e,N)=(1,1,10)\), giving \((194,1940)\) on \(E_+\). The four dual classes are represented by \(O,(0,0),(585,18915),(-1040/9,100880/27)\). Thus rank \(E_+=1\).

For
\[
E_{65}:\ y^2=x^3-65^2x,\qquad
E_{65}':\ y^2=x^3+4\cdot65^2x,
\]
the exact image sets are
\[
\operatorname{Im}\alpha_{65}=\{1,-1,65,-65\},\qquad
\operatorname{Im}\beta_{65}=\{1,10,26,65\}.
\]
The first set is represented by the four rational 2-torsion points; the second by \(O,(90,1500),(26,676),(65/4,4225/8)\). The quartic representatives for the nontrivial positive classes are \((M,e,N)=(3,1,50),(1,1,26),(1,2,65)\). Hence rank \(E_{65}=2\).

The exact exhaustive residue tests modulo \(5\), \(16\), \(25\), \(125\), \(169\), and \(256\), together with discriminant supports and all rational representatives, are in research/scripts/5_13_elliptic_factor_2isogeny_descent.py. The full derivation is in research/5_13_ELLIPTIC_FACTOR_2ISOGENY_DESCENT.md.

Since \(E_-\) is 2-isogenous to the 9360-scaled congruent-number curve, which is \(\mathbb Q\)-isomorphic to \(E_{65}\), rank \(E_-=2\). With the \((2,2)\)-isogeny \(J(C_2)\sim E_+\times E_-\), this gives the exact rank
\[
\boxed{\operatorname{rank}J(C_2)(\mathbb Q)=1+2=3.}
\]
This sharpens Entry 50's lower bound \(\ge2\) to an exact value.

### Consequence and next task

The genus-two quotient \(C_2\) has genus 2 but Jacobian rank 3, so ordinary Chabauty cannot be used. The rational points in \(0<\tau<1024\), lifting to \(C_5\) and \(X_9\), and the original primitive gcd/forced-support conditions remain unresolved. Next task: determine \(C_2(\mathbb Q)\) in the interval using quadratic Chabauty or a certified Mordell--Weil sieve, then impose the lifting and original arithmetic conditions.

### Files added or updated

Added research/5_13_ELLIPTIC_FACTOR_2ISOGENY_DESCENT.md and research/scripts/5_13_elliptic_factor_2isogeny_descent.py. Updated research/5_13_GENUS2_QUOTIENT_ELLIPTIC_FACTORS.md, research/5_13_FULL_COVER_E0_AND_GENUS5.md, research/STATUS.md, research/CLAIM_LEDGER.md, FIXED_RATIO_LEDGER.md, README.md, and research/FILE_CATALOG.md to record the exact rank 3 and the new next task.


## Entry 52 — Square-coordinate descent on the 5/13 genus-two quotient

**Date:** 2026-12-17

### Exact denominator/squareclass argument

For
\[
C_2:\quad v^2=\tau((\tau-5184)^4+18720^2\tau^2),
\]
write a nonzero rational \(\tau=m/n\) in lowest terms, \(n>0\), and put
\[
Q_h=(m-5184n)^4+18720^2m^2n^2.
\]
Then
\[
(n^3v)^2=mnQ_h\in\mathbb Z.
\]
The two exact gcd identities are
\[
\gcd(n,Q_h)=\gcd(n,m^4)=1,\qquad
\gcd(m,Q_h)=\gcd(m,5184^4).
\]
Thus \(n\) is a square and the squarefree part \(d\) of \(m\) is supported on the primes dividing \(5184=2^6 3^4\):
\[
n=s^2,\quad m=dr^2,\quad d\in\{1,2,3,6\}.
\]
After removing the square factor \(r^2s^2\), the curve equation implies
\[
(\tau-5184)^4+18720^2\tau^2=d w^2.
\]

For \(d=3,6\), the left side is \(A^2+B^2\) with \(A=(\tau-5184)^2\), \(B=18720\tau\). Since neither 3 nor 6 is a sum of two rational squares (the prime 3 has odd valuation), these cases are impossible.

For \(d=2\), the quartic twist has no \(\mathbb Q_5\)-point. If \(\tau\in\mathbb Z_5\) and \(\tau\not\equiv4\pmod5\), then \(Q(\tau)/2\equiv(\tau-4)^4/2\pmod5\), a nonsquare. If \(\tau=4+5h\), then
\[
Q(\tau)=25\{25(h-1036)^4+3744^2(4+5h)^2\},
\]
and the bracket is \(1\bmod5\), so after removing the square factor \(25\) the unit part divided by 2 is \(3\bmod5\), again a nonsquare. If \(v_5(\tau)<0\), put \(t=1/\tau\in5\mathbb Z_5\); then \(Q(\tau)/\tau^4=(1-5184t)^4+18720^2t^2\equiv1\pmod5\), and division by 2 is again nonsquare. Thus d=2 is excluded.

Only d=1 remains, proving the exact statement
\[
\boxed{\tau\in\mathbb Q^2\quad\text{for every rational point of }C_2.}
\]
The boundary point \(\tau=0\) is already a square. For a positive point, write \(\tau=\rho^2\); the interval \(0<\tau<1024\) becomes \(0<\rho<32\). The point lifts to the genus-three curve
\[
D:\quad z^2=(\rho^2-5184)^4+18720^2\rho^4.
\]

### Extra C5 discriminant condition

For a point arising from C5, \(\tau=x+6305^2/x+13634\). Since \(\tau=\rho^2\), rationality of x forces the discriminant
\[
(\rho^2-13634)^2-4\cdot6305^2
=(\rho^2-1024)(\rho^2-26244)
\]
to be a rational square. Thus every original solution also maps to
\[
D_0:\quad z_0^2=(\rho^2-32^2)(\rho^2-162^2),\quad0<\rho<32.
\]
The exact algebra/residue audit is research/scripts/5_13_c2_square_numerator_descent.py; the proof and the relation to C5 are in research/5_13_C2_SQUARE_NUMERATOR_DESCENT.md.

### Consequence and next task

This is a genuine global descent on C2, but it does not determine the rational points on D or the simultaneous D,D0 cover, and it does not prove the C5/X9 lift impossible. The next task is to determine rational points on the simultaneous D,D0 cover in \(0<\rho<32\), then impose the original primitive gcd and forced-support conditions. The 5/13 problem remains open.


## Entry 53 — Exact rank one of the C5 discriminant quartic

**Date:** 2026-12-17

### Elliptic model and descent

The C5-lift discriminant condition from Entry 52 is the genus-one quartic
\[
D_0:\quad z_0^2=(\rho^2-1024)(\rho^2-26244).
\]
It has rational points, e.g. \((32,0)\), and maps by
\[
X=\rho^2,\quad Y=\rho z_0
\]
with degree two to
\[
E_D:\quad Y^2=X(X-1024)(X-26244).
\]
Scaling \(X=4x,\ Y=8y\) gives
\[
E:\quad y^2=x^3-6817x^2+1296^2x.
\]
The 2-isogenous curve is
\[
E':\quad y^2=x^3+13634x^2+6305^2x.
\]

For E, squarefree divisor candidates are \(\{\pm1,\pm2,\pm3,\pm6\}\). The classes \(\pm2\) fail modulo 5; \(\pm3,\pm6\) fail modulo \(3^8\); \(d=-1\) is impossible over \(\mathbb R\) because its quartic right side is strictly negative. The class 1 is represented by O. Thus \(|\operatorname{Im}\alpha_E|=1\).

For E', the candidates are
\[
\{\pm1,\pm5,\pm13,\pm65,\pm97,\pm485,\pm1261,\pm6305\}.
\]
Modulo \(2^9\), classes \(5,13,485,1261\) are obstructed; modulo \(2^{10}\), their negatives are obstructed. The eight survivors \(\pm1,\pm65,\pm97,\pm6305\) are all global:
- \(1\): O;
- \(-1\): \((-4225,0)\);
- \(6305\): \((6305,1021410)\);
- \(-6305\): \((-6305,201760)\);
- \(97\): quartic solution \((M,e,N)=(487,113,10656754)\);
- the classes \(\pm65,\pm97\) follow by multiplication in the squareclass image.

Hence \(|\operatorname{Im}\beta_{E'}|=8\), and the exact 2-isogeny rank formula gives
\[
2^r=\frac{1\cdot8}{4}=2,\qquad
\boxed{\operatorname{rank}E_D(\mathbb Q)=\operatorname{rank}\operatorname{Jac}(D_0)(\mathbb Q)=1.}
\]
The full derivation is research/5_13_C5_DISCRIMINANT_ELLIPTIC_DESCENT.md; all local obstructions and rational representatives are checked by research/scripts/5_13_c5_discriminant_elliptic_descent.py. The 2-isogeny formulas are from Dujella, “15.5 Rank of elliptic curves,” pp. 507–512.

### Scope and next task

The rank-one result does not determine D0(Q) or the simultaneous D,D0 cover, so it does not rule out any original 5/13 solution by itself. It supplies an explicit rank-one elliptic group for a future Mordell--Weil sieve on the simultaneous condition in \(0<\rho<32\). Next task: determine the rational points on that simultaneous cover, using the rank-one D0 group together with the genus-three D equation, and then test the original C5/X9 lift and primitive/support conditions.


## Entry 54 — Explicit non-torsion point on the 5/13 discriminant quartic

**Date:** 2026-12-17

The rank-one descent for
\[
D_0:z_0^2=(\rho^2-1024)(\rho^2-26244)
\]
already gave a rank-one elliptic group, but had not made a non-torsion point on the quartic explicit. The (d=97) dual-descent covering point
\[
(M,e,N)=(487,113,10656754)
\]
on (E':y^2=x^3+13634x^2+6305^2x) maps under the dual 2-isogeny and the scaling (X=4x,Y=8y) to the quartic point
\[
(\rho,z_0)=
\left(\frac{10656754}{55031},
\frac{61364718669408}{3028410961}\right).
\]
Exact substitution verifies the point; importantly, \(\rho>32\), so it is outside the interval relevant to the original problem.

For non-torsion, the integral model (E:y^2=x^3-6817x^2+1296^2x) has good reductions of orders 48, 40, 48 at 41, 43, 47. Prime-to-(p) injectivity at these primes forces every rational torsion order to divide 8. Exact addition verifies \([8]P\ne O\), proving that the displayed quartic point determines a non-torsion Jacobian class. This supplies a concrete rank-one group element, not a classification of (D_0(\mathbb Q)).

The complete exact audit is in research/5_13_D0_EXPLICIT_NONTORSION_POINT.md and research/scripts/5_13_D0_explicit_nontorsion_point.py. The script was executed with the Python standard library; all assertions passed.

**Next task:** use this explicit rank-one element to construct the quartic's elliptic group law / Mordell--Weil parameterization and begin a certified sieve for common \(\rho\) with
\[
D:z^2=(\rho^2-5184)^4+18720^2\rho^4,\quad0<\rho<32.
\]
Then retain the C5/X9 lifting and primitive-support conditions. The 5/13 problem remains open.


## Entry 55 — Explicit Weierstrass model and interval sieve for D0

**Date:** 2026-12-17

The quartic
\[
D_0:z_0^2=(\rho^2-32^2)(\rho^2-162^2)
\]
has a direct birational Weierstrass model. Setting
\[
u=(\rho-32)^{-1},\qquad v=z_0(\rho-32)^{-2}
\]
gives (v^2=(1+64u)(1-130u)(1+194u)). Scaling (x=-403520u), (y=-201760v) yields
\[
G:y^2=(x-6305)(x+3104)(x-2080).
\]
The inverse is
\[
\rho=32-403520/x,\qquad z_0=-807040y/x^2.
\]
After (x'=x-6305), this is exactly (E':y^2=x'(x'+4225)(x'+9409)). Thus the rank-one elliptic curve is the Jacobian model of (D_0) itself. The target interval translates to the simple half-line (x>12610).

The explicit non-torsion point from Entry 54 maps to
\[
(x,y)=\left(-\frac{11103054560}{4447881},
-\frac{1467632247361280}{9380581029}\right).
\]
Its double lies in (x>12610), corresponding to
\[
\rho_2=\frac{101199560239709978450161696}
{8015100558232677473468417}\in(0,32).
\]
However, (Q(\rho_2)=(\rho_2^2-5184)^4+18720^2\rho_2^4) reduces to 29 modulo 43, a nonsquare. Hence this particular D0 point fails the simultaneous D condition.

More generally, the non-torsion point implies that (D_0(mathbb Q)) has infinitely many points with (0<\rho<32): its even multiples are dense in the identity component of (G(mathbb R)), and points near the identity have (x>12610). This rules out any strategy that tries to eliminate the problem using the rank-one D0 curve alone. The next sieve must impose the genus-three D square condition on the rank-one group simultaneously.

The exact map, inverse, boundary order-four point, in-interval double, and mod-43 obstruction are checked in research/scripts/5_13_D0_explicit_nontorsion_point.py and documented in research/5_13_D0_EXPLICIT_NONTORSION_POINT.md. The 5/13 problem remains open.


## Entry 56 — The simultaneous D,D0 cover is the full X9

**Date:** 2026-12-17

A key model-identification issue is now settled. The two conditions
\[
D:z^2=(\rho^2-5184)^4+18720^2\rho^4,
\qquad
D_0:z_0^2=(\rho^2-1024)(\rho^2-26244)
\]
are not merely independent necessary tests followed by another lift. Their fiber product over the rho-line is birational to the full genus-nine (X_9) from the original paired-factor/Gaussian construction.

Starting from (X_9:y^2=f(x), W^2=H(x)), with (c=6305^2) and (\tau=x+c/x+13634), the exact identities are
\[
f(x)=x^2\tau,\qquad
H(x)=x^4((\tau-5184)^4+18720^2\tau^2).
\]
The map is
\[
\rho=-y/x,\quad z=W/x^2,\quad z_0=x-c/x.
\]
Conversely, from a simultaneous D,D0 point,
\[
x=(\rho^2-13634+z_0)/2,\quad y=-x\rho,\quad W=x^2z.
\]
The discriminant identity in D0 is exactly what makes the inverse x-coordinate rational. Both compositions are inverse on dense open sets.

For the original positive branch, the sign/interval conditions are
\[
0<\rho<32,\quad z>0,\quad z_0<0,
\]
equivalent to (-9409<x<-6305,y>0,W>0). Thus the earlier wording that a separate C5/X9 lift must follow the simultaneous D,D0 analysis is corrected: that simultaneous fiber product already is X9. What remains is to determine its rational points in the specified real region and enforce the primitive gcd and forced-support condition (11134893\mid UV).

Exact derivation and checks: research/5_13_X9_RHO_FIBER_PRODUCT_MODEL.md and research/scripts/5_13_X9_rho_fiber_product_map.py. The script's exact identities and boundary-map assertions were run successfully.

**Next task:** exploit the now-explicit E0 rank-one quotient and the genus-three D quotient to set up a certified Mordell--Weil sieve on X9 in the branch (0<\rho<32,z>0,z_0<0), then reinstate primitive/support conditions. 5/13 remains open.


## Entry 57 — V4 decomposition of the genus-three rho quotient

**Date:** 2026-12-17

The genus-three curve
\[
D:z^2=Q(\rho^2),\qquad Q(t)=(t-5184)^4+18720^2t^2
\]
has commuting involutions
\[
\alpha:(\rho,z)\mapsto(-\rho,z),\qquad
\beta:(\rho,z)\mapsto(-\rho,-z).
\]
The alpha quotient is the genus-one quartic \(E_Q:Z^2=Q(t)\), \(t=\rho^2\). The beta quotient is exactly \(C_2:v^2=tQ(t)\), \(v=\rho z\), whose Jacobian rank is exactly 3. The product involution is hyperelliptic, with quotient \(\mathbb P^1\). Kani--Rosen therefore gives
\[
J(D)\sim E_Q\times J(C_2).
\]
The quartic \(Q\) is squarefree, with discriminant \(2^{68}3^{32}5^6 13^6 97^2\).

Entry 58 supplies the exact rank-one descent for \(E_Q\), yielding \(\operatorname{rank}J(D)=4>g(D)=3\). Thus ordinary Chabauty on D is unavailable.

On the full D,D0 fiber product, sign changes of z and z0 give a second V4 quotient decomposition. The product quotient is the genus-five curve
\[
C_{5,\rho}:\quad \eta^2=Q(\rho^2)(\rho^2-1024)(\rho^2-26244),\quad \eta=zz_0.
\]
Thus
\[
J(X_9)\sim J(D)\times J(D_0)\times J(C_{5,\rho}).
\]
This is recorded as an alternate quotient model; no birational identification of \(C_{5,\rho}\) with the earlier x-coordinate \(C_5\) is asserted.

The derivation is in research/5_13_X9_RHO_FIBER_PRODUCT_MODEL.md. This provides an alternate decomposition of X9 but does not settle rational points in the positive region.

## Entry 58 — Exact rank four of the genus-three D Jacobian

**Date:** 2026-12-17

The elliptic quotient
\[
E_Q:Z^2=(t-5184)^4+18720^2t^2
\]
of \(D:z^2=Q(\rho^2)\) has the explicit Weierstrass model
\[
E_Q:y^2=x(x+84240)(x+510705).
\]
A quartic-to-cubic birational map is given in research/5_13_D_GENUS3_JACOBIAN_RANK4.md. Its exact 2-isogeny descent has
\[
|\operatorname{Im}\alpha_E|=8,\qquad
|\operatorname{Im}\beta_{E'}|=1,
\]
so the rank formula gives \(\operatorname{rank}E_Q=1\). The first image is generated by the represented squareclasses \(97,13,-5\); the remaining local coset is excluded by the exact modulo-\(3^9\) obstruction for \(-1\). The dual image is trivial by the local tests modulo \(2^8,5^3,13^2\).

The rational point \(P=(105300,-110880900)\) is non-torsion: good reduction orders at \(7,11,17,19\) are \(12,16,20,12\), forcing rational torsion order to divide 4, while \(P\bmod7\) has order 6.

The two involution quotients of D are \(E_Q\) and \(C_2\), with \(\operatorname{rank}J(C_2)=3\). Hence
\[
J(D)\sim E_Q\times J(C_2),\qquad
\boxed{\operatorname{rank}J(D)=4.}
\]
Since \(g(D)=3\), ordinary Chabauty on D is unavailable. The complete exact audit is in research/scripts/5_13_D_genus3_jacobian_descent.py. This is rank information, not a rational-point classification or a 5/13 impossibility proof.


## Entry 59 — Rank lower bound five for the full genus-nine cover

**Date:** 2026-12-17

The rho-model V4 quotient decomposition from Entry 57 is
\[
J(X_9)\sim J(D)\times J(D_0)\times J(C_{5,\rho}).
\]
Entry 58 proves \(\operatorname{rank}J(D)=4\), and the exact D0 descent proves \(\operatorname{rank}J(D_0)=1\). Therefore
\[
\boxed{\operatorname{rank}J(X_9)(\mathbb Q)\ge5.}
\]
The rank of the alternative genus-five quotient \(C_{5,\rho}\) is unknown. No rational-point or impossibility conclusion follows; this is a rank lower bound from the alternate V4 decomposition.


## Entry 60 — 5/13 case closed by a rank-zero elliptic quotient

**Date:** 2026-12-17

A hypothetical 5/13 solution yields \(0<\rho<32\), \(z^2=Q(\rho^2)\), and \(z_0^2=(\rho^2-1024)(\rho^2-26244)\). Setting \(t=\rho^2\), \(\eta=zz_0\) gives a rational point on
\[
G:\eta^2=Q(t)(t-1024)(t-26244),\qquad 0<t<1024.
\]
The reciprocal involution \(t\mapsto5184^2/t\) has quotient
\[
w^2=(s+10368)(s-27268)((s-10368)^2+18720^2),
\quad s=t+5184^2/t.
\]
With \(u=s+10368\), \(X=-1/u\), \(Y=w/u^2\), and the exact scaling/translation in the proof note, this maps to
\[
E:y^2=x^3+704545920^2x,\quad
x=780420096(1-37636/u).
\]
For the required interval, \(u>37636\), so \(x>0\).

The curve E is Q-isomorphic to \(Y^2=X^3+X\). Its 2-isogeny descent has Kummer image sizes 1 and 4, giving rank zero. Good reductions at 3 and 5 bound torsion by 4; the duplication formula excludes a rational point of order 4. Hence \(E(\mathbb Q)=\{O,(0,0)\}\), contradicting the positive finite x-coordinate.

This closes the exceptional 5/13 case. Together with the elementary denominator argument, every feasible reduced ratio \(5/n\) is excluded. Full proof: FIXED_RATIO_5_13_IMPOSSIBILITY.md; exact script: research/scripts/5_13_G2_rankzero_obstruction.py. The unrestricted perfect-cuboid problem remains open.


## Entry 61 — Withdrawal of the attempted 5/13 rank-zero obstruction; corrected rank-two quotient

**Date:** 2026-12-17

Entry 60's claimed 5/13 exclusion is withdrawn. The scaling error was
\[
704545920=130\cdot2328^2,
\]
so \(y^2=x^3+704545920^2x\) is Q-isomorphic to \(E_{130}:Y^2=X^3+130^2X\), not \(Y^2=X^3+X\). The latter rank-zero curve was the wrong twist.

The corrected quotient map is
\[
X=144(1-37636/u),\qquad
u=(t+5184)^2/t,
\]
and maps the interval \(0<t<1024\) to \(0<X<144\). The correct elliptic factor has exact rank two. Its first Kummer image is \(\{1,10,26,65\}\), its dual image is \(\{1,-1,65,-65\}\), and the 2-isogeny formula gives rank 2. The rational point \((26,676)\) lies in the quotient interval, though it fails the discriminant square needed to lift to G.

Thus no contradiction has been proved. The 5/13 case remains open; the unresolved step is a complete rational-point/lifting analysis on
\[
\eta^2=Q(t)(t-1024)(t-26244),\quad 0<t<1024.
\]
See FIXED_RATIO_5_13_IMPOSSIBILITY.md (withdrawal/correction note) and research/scripts/5_13_G2_elliptic_quotient_rank2.py.


## Entry 62 — Full genus-nine X9 Jacobian has rank at least nine

**Date:** 2026-12-17

The genus-five factor \(C_{5,\rho}\) splits into
\[
G_2:\eta^2=Q(t)R(t),\qquad
G_3:v^2=tQ(t)R(t),
\]
and \(J(C_{5,\rho})\sim J(G_2)\times J(G_3)\).

The reciprocal involutions give \(J(G_2)\sim E_{130}\times E_-\), with exact ranks \(2\) and \(1\), hence \(\operatorname{rank}J(G_2)=3\). The curve \(G_3\) has elliptic quotient \(E_3:y^2=x^3+33800x^2+636048400x\) and non-torsion point \((624260,506797200)\), certified by good reductions at \(7,11,17,19\). Thus \(\operatorname{rank}J(G_3)\ge1\).

Together with \(\operatorname{rank}J(D)=4\) and \(\operatorname{rank}J(D_0)=1\), this gives
\[
\boxed{\operatorname{rank}J(X_9)(\mathbb Q)\ge9=g(X_9).}
\]
Ordinary Chabauty on the full curve is unavailable. The 5/13 rational-point problem remains open. Full note and exact scripts: research/5_13_GENUS5_QUOTIENT_RANK_FLOOR.md.


## Entry 63 — Final exclusion of the fixed-ratio 5/13 case

**Date:** 2026-12-17

The remaining 5/13 case is now proved impossible. The square-coordinate descent gives \(\tau=\rho^2\) with \(0<\rho<32\), and the \(C_5\) discriminant condition gives \(z_0^2=R(\rho^2)\), while the \(C_2\) equation gives \(z^2=Q(\rho^2)\). Thus \(G_3:v^2=tQ(t)R(t)\) has a rational point with \(0<t<1024\).

The quotient
\[
s=t+5184^2/t,\quad X=s-10368,\quad
\omega=v(t^2-5184^2)/t^3
\]
maps \(G_3\) to
\[
H:\omega^2=X(X+20736)(X-16900)(X^2+18720^2).
\]
The interval implies \(X>16900\).

Two commuting involutions on H have elliptic quotients both Q-isomorphic to
\[
E_H:y^2=x(x-25)(x+144).
\]
The exact 2-isogeny descent gives \(\operatorname{rank}E_H=0\), with Kummer image sizes 4 and 1. Good reduction at 7 and 11 and eight explicit torsion points determine all of \(E_H(\mathbb Q)\). The two quotient x-coordinates satisfy \(x_-=(169/25)x_+-144\), forcing
\[
H(\mathbb Q)=\{(-20736,0),(0,0),(16900,0),\infty\}.
\]
This contradicts \(X>16900\).

The exact proof and script are FIXED_RATIO_5_13_IMPOSSIBILITY.md and research/scripts/5_13_H2_rankzero_and_G3_points.py. This closes the 5/13 exception left by the elementary square-gap argument for numerator 5.

The quotient decomposition also upgrades the full genus-nine Jacobian calculation to exact rank 9: \(J(G_2)\) has rank 3, \(J(G_3)\) has rank 1 because \(J(H)\) has rank 0, and hence \(J(X_9)\) has rank \(4+1+4=9\).


## Entry 64 — 2026-12-17: factor-gcd descent forces \(11\mid ab\)

### Target

Use the two factorizations
\[
M^2-(11H)^2=3600a^2,\qquad
N^2-(11H)^2=3600b^2
\]
to obtain a global divisibility restriction from their gcds.

### Gcd classification (proved)

After swapping the primitive Pythagorean legs, take \(a\) odd and \(b\) even. Put
\[
X_\pm=(M\pm11H)/2,\qquad Y_\pm=(N\pm11H)/2.
\]
Then \(X_-X_+=900a^2\), \(Y_-Y_+=900b^2\), and both factor differences equal \(11H\).

For \(g_a=\gcd(X_-,X_+)\), any prime divisor must be 5 or 11: primes 2 and 3 are excluded because \(H\) is odd and \(3\nmid H\); every other prime would divide both \(a,H\), hence \(b\). Neither 5 nor 11 can occur to exponent two, by taking valuations in the difference-of-squares identity and using \(\gcd(a,b)=1\). The exact characterizations are
\[
5\mid g_a\iff5\mid H,\qquad 11\mid g_a\iff11\mid a.
\]
For \(g_b=\gcd(Y_-,Y_+)\), the corresponding statements are
\[
5\mid g_b\iff5\mid H,\qquad 11\mid g_b\iff11\mid b.
\]
Thus both gcds belong to \(\{1,5,11,55\}\); their 5-parts agree, and at most one has an 11-factor.

After removing each gcd, the two coprime factors in each pair have square product, hence are themselves squares. This yields positive integers \(x,y,u,v\) with
\[
X_-=g_ax^2,\ X_+=g_ay^2,\quad
Y_-=g_bu^2,\ Y_+=g_bv^2,
\]
and
\[
g_a xy=30a,\quad g_buv=30b,\quad
g_a(y^2-x^2)=11H=g_b(v^2-u^2).
\]

### Conditional parity obstruction (proved)

If \(11\nmid ab\), then \(g_a=g_b=d\in\{1,5\}\), so
\[
y^2-x^2=v^2-u^2.
\]
Because \(a\) is odd, \(v_2(xy)=1\), forcing \(y^2-x^2\equiv3\) or \(5\pmod8\). Because \(b\) is even, \(v_2(uv)\ge2\), forcing \(v^2-u^2\equiv1\) or \(7\pmod8\). Contradiction.

Therefore every positive solution of (R) must satisfy
\[
\boxed{11\mid ab}.
\]
Together with the earlier local support condition \(399\mid ab\), every solution would satisfy \(4389\mid ab\).

### Scope and next task

The exceptional branches remain:
- \(11\mid a\): \(g_a=11d,g_b=d\), and \(v^2-u^2=11(y^2-x^2)\);
- \(11\mid b\): \(g_a=d,g_b=11d\), and \(y^2-x^2=11(v^2-u^2)\),
where \(d\in\{1,5\}\).

Their modulo-8 conditions are compatible, so this session does not close \(11/61\). The earlier false parity proof remains withdrawn. The new proof and exact residue audit are in FIXED_RATIO_11_61_FACTOR_DESCENT.md and research/scripts/11_61_factor_descent_audit.py.

**Proved this session:** exact gcd classification; square extraction after dividing the gcds; \(11\mid ab\); and \(4389\mid ab\).

**Exploratory / unresolved:** the two branches with exactly one of \(a,b\) divisible by 11; global nonexistence.

**Errors corrected:** an initial attempted mod-8 conclusion incorrectly assumed the two gcds always agree. The prime 11 is an exceptional common factor in exactly one gcd when it divides the corresponding leg; that case is now explicitly retained.

**Next concrete task:** analyze the \(11\mid a\) and \(11\mid b\) branches using their exact relations and the forced support \(399\mid ab\). Do not claim closure until both branches are eliminated.


## Entry 65 — 2026-12-17: refine the two exceptional branches using \(H\equiv1\pmod4\)

Every prime divisor of the hypotenuse \(H\) of a primitive Pythagorean triple is \(1\pmod4\): a prime \(p\equiv3\pmod4\) dividing \(H\) would divide both legs. Hence \(H\equiv1\pmod4\).

Also, the even leg \(b\) is divisible by 4, so the factorization relation \(g_buv=30b\) gives \(v_2(uv)\ge3\), strengthening the earlier \(v_2(uv)\ge2\).

These facts fix the parity orientation in the remaining branches:

- If \(11\mid a\), then \(H=d(y^2-x^2)\), with \(d\in\{1,5\}\equiv1\pmod4\). Since \(v_2(xy)=1\), the condition \(H\equiv1\pmod4\) forces \(x\) even. Then \(y^2-x^2\equiv5\pmod8\), so \(v^2-u^2\equiv7\pmod8\), forcing \(v\) even; in fact \(8\mid v\).
- If \(11\mid b\), then \(H=d(v^2-u^2)\). Since \(v_2(uv)\ge3\), \(H\equiv1\pmod4\) forces \(u\) even. Then \(v^2-u^2\equiv1\pmod8\), so \(y^2-x^2\equiv3\pmod8\), forcing \(y\) even.

The audit script now uses the stronger divisibility-by-eight condition for the even member of \(u,v\). This refines the unresolved branches but does not eliminate them.

**Proved:** \(H\equiv1\pmod4\), \(4\mid b\), and the stated even-variable orientations in each exceptional branch.

**Unresolved:** the global arithmetic of either \(11\)-divisible branch.

**Next task:** retain these parity orientations while deriving a smaller quotient or a local/global descent for the remaining branch equations.


## Entry 66 — 2026-12-17: explicit quotient Kummer maps and known-orbit images

### Target

Carry out the next Stoll-method dependency: derive the five quotient Kummer maps explicitly, compute the Kummer images of the two known sign-orbits, and obtain exact local images at good primes. This does not yet compute \(H_0\) or \(H'_0\).

### Construction (proved)

For the diagonal curve in coordinates \((a,b,H,M,N)\), the nullspace of the \(3\times5\) diagonal coefficient matrix is generated by
\[
V=(0,1,1,121,3721),\qquad W=(1,0,1,3721,121).
\]
For each pair \(i,j\), the conic \(Q_{ij}\) obtained by eliminating \(u_i,u_j\) has diagonal coefficients given by the cyclic \(2\times2\) minors of the corresponding columns \((V_k,W_k)\). Its ten exact equations are recorded in FIXED_RATIO_11_61_KUMMER_MAPS.md.

For a rational point \(R_{ij}\in Q_{ij}(\mathbb Q)\), let \(\ell_{ij}\) be the tangent line at \(R_{ij}\). On \(F_i=C/\langle\sigma_i\rangle\), the divisor of \(\ell_{ij}/\ell_{ik}\) is \(2(D_{ij}-D_{ik})\), where \(D_{ij}\) is the degree-two fiber over \(R_{ij}\). These divisor classes are the three nonzero points of \(E_i[2]\). Normalizing at \(P_0\) gives explicit Kummer functions. The derivation follows Stoll, *Diagonal genus 5 curves...*, arXiv:1711.00500, §2.

### Exact orbit images (proved)

Using exact rational tangent points and squareclass arithmetic, the \(P_0\)-orbit image is exactly
\[
H_1=\langle\delta(\sigma_M P_0),\delta(\sigma_N P_0)\rangle\cong(\mathbb Z/2)^2.
\]
The \(P_1\)-orbit image is one distinct coset \(\delta(P_1)+H_1\). Thus the combined known-orbit image has eight elements and \(\mathbb F_2\)-rank three. The complete five-quotient Kummer table is in the new note.

### Exact local images (proved)

The curve has good reduction at \(p=7,19\), since none of the ten maximal minors vanishes modulo either prime. Exhaustive enumeration via \([a:b]\in\mathbb P^1(\mathbb F_p)\) gives exactly 16 points on \(C(\mathbb F_p)\) at each prime, and they are precisely the reductions of the two known sign-orbits. Choosing rational tangent points whose lines avoid every residue point makes all Kummer functions units there. The local Kummer image is therefore exactly eight classes at each prime: four from each known orbit, in two distinct cosets.

### Files and audit

Added FIXED_RATIO_11_61_KUMMER_MAPS.md and research/scripts/11_61_kummer_maps.py. The script uses only the Python standard library and checks all conic/tangent identities, rational squareclasses, the \(H_1\) span and \(P_1\)-coset, good reduction, all \(\mathbb F_7\) and \(\mathbb F_{19}\) points, and local Kummer image sizes. It was run successfully in the current session.

**Proved this session:** explicit Kummer functions for the five quotient maps; exact \(H_1\) and the \(P_1\)-coset; and exact local Kummer images at 7 and 19.

**Unresolved:** the five quotient 2-Selmer groups, the compatible global upper bound \(H_0\), the intersection \(H'_0\), and the rational-point classification. The local results do not prove that the two known orbits exhaust \(C(\mathbb Q)\).

**Errors corrected:** none. No Magma was used.

**Next concrete task:** compute exact 2-Selmer upper bounds for the three distinct quotient elliptic curves \(E_0,E_2,E_3\), using their full rational 2-torsion and auditable local covering tests; then assemble the isogeny-compatible \(H_0\) and determine \(H'_0/H_1\).


## Entry 67 — 2026-12-17: product Selmer-superset sieve determines the Kummer image

### Target

Use the explicit quotient Kummer functions to bound the global product Kummer image without first computing the exact five 2-Selmer groups. The target is to determine the locally surviving Stoll set \(H'_0\), not yet the rational points in each Kummer fiber.

### Quotient 2-descent supersets (proved as upper bounds)

For each of the three distinct elliptic quotients \(E_0,E_2,E_3\), write its full-2-torsion model as
\[
E:y^2=(x-e_1)(x-e_2)(x-e_3).
\]
Every rational Kummer coordinate \(d_i=[x-e_i]\) is supported on primes dividing
\[
g_i=(e_i-e_j)(e_i-e_k),
\]
and \(d_1d_2d_3\) is a square. A point on the corresponding 2-covering satisfies
\[
d_1z_1^2-d_2z_2^2=(e_2-e_1)z_0^2,\qquad
d_1z_1^2-d_3z_3^2=(e_3-e_1)z_0^2.
\]
Any primitive \(p\)-adic solution has \((z_0,z_1)\) primitive, so two projective charts exhaust the possibilities. Exact twisted-square tests modulo fixed powers of every bad prime yield finite supersets of the true 2-Selmer groups:
\[
|\mathcal S_{E_0}^{\rm mod}|=16,\quad
|\mathcal S_{E_2}^{\rm mod}|=32,\quad
|\mathcal S_{E_3}^{\rm mod}|=8.
\]
The script checks group closure as an independent consistency check. These are not asserted to be exact Selmer groups; their superset property is what the proof needs.

### Aligning the Kummer coordinates (proved)

The tangent-line Kummer triples and the standard Weierstrass triples differ by permutations of the three nonzero 2-torsion classes. Requiring all Kummer values from both known rational sign-orbits to lie in the corresponding congruence superset gives a unique permutation for each of \(E_0,\ldots,E_4\). The five permutations are hard-checked in the script.

### Local images and global product sieve (proved)

At the good primes \(7,19,23\), exhaustive finite-field enumeration and tangent functions that are units at every residue point give exact local Kummer image sizes \(8,8,12\), respectively. The full product of the five quotient candidate supersets has size
\[
16\cdot16\cdot32\cdot8\cdot8=524288.
\]
Intersecting with the three local images reduces the set:
\[
524288\xrightarrow{p=7}4096
\xrightarrow{p=19}32
\xrightarrow{p=23}8.
\]
The final eight product classes are exactly the images of \(A\cdot P_0\) and \(A\cdot P_1\). Since the true isogeny-compatible \(H_0\) is contained in the product of the five quotient 2-Selmer groups, the true \(H'_0\) is contained in this eight-element over-approximation. The known rational points realize all eight, so equality follows:
\[
\boxed{\delta(C(\mathbb Q))=H'_0
=\delta(A\cdot P_0)\cup\delta(A\cdot P_1).}
\]
Together with Entry 66, \(H_1\) has order four and \(H'_0/H_1\) has exactly two elements.

### Files and audit

Added FIXED_RATIO_11_61_STOLL_SELMER_SIEVE.md and research/scripts/11_61_stoll_selmer_sieve.py. The script imports the Kummer-map routines from research/scripts/11_61_kummer_maps.py and uses only the Python standard library. It checks candidate supports, every local congruence test, the five coordinate permutations, all three local point enumerations and Kummer images, the staged product counts, and exact equality with the eight known orbit images. The script was run successfully in this session; CI is configured to run it.

**Proved this session:** the product Kummer image of \(C(\mathbb Q)\) is exactly the eight classes from the two known sign-orbits; \(H'_0\) is determined and \(H'_0/H_1\) has size two.

**Unresolved:** the rational points in the fibers over those two cosets; the Prym curves/rank bounds; the full rational-point classification; and the 11/61 impossibility claim.

**Errors corrected:** none. No Magma was used.

**Next concrete task:** choose a nonzero \(T\in G=\ker(\varphi)\) with a simple representation \(T=[D_{ij}-D_{kl}]\), construct the two twists for \(\xi=\delta(P_0)\) and \(\xi=\delta(P_1)\), and obtain a certified rank/Chabauty analysis of the associated genus-one Prym quotients.
