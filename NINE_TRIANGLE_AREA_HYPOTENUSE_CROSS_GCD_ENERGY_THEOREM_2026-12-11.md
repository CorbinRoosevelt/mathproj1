# M-143 — nine-triangle area–hypotenuse cross-gcd energy theorem

> **Correction notice (M-171, 2026-12-11).** The displayed formula below is not established for all hypothetical perfect cuboids as originally stated. The missing balanced ordinary-edge/normalized-face-hypotenuse primes contribute the factor \(\mathcal B\) in [M-171](CORRECTED_NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md). The universal corrected identity is \(\mathscr C=D^9\Omega^9\Delta^4Z^3R^4\mathcal B\); the original formula is valid when \(\mathcal B=1\). M-153/M-154 show why the missing case cannot be discarded by the previous local argument.


**Date:** 2026-12-11  
**Claim:** M-143  
**Status:** proposed exact cross-network identity; proof-audit pending (M-153). The current proof's Z-support case has an unclosed ordinary-atom overlap issue. Candidate-new synthesis relative to the inspected literature; not an absolute priority claim. No E1 or Kummer-rank hypothesis is used.

## 1. Setup

Let \(A,B,C\) be the primitive edges, \(E,F,G\) the face diagonals, and \(D\) the space diagonal:
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2.
\]
Use the pairwise-coprime physical atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\qquad Q=q_Aq_Bq_C,\quad T=D/Q.
\]
The nine primitive hypotenuses, in a fixed order, are
\[
\mathcal H_9=(F_A,F_B,F_C,H_A,H_B,H_C,h_A,h_B,h_C),
\]
where
\[
F_A=G/e,\quad F_B=F/u,\quad F_C=E/v,\quad H_X=D/q_X,
\]
\[
h_A=\frac{EF}{uvq_Bq_C},\quad
h_B=\frac{EG}{veq_Aq_C},\quad
h_C=\frac{FG}{ueq_Aq_B}.
\]
The corresponding nine primitive areas, in the same network order (face, body, matching), are
\[
\begin{aligned}
\mathcal F_{AB}&=\frac{AB}{2v^2},&
\mathcal F_{AC}&=\frac{AC}{2u^2},&
\mathcal F_{BC}&=\frac{BC}{2e^2},\\
\mathcal B_A&=\frac{AG}{2q_A^2},&
\mathcal B_B&=\frac{BF}{2q_B^2},&
\mathcal B_C&=\frac{CE}{2q_C^2},\\
\mathcal M_A&=\frac{ABCD}{2K_A^2},&
\mathcal M_B&=\frac{ABCD}{2K_B^2},&
\mathcal M_C&=\frac{ABCD}{2K_C^2},
\end{aligned}
\]
where \(K_A=uvq_Bq_C,\ K_B=veq_Aq_C,\ K_C=ueq_Aq_B\). Write this ordered area vector as \(\mathcal A_9=(\mathcal A_1,\ldots,\mathcal A_9)\).

Define
\[
R=\gcd(h_A,h_B,h_C),\qquad
\Delta=\gcd(Q,T),\qquad
\Omega=\prod_{X\in\{A,B,C\}}\gcd\!\left(q_X,\frac{X}{q_X}\right),
\]
and
\[
Z=\frac{EFG}{uveQ}.
\]
The established matching theorem gives \(Z\in\mathbb Z\), \(Q\mid D\), \(\gcd(D,Z)=1\), and \(R\mid Z\).

The physical support dictionary also gives the useful equivalent form
\[
\Omega=\gcd\!\left(Q,\frac{ABC}{Q}\right):
\]
for a prime on q_X, the other two edges are p-units, so its contribution to this gcd is exactly \(\gcd(q_X,X/q_X)\).

## 2. Theorem (M-143)

Form the product of all 81 cross-network gcds, retaining the nine positions in each network:
\[
\mathscr C=\prod_{i=1}^{9}\prod_{j=1}^{9}
\gcd(\mathcal A_i,\mathcal H_j).
\]
Then
\[
\boxed{\mathscr C=D^9\Omega^9\Delta^4Z^3R^4.}
\tag{1}
\]
Moreover,
\[
\boxed{\gcd(\Omega,\Delta)=1,\qquad
\gcd(\Omega\Delta,ZR)=1.}
\tag{2}
\]
This is unconditional within the stated hypothetical primitive-perfect-cuboid setting. It does not prove E1, eliminate a valuation stratum, or prove nonexistence.

Taking squarefree kernels in (1) gives the compact corollary
\[
\operatorname{sf}(\mathscr C)=\operatorname{sf}(D\Omega Z),
\]
since the exponents of Delta and R in (1) are even and those of D, Omega, and Z are odd.

## 3. Primewise proof

For a prime \(p\), put
\[
c_p=\sum_{i,j}\min\{v_p(\mathcal A_i),v_p(\mathcal H_j)\}
=v_p(\mathscr C).
\]

