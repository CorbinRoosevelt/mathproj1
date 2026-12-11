# M-87 local half-angle twist as a K3 pairwise-product chart: cross-era scan

**Date:** 2026-12-11  
**Type:** exact linear crosswalk plus a false-positive boundary.  
**Status:** hand-derived from M-42/M-87 and compared with M-20/M-91/M-94. It adds no new M-number, does not identify the genus-five and Gaussian arithmetic inputs, and gives no E1 or nonexistence result.

## 1. Question from scanning both the early and late theorem families

The early theorem chain contains two appearances of the same one-dimensional ambiguity:

- **M-20/M-94:** the physical opposite-edge squareclass map is the pairwise-product map on three coordinates, with common diagonal kernel. M-94 proves that the genus-five fifth-factor map factors through the same \(K_3\) incidence operator.
- **M-91:** the genus-five five-factor Kummer construction retains a common all-six twist in the kernel.
- **M-42/M-87:** on a \(q_A\)-prime in the all-odd rank-two Kummer-\(T\) branch, two Gaussian orientation signs and two half-angle unit residues are related by one local common sign \(\tau_p\).

This suggests the question:

> **Question.** Is the local common half-angle twist \(\tau_p\) in M-87 another coordinate realization of the same \(K_3\) diagonal gauge direction that appears in M-20/M-91/M-94, and can it therefore be identified with the genus-five common all-six Kummer twist?

The answer has two parts: the first is **yes as an exact linear-algebra statement**; the second is **not established and does not follow from the shared kernel**.

## 2. Completing M-87 to the full three-coordinate pairwise map

Fix an odd prime \(p\mid q_A\) in the scope of M-87. Write signs as bits in \(\mathbb F_2\), with \(0\) for \(+1\) and \(1\) for \(-1\). Let

- \(g_2,g_3\) be the bits of the Gaussian orientation signs \(\epsilon_{EB},\epsilon_{FC}\);
- \(t\) be the bit of the common half-angle twist \(\tau_p\);
- \(r_2,r_3\) be the bits of the unit residues \(\bar t_2,\bar t_3\).

M-87 gives
\[
r_2=g_2+t,\qquad r_3=g_3+t.
\tag{1}
\]
M-42 gives the torsion-orientation bit
\[
\rho_1=g_2+g_3.
\tag{2}
\]
Consequently the three observable bits are exactly the three pairwise sums of the input triple \((g_2,g_3,t)\):
\[
\boxed{
\begin{pmatrix}
\rho_1\\ r_2\\ r_3
\end{pmatrix}
=
\underbrace{
\begin{pmatrix}
1&1&0\\
1&0&1\\
0&1&1
\end{pmatrix}}_{H_3}
\begin{pmatrix}
g_2\\g_3\\t
\end{pmatrix}.}
\tag{3}
\]
The matrix \(H_3\) is the \(K_3\) vertex-edge incidence matrix (up to row ordering) already appearing in M-20/M-94. It has rank two, image the even-weight plane, and kernel
\[
\ker H_3=\langle(1,1,1)\rangle.
\]
Thus M-87's local \(\tau_p\) is precisely the third input coordinate needed to complete the two Gaussian orientation signs and the torsion product into a full \(K_3\) pairwise-product chart. The common simultaneous flip
\[
(g_2,g_3,t)\longmapsto(g_2+1,g_3+1,t+1)
\]
leaves all three observables \((\rho_1,r_2,r_3)\) unchanged.

This is a genuine, exact completion: it is not merely an analogy based on the words “common twist.” It uses the M-42 product character together with both M-87 half-angle residue identities.

## 3. What the comparison with M-91/M-94 does—and does not—identify

M-94 proves that the physical opposite-edge map and the genus-five opposite-pair map factor through the same \(H_3\). M-91's six-class common twist is the diagonal all-six input direction killed by its Kummer observation system. Equation (3) shows that M-87 has the same abstract diagonal kernel on a *different three-bit input space*.

There is, however, no map in the current theorem chain identifying
\[
(g_2,g_3,t)\quad\text{with}\quad
\text{the three genus-five opposite-pair coordinates}
\]
or identifying the M-87 local prime \(p\) and its \(\tau_p\) with the global squareclass twist in M-91. M-94 explicitly warns that the physical atom, genus-five sum-form, and Gaussian orientation inputs are distinct arithmetic data; equality of their compressed matrices does not identify their inputs. The dimensions and domains also differ: M-87 is a prime-local \(3\to3\) pairwise-sum presentation with a one-dimensional kernel, whereas M-91 starts from six global squareclasses and its fifth-factor map factors through a \(6\to3\to2\) compression.