### 3.1 The prime 2 and primes outside DZ

Every primitive Pythagorean hypotenuse is odd, so \(c_2=0\). All factors on the right of (1) are odd as well.

By M-139, every prime dividing one of the nine hypotenuses divides \(DZ\). Hence \(p\nmid DZ\) implies \(c_p=0\).

### 3.2 Singleton support on D

Suppose \(p\mid D\), \(d=v_p(D)\), and the physical support is the singleton \(\{D\}\). The three face areas and three body areas are p-units; each matching area has valuation \(d\). Exactly the three body hypotenuses have valuation \(d\). Thus nine area/hypotenuse pairs contribute \(d\):
\[
c_p=9d.
\]
At this prime \(p\nmid\Omega\Delta\), so this is exactly the exponent from \(D^9\).

### 3.3 Diagonal support XD

Suppose the support is \(AD\); the other cases are cyclic. Put \(a=v_p(A)\), \(d=v_p(D)\), and \(x=\min(a,d)\). The support-parity theorem gives \(a+d\) odd, so \(a\ne d\). From \(G^2=D^2-A^2\),
\[
v_p(G)=v_p(q_A)=x.
\]
All other physical atoms are p-units. The nine area and hypotenuse valuation vectors are
\[
\begin{aligned}
\mathbf a_p&=(a,a,0,\ a-x,0,0,\ a+d,\ a+d-2x,\ a+d-2x),\\
\mathbf h_p&=(x,0,0,\ d-x,d,d,\ 0,0,0).
\end{aligned}
\tag{3}
\]

If \(a>d\), then \(x=d\), and the three nonzero hypotenuse valuations are \(d,d,d\). Summing the minima against the nine area coordinates gives
\[
c_p=9d+9\min(d,a-d).
\]
Here
\[
v_p(\Omega)=\min(d,a-d),\qquad v_p(\Delta)=0,
\]
since \(v_p(q_A)=d,\ v_p(A/q_A)=a-d,\ v_p(T)=0\).

If \(d>a\), then \(x=a\), and the nonzero hypotenuse valuations are \(a,d-a,d,d\). The same sum gives
\[
c_p=9d+4\min(a,d-a).
\]
Here
\[
v_p(\Omega)=0,\qquad v_p(\Delta)=\min(a,d-a),
\]
since \(v_p(q_A)=a\) and \(v_p(T)=d-a\).

Thus the D-side exponent is exactly that of \(D^9\Omega^9\Delta^4\). The strict inequality makes the \(\Omega\)- and \(\Delta\)-supports disjoint.

### 3.4 Matching-square-root support p|Z

**Proof-audit note (M-153, 2026-12-11):** the argument below invokes unequal ordinary-edge endpoint valuations for a general prime dividing u, v, or e. The cited M-49 support classification establishes that unequal-valuation description for p|g, not for every prime on those physical atoms. M-149/M-150 retain equal-endpoint cases outside g, and an explicit Euler brick realizes p|v and p|x_E. The additional perfect-space-diagonal exclusion has not been proved in this repository. Accordingly, this subsection and the global identity (1) are proof-audit pending; this note is not a counterexample to (1). See M153_BALANCED_ORDINARY_EDGE_Z_SUPPORT_AUDIT_2026-12-11.md.

Since \(\gcd(D,Z)=1\) and \(Q\mid D\), we have \(p\nmid DQ\). We also have \(p\nmid uve\): if, for example, \(p\mid u=(A,C)\), the support theorem gives \(p\nmid B\) and unequal positive valuations on \(A,C\); hence \(E,G\) are p-units and \(v_p(F)=v_p(u)\), so all three \(x_E,x_F,x_G\) are p-units, a contradiction. The cases \(v,e\) are cyclic. Singleton-edge support likewise makes all three x-coordinates p-units. Thus all six physical atoms are p-units on the Z-side. Put
\[
\alpha=v_p(x_E),\quad\beta=v_p(x_F),\quad\gamma=v_p(x_G),
\quad z=\alpha+\beta+\gamma.
\]
M-124 gives \(\gcd(x_E,x_F,x_G)=1\), so at least one of \(\alpha,\beta,\gamma\) is zero. The area and hypotenuse valuation vectors are
\[
\begin{aligned}
\mathbf a_p&=(0,0,0,\ \gamma,\beta,\alpha,\ 0,0,0),\\
\mathbf h_p&=(\gamma,\beta,\alpha,\ 0,0,0,\
\alpha+\beta,\alpha+\gamma,\beta+\gamma).
\end{aligned}
\tag{4}
\]
If exactly one of \(\alpha,\beta,\gamma\) is positive, the cross-energy exponent is \(3z\), and \(v_p(R)=0\). If exactly two are positive, say \(\alpha,\beta>0,\gamma=0\), direct summation gives
\[
c_p=3(\alpha+\beta)+4\min(\alpha,\beta).
\]
In this case \(v_p(Z)=\alpha+\beta\) and \(v_p(R)=\min(\alpha,\beta)\). The other cases are cyclic. Therefore
\[
c_p=3v_p(Z)+4v_p(R),
\]
the exponent of \(Z^3R^4\).