So the precise conclusion is:

- **Proved:** M-87's orientation/torsion/half-angle data form another realization of the same \(K_3\) pairwise-sum operator and its diagonal kernel.
- **Not proved:** \(\tau_p\) equals, determines, or is the localization of the genus-five common all-six twist.
- **Required bridge:** an arithmetic map from the six genus-five sum-form squareclasses to the normalized \(p\)-adic ratios
  \[
  \tau_p=\overline{\frac{ED}{EG+AC}}
       =\overline{\frac{FD}{FG+AB}},
  \]
  compatible with the physical opposite-edge coordinates. The existing matrix factorizations do not supply this map.

## 4. Literature search and answer

A targeted search used the local Gaussian-orientation/half-angle formulation, the genus-five Kummer/common-twist formulation, and the perfect-cuboid Gaussian-integer literature. The sources located discuss adjacent structures:

- Peschmann's master-tuple and genus-five/Kummer reductions, including the bounded-fiber programme, but not this M-42/M-87 \(K_3\) completion. See the 2026 fiber-elimination paper: https://pith.science/paper/2609.14526.
- The quartic/Euler-brick reduction and its genus-three elliptic obstructions, but not the local half-angle twist as a \(K_3\) pairwise-product coordinate: https://pith.science/paper/2604.09328.
- Colman's Gaussian-integer perfect-cuboid parametrization, which supplies relevant Gaussian background but not this cross-system kernel identification: https://www.fq.math.ca/Scanned/32-3/colman.pdf.

No published source answering this exact cross-theorem question was located in the targeted search. The answer above is therefore supplied directly from the repository's exact formulas. The generic \(K_3\) incidence/kernel calculation is elementary linear algebra; the cuboid-specific contribution is the completion of M-87's two orientation/residue equations by its M-42 torsion character. This is a candidate-new coordinate crosswalk relative to the inspected sources, not an absolute priority claim.

## 5. Scope and next arithmetic target

The statement is conditional on M-87's scope: an odd prime \(p\mid q_A\) and \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch. It says nothing about other support strata or generated rank three. It does not constrain \(\tau_p\) as \(p\) varies, prove that the local twists are constant, identify them with a global Kummer class, prove E1, or exclude a perfect cuboid.

The next meaningful question is whether the physical shared-side equations force the family of local \(\tau_p\) to be the localization of one global squareclass, or whether independent local twists remain possible. That requires an arithmetic gluing theorem, not another rank calculation of \(H_3\).

## 6. Dependencies

- M-20: physical opposite-edge pairwise-product quotient and diagonal kernel.
- M-42: q_A Gaussian channel/torsion product character.
- M-87: two Gaussian orientations and common half-angle twist.
- M-91: five-factor affine Kummer gluing and surviving all-six common twist.
- M-94: exact shared \(K_3\) incidence operator, with explicit non-identification of arithmetic inputs.

No new M-number is assigned.


## Follow-up: global arithmetic gluing is now partially resolved

The open arithmetic bridge posed in §3/§5 has a concrete answer. Define
\[
N_1=ED,\ M_1=EG+AC,\quad N_2=FD,\ M_2=FG+AB,
\]
\(g_j=\gcd(N_j,M_j)\), \(X_j=(N_j-M_j)/g_j\), and \(Y_j=(N_j+M_j)/g_j\). Then the M-87 identities imply, for every prime in their stated scope,
\[
\tau_p=+1\iff p\mid\gcd(X_1,X_2),\qquad
\tau_p=-1\iff p\mid\gcd(Y_1,Y_2),
\]
and these two global gcds are coprime away from 2. Thus the local signs are not arbitrary: the shared-side ratios partition the relevant q_A primes into two fixed global supports.

This does **not** make \(\tau_p\) a single quadratic character and does not identify it with M-91's genus-five common twist. The exact proof and scope are recorded in M87_GLOBAL_TWIST_TWO_FACTOR_SELECTOR_2026-12-11.md. The remaining question is whether the cuboid equations force either global selector factor to be trivial, or relate these factors to the q_B/q_C composition selectors.