The cases exhaust all primes, proving (1).

For (2), a prime dividing \(\Omega\) lies on a diagonal atom with \(v_p(X)>v_p(D)\); a prime dividing \(\Delta\) lies on one with \(v_p(D)>v_p(X)\). The support-parity theorem excludes equality, so \(\gcd(\Omega,\Delta)=1\). Also \(\Omega\Delta\mid Q\mid D\), while \(R\mid Z\) and \(\gcd(D,Z)=1\). Hence \(\gcd(\Omega\Delta,ZR)=1\). This completes the proof.

## 4. Structural meaning

M-139 classifies the prime valuations of the nine hypotenuses; M-142 determines the common content and reduced product of the nine areas. Neither computes the 81 area–hypotenuse gcds. M-143 combines their prime-support decompositions with the individual area valuations.

The diagonal factors distinguish two genuinely different valuation orientations:
- \(\Omega\) records the edge-leading case \(v_p(X)>v_p(D)\), where the excess edge valuation overlaps \(q_X\);
- \(\Delta\) records the D-leading case \(v_p(D)>v_p(X)\), where the residual body content \(T\) overlaps \(q_X\).

The matching term \(Z^3R^4\) records whether a prime divides one or two of \(x_E,x_F,x_G\). The exponent 4 on \(R\) is the same matching-overlap invariant that appears in M-140, now arising from cross-gcds with the area network.

This is a structural identity, not a contradiction. No implication to E1 or to nonexistence is asserted.

## 5. Literature and novelty boundary

The literature check searched for the exact 81-term cross-gcd product and equivalent nine-primitive-triangle area/hypotenuse overlap laws. The inspected sources were:

- Dragan, “Notes on a Particular Class of Perfect Cuboids,” *WSEAS Transactions on Mathematics* 13 (2014), 811–819. It studies relations among cuboid Pythagorean triangles and a three-triangle common-hypotenuse arrangement, using Euclid parameters not assumed coprime; it does not state a nine-primitive-area by nine-primitive-hypotenuse gcd energy. Primary text: https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf.
- Plick, “A New Constraint on Perfect Cuboids,” *Integers* 17 (2017), A3. It proves a modulo-125 divisibility constraint and a product-divisibility corollary for the seven original segment lengths; it does not form the nine primitive triangle areas/hypotenuses or their 81 cross-gcd product. Primary text: https://math.colgate.edu/~integers/r3/r3.pdf.
- AMRAL, FTR–AREA R01 (2026-11-23), develops four-triangle area coordinates and a three-face area reparametrization, while distinguishing equivalent reformulation from a new arithmetic obstruction. Its inspected R01 text does not state this nine-triangle cross-gcd identity: https://amral.evemisslab.com/en/research-packages/ftr-area/FTR_AREA_R01_20261123/.
- AMRAL PC–GSC-35, “Unequal Euclid Parameters: Projective Tangent Congruences, Bidirectional GCD Intersections, and Rational Resonance,” proves paired signed-diagonal gcd-mask restrictions for two Gaussian Euclid sources. This is an adjacent prime-support method, but its objects are source-parameter legs and its finite mask intersections are not the nine primitive triangle area–hypotenuse 81-gcd energy. Paper: https://amral.evemisslab.com/en/research-packages/pc-gsc/PC_GSC_35_Unequal_Euclid_Projective_Tangent_20261124/.

This is a **candidate-new synthesis relative to the inspected corpus**, not an absolute priority certificate. A broader MathSciNet/zbMATH, dissertation, and multilingual search remains outstanding. The individual Pythagorean, Gaussian, support, and gcd ingredients are not claimed as new.

## 6. Dependencies, scope, and evidence

- M-75 and the six-atom support theorem: pairwise-coprime physical gcd atoms and singleton/two-vertex prime support.
- M-116: matching normalizers, \(Z\), \(Q\mid D\), and \(\gcd(D,Z)=1\).
- M-121/M-139: nine primitive hypotenuses and their complete D/Z prime-support profiles.
- M-124: \(\gcd(x_E,x_F,x_G)=1\) and \(R=\gcd(h_A,h_B,h_C)\).
- M-142: nine primitive area formulas and area-side normalization.
- M-140: matching common-content \(R\) in the nine-hypotenuse gcd-energy spectrum.

The proof is by exact integer valuations and is complete in the stated scope. The companion script **nine_triangle_area_hypotenuse_cross_gcd_audit.py** checks the local valuation-table arithmetic over bounded exponent ranges; it is a regression audit, not a substitute for the hand proof. No Lean formalization is claimed.

The unrestricted perfect-cuboid problem remains open. M-143 neither proves E1 nor proves nonexistence.
